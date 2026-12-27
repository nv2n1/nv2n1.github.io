---
title: "io_uring_provided_buffers(7)"
name: "io_uring_provided_buffers"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_provided_buffers/"
description: "io_uring_provided_buffers – io_uring provided buffer rings overview"
---

<p>io_uring_provided_buffers – io_uring provided buffer rings overview</p> <h2>DESCRIPTION</h2>
<p>Provided buffer rings allow applications to supply a pool of buffers to the kernel that can be dynamically selected at operation completion time. This is particularly useful for operations where the buffer requirements are not known upfront, such as receiving data from network sockets or reading from pipes.</p> <h3>Why use provided buffers?</h3>
<p>Traditional I/O operations require the application to specify a buffer when submitting the request. For receive operations on sockets or reads from pipes, this presents a challenge: the application doesn't know how much data will arrive, so it must either:</p>
<ul> <li>Allocate a large buffer for each pending operation, wasting memory</li> <li>Use small buffers and potentially require multiple operations</li> <li>Limit the number of pending operations to control memory usage</li>
</ul>
<p>Provided buffer rings solve this by letting the kernel select an appropriately-sized buffer from a shared pool at completion time. Multiple operations can share the same buffer pool, and buffers are only consumed when data actually arrives.</p>
<p>Provided buffers are most beneficial for:</p>
<ul> <li>Network servers with many concurrent connections</li> <li>Applications receiving variable-length messages</li> <li>Scenarios where memory efficiency is important</li>
</ul> <h3>Buffer ring concepts</h3>
<p>A provided buffer ring is a circular buffer shared between the application and kernel:</p>
<ul> <li>The application adds buffers to the ring by writing entries and advancing the tail</li> <li>The kernel consumes buffers from the ring by reading entries and advancing the head</li> <li>Each buffer has a unique buffer ID (bid) within its buffer group</li> <li>Buffer groups are identified by a buffer group ID (bgid)</li>
</ul>
<p>Multiple buffer rings can exist simultaneously, each with a different buffer group ID. Operations specify which buffer group to use.</p> <h3>Setting up a buffer ring</h3>
<p>Buffer rings are set up using <b>io_uring_setup_buf_ring</b>(3), which handles allocation, registration, and initialization:</p>

<pre>struct io_uring_buf_ring *br;
int bgid = 1;  /* buffer group ID */
int err;
br = io_uring_setup_buf_ring(ring, 128, bgid, 0, &amp;err);
if (!br) {
    fprintf(stderr, &quot;buffer ring setup failed: %d\n&quot;, err);
    return err;
}
</pre><p>The ring must have a power-of-two number of entries, up to a maximum of 32768 (2^15).</p>
<p>Alternatively, applications can use <b>io_uring_register_buf_ring</b>(3) for more control over the setup process, including kernel-allocated rings using the <b>IOU_PBUF_RING_MMAP</b> flag.</p> <h3>Adding buffers to the ring</h3>
<p>Buffers are added using <b>io_uring_buf_ring_add</b>(3) and made visible to the kernel with <b>io_uring_buf_ring_advance</b>(3):</p>

<pre>int mask = io_uring_buf_ring_mask(128);
for (int i = 0; i &lt; 128; i++) {
    void *buf = malloc(4096);
    io_uring_buf_ring_add(br, buf, 4096, i, mask, i);
}
io_uring_buf_ring_advance(br, 128);
</pre><p>Each buffer is assigned a buffer ID (the third parameter). Buffer IDs should be unique within the buffer group but can be reused after a buffer is returned.</p> <h3>Using provided buffers in operations</h3>
<p>To use provided buffers, set the <b>IOSQE_BUFFER_SELECT</b> flag on the SQE and specify the buffer group ID:</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_recv(sqe, sockfd, NULL, 4096, 0);
io_uring_sqe_set_flags(sqe, IOSQE_BUFFER_SELECT);
io_uring_sqe_set_buf_group(sqe, bgid);
</pre><p>Note that <i>addr</i> is set to NULL (or ignored) since the kernel will select the buffer. The <i>len</i> field specifies the maximum amount of data to receive.</p>
<p>Operations that support provided buffers include:</p>
<ul> <li><b>IORING_OP_READ</b> / <b>IORING_OP_RECV</b></li> <li><b>IORING_OP_READV</b> (single vector only)</li> <li><b>IORING_OP_RECVMSG</b></li>
</ul> <h3>Handling completions</h3>
<p>When an operation using provided buffers completes, the CQE indicates which buffer was used:</p>
<ul> <li><b>IORING_CQE_F_BUFFER</b> is set in <i>cqe-&gt;flags</i></li> <li>The buffer ID is in the upper 16 bits of <i>cqe-&gt;flags</i>, extractable via <b>cqe-&gt;flags &gt;&gt; IORING_CQE_BUFFER_SHIFT</b></li> <li><i>cqe-&gt;res</i> contains the number of bytes transferred</li>
</ul>

<pre>struct io_uring_cqe *cqe;
io_uring_wait_cqe(ring, &amp;cqe);
if (cqe-&gt;flags &amp; IORING_CQE_F_BUFFER) {
    int bid = cqe-&gt;flags &gt;&gt; IORING_CQE_BUFFER_SHIFT;
    void *buf = buffers[bid];  /* application's buffer tracking */
    int len = cqe-&gt;res;
    /* process data in buf */
    process_data(buf, len);
    /* return buffer to ring for reuse */
    io_uring_buf_ring_add(br, buf, 4096, bid, mask, 0);
    io_uring_buf_ring_advance(br, 1);
}
io_uring_cqe_seen(ring, cqe);
</pre><p>If no buffer was available when the operation completed, the operation fails with <b>-ENOBUFS</b>.</p> <h3>Multishot operations</h3>
<p>Provided buffers are particularly powerful with multishot operations like <b>io_uring_prep_recv_multishot</b>(3). A single SQE can generate multiple completions, each consuming a buffer from the ring:</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_recv_multishot(sqe, sockfd, NULL, 0, 0);
io_uring_sqe_set_flags(sqe, IOSQE_BUFFER_SELECT);
io_uring_sqe_set_buf_group(sqe, bgid);
</pre><p>Completions with <b>IORING_CQE_F_MORE</b> set indicate more completions will follow. The multishot operation continues until an error occurs, the buffer ring is exhausted, or the operation is canceled.</p> <h3>Incremental buffer consumption</h3>
<p>Buffer rings can be set up with the <b>IOU_PBUF_RING_INC</b> flag to enable incremental consumption. With this mode, large buffers can be partially consumed across multiple operations:</p>
<ul> <li>Completions with <b>IORING_CQE_F_BUF_MORE</b> indicate the buffer will be used for more completions</li> <li>Each completion picks up where the previous left off</li> <li>The buffer is only returned when consumed completely or on error</li>
</ul>
<p>This is useful for registering large buffer regions that are consumed in smaller chunks.</p> <h3>Returning buffers</h3>
<p>When finished with a buffer, return it to the ring using <b>io_uring_buf_ring_add</b>(3) followed by <b>io_uring_buf_ring_advance</b>(3). For efficiency when processing multiple CQEs, use <b>io_uring_buf_ring_cq_advance</b>(3) to advance both the CQ and buffer ring in a single operation.</p> <h3>Buffer ring status</h3>
<p>Applications can query how many buffers are available using <b>io_uring_buf_ring_available</b>(3), which returns the number of buffers the kernel has not yet consumed. The current kernel head position can be retrieved with <b>io_uring_buf_ring_head</b>(3).</p> <h3>Cleaning up</h3>
<p>Buffer rings are freed using <b>io_uring_free_buf_ring</b>(3), which unregisters the ring and frees the ring memory (if it was allocated by <b>io_uring_setup_buf_ring</b>(3)). Applications must free the individual buffers themselves.</p> <h2>NOTES</h2>
<ul> <li>Buffer ring entries must be a power of two, maximum 32768.</li> <li>Buffer IDs are 16-bit values (0-65535).</li> <li>If no buffer is available when an operation needs one, the operation fails with <b>-ENOBUFS</b>. Applications should ensure the ring is adequately stocked.</li> <li>Provided buffers cannot be used with registered (fixed) buffers. These are separate mechanisms.</li> <li>For multishot receives, ensure buffers are returned to the ring promptly to avoid running out.</li>
</ul> <h3>Legacy provided buffers</h3>
<p>Earlier kernels supported provided buffers via <b>IORING_OP_PROVIDE_BUFFERS</b> and <b>IORING_OP_REMOVE_BUFFERS</b>. This mechanism required submitting SQEs to add or remove buffers, adding latency and overhead. The ring-based mechanism described above supersedes this approach and should be used for all new applications. The legacy interface remains for backwards compatibility.</p> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_setup_buf_ring</b>(3), <b>io_uring_free_buf_ring</b>(3), <b>io_uring_register_buf_ring</b>(3), <b>io_uring_unregister_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_buf_ring_advance</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3), <b>io_uring_buf_ring_available</b>(3), <b>io_uring_prep_recv_multishot</b>(3)</p>
