---
title: "io_uring_multishot(7)"
name: "io_uring_multishot"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_multishot/"
description: "io_uring_multishot – io_uring multishot requests overview"
---

<p>io_uring_multishot – io_uring multishot requests overview</p> <h2>DESCRIPTION</h2>
<p>Multishot requests are a class of io_uring operations where a single submission queue entry (SQE) can generate multiple completion queue entries (CQEs). This is in contrast to normal &quot;oneshot&quot; operations where each SQE produces exactly one CQE.</p> <h3>Why use multishot requests?</h3>
<p>Traditional I/O operations require submitting a new request for each operation. For high-frequency operations like accepting connections or receiving data, this creates overhead:</p>
<ul> <li>CPU cycles spent preparing and submitting SQEs</li> <li>Memory bandwidth for SQE/CQE processing</li> <li>Potential for gaps between completions and new submissions</li>
</ul>
<p>Multishot requests eliminate this overhead by keeping the operation active after each completion. The kernel automatically re-arms the operation, generating a new CQE when the next event occurs. Additionally, the internal poll mechanism remains persistent for the request, avoiding the need to manipulate poll state for each operation.</p>
<p>Multishot operations are most beneficial for:</p>
<ul> <li>Network servers accepting many connections</li> <li>Applications receiving data on long-lived connections</li> <li>Event monitoring with poll</li> <li>Any scenario with repeated identical operations</li>
</ul> <h3>How multishot works</h3>
<p>When a multishot operation completes, the CQE has the <b>IORING_CQE_F_MORE</b> flag set in <i>cqe-&gt;flags</i>. This indicates that the operation remains active and more completions will follow. The operation continues until:</p>
<ul> <li>An error occurs (the final CQE will not have <b>IORING_CQE_F_MORE</b> set)</li> <li>The operation is explicitly canceled</li> <li>A termination condition specific to the operation is met (e.g., buffer exhaustion for receives)</li>
</ul>
<p>The final CQE for a multishot operation will not have <b>IORING_CQE_F_MORE</b> set, indicating the operation has terminated.</p> <h3>Multishot accept</h3>
<p><b>io_uring_prep_multishot_accept</b>(3) and <b>io_uring_prep_multishot_accept_direct</b>(3) set up a multishot accept operation. Each incoming connection generates a CQE with the new file descriptor in <i>cqe-&gt;res</i>.</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_multishot_accept(sqe, listen_fd, NULL, NULL, 0);
</pre><p>The operation continues accepting connections until an error occurs or it is canceled. Using the direct variant with <b>IORING_FILE_INDEX_ALLOC</b> allows accepted sockets to be placed directly into the fixed file table.</p> <h3>Multishot receive</h3>
<p><b>io_uring_prep_recv_multishot</b>(3) sets up a multishot receive operation. Each time data arrives on the socket, a CQE is generated. This is typically used with provided buffers (see <b>io_uring_provided_buffers</b>(7)):</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_recv_multishot(sqe, sockfd, NULL, 0, 0);
sqe-&gt;buf_group = bgid;
sqe-&gt;flags |= IOSQE_BUFFER_SELECT;
</pre><p>Each completion includes:</p>
<ul> <li><b>IORING_CQE_F_MORE</b> if more completions will follow</li> <li><b>IORING_CQE_F_BUFFER</b> indicating a buffer was selected</li> <li>The buffer ID in the upper bits of <i>cqe-&gt;flags</i></li> <li>The number of bytes received in <i>cqe-&gt;res</i></li>
</ul>
<p>The multishot receive terminates when an error occurs, the connection closes, or the buffer ring is exhausted.</p> <h3>Multishot recvmsg</h3>
<p><b>io_uring_prep_recvmsg_multishot</b>(3) is similar to multishot receive but uses the <i>msghdr</i> structure for scatter/gather I/O and ancillary data. A provided buffer is used for each message, with the kernel writing a <i>struct io_uring_recvmsg_out</i> header at the start of the buffer containing the actual message parameters.</p> <h3>Multishot read</h3>
<p><b>io_uring_prep_read_multishot</b>(3) sets up a multishot read operation, typically used with pipes or other stream-oriented file descriptors. Like multishot receive, this is used with provided buffers:</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_read_multishot(sqe, fd, 0, 0, bgid);
</pre><p>The operation generates a CQE each time data becomes available to read.</p> <h3>Multishot poll</h3>
<p><b>io_uring_prep_poll_multishot</b>(3) sets up a multishot poll operation, or it can be done manually by setting the <b>IORING_POLL_ADD_MULTI</b> flag:</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_poll_multishot(sqe, fd, POLLIN);
/* or equivalently: */
io_uring_prep_poll_add(sqe, fd, POLLIN);
sqe-&gt;len |= IORING_POLL_ADD_MULTI;
</pre><p>Each time the polled condition becomes true, a CQE is generated with the triggered events in <i>cqe-&gt;res</i>. Unlike oneshot poll which is automatically removed after triggering, multishot poll remains active.</p>
<p>For level-triggered events, the application should be careful to handle the event (e.g., read all available data) before the next poll completion, or spurious wakeups may occur.</p> <h3>Multishot waitid</h3>
<p><b>io_uring_prep_waitid</b>(3) can operate in multishot mode by setting <b>IORING_ACCEPT_MULTISHOT</b> in the flags. This allows waiting for multiple child process state changes with a single SQE.</p> <h3>Handling multishot completions</h3>
<p>Applications must check for <b>IORING_CQE_F_MORE</b> to determine if the operation is still active:</p>

<pre>struct io_uring_cqe *cqe;
while (io_uring_peek_cqe(ring, &amp;cqe) == 0) {
    if (cqe-&gt;res &lt; 0) {
        /* Error occurred, operation terminated */
        handle_error(cqe-&gt;res);
    } else {
        process_completion(cqe);
    }
    if (!(cqe-&gt;flags &amp; IORING_CQE_F_MORE)) {
        /* Operation terminated, may need to resubmit */
        rearm_if_needed();
    }
    io_uring_cqe_seen(ring, cqe);
}
</pre><h3>Canceling multishot operations</h3>
<p>Multishot operations can be canceled using <b>io_uring_prep_cancel</b>(3) or related functions. The cancellation request generates its own CQE, and the multishot operation generates a final CQE (typically with <b>-ECANCELED</b>) without <b>IORING_CQE_F_MORE</b> set.</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_cancel64(sqe, user_data, 0);
</pre><h3>Integration with provided buffers</h3>
<p>Multishot receive and read operations are designed to work with provided buffer rings (see <b>io_uring_provided_buffers</b>(7)). Each completion consumes a buffer from the ring, and the application must return buffers to the ring to keep the operation running.</p>
<p>If the buffer ring becomes empty, the multishot operation terminates with <b>-ENOBUFS</b>. Applications should ensure adequate buffers are available and promptly return used buffers to the ring.</p> <h2>NOTES</h2>
<ul> <li>Always check <b>IORING_CQE_F_MORE</b> to know if a multishot operation is still active.</li> <li>Multishot operations may generate many CQEs quickly. Ensure the CQ ring is large enough to avoid overflow.</li> <li>When using provided buffers with multishot receives, monitor buffer availability to prevent premature termination.</li> <li>Multishot operations are edge-triggered conceptually — they generate completions when events occur, not continuously while conditions are true.</li> <li>Error completions from multishot operations do not have <b>IORING_CQE_F_MORE</b> set, indicating termination.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_provided_buffers</b>(7), <b>io_uring_prep_multishot_accept</b>(3), <b>io_uring_prep_recv_multishot</b>(3), <b>io_uring_prep_recvmsg_multishot</b>(3), <b>io_uring_prep_read_multishot</b>(3), <b>io_uring_prep_poll_add</b>(3), <b>io_uring_prep_poll_multishot</b>(3), <b>io_uring_prep_cancel</b>(3)</p>
