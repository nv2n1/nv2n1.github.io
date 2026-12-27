---
title: "io_uring_linked_requests(7)"
name: "io_uring_linked_requests"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_linked_requests/"
description: "io_uring_linked_requests – io_uring linked requests overview"
---

<p>io_uring_linked_requests – io_uring linked requests overview</p> <h2>DESCRIPTION</h2>
<p>Linked requests allow applications to chain multiple io_uring operations together, creating dependencies between them. When requests are linked, they execute sequentially rather than concurrently, with each request starting only after the previous one in the chain completes.</p> <h3>Why use linked requests?</h3>
<p>Normal io_uring submissions are independent and may execute in any order or concurrently. However, some operations have natural dependencies:</p>
<ul> <li>Read from one file, then write to another</li> <li>Connect to a server, then send a request</li> <li>Accept a connection, then receive data</li> <li>Perform an operation with a timeout</li>
</ul>
<p>Without linking, applications would need to wait for completions and submit follow-up requests manually. Linked requests allow the entire chain to be submitted at once, reducing round trips between user space and the kernel.</p>
<p>Linked requests are most beneficial when:</p>
<ul> <li>Operations must execute in a specific order</li> <li>Later operations depend on earlier ones succeeding</li> <li>You want to attach a timeout to an operation</li> <li>Reducing submission latency is important</li>
</ul> <h3>Creating linked requests</h3>
<p>Requests are linked by setting the <b>IOSQE_IO_LINK</b> flag on a request. This links it to the next request in the submission. The chain continues until a request without the link flag is encountered.</p>

<pre>struct io_uring_sqe *sqe;
/* First request in chain */
sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd_in, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_LINK;
/* Second request, linked to first */
sqe = io_uring_get_sqe(ring);
io_uring_prep_write(sqe, fd_out, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_LINK;
/* Third request, end of chain (no link flag) */
sqe = io_uring_get_sqe(ring);
io_uring_prep_fsync(sqe, fd_out, 0);
io_uring_submit(ring);
</pre><p>In this example, the read completes first, then the write, then the fsync. Each operation waits for the previous one to complete before starting.</p> <h3>Soft links vs hard links</h3>
<p>There are two types of links, which differ in how they handle errors:</p>
<p><b>Soft links (IOSQE_IO_LINK)</b></p>
<p>If a request in the chain fails (returns a negative error code), all subsequent requests in the chain are canceled with <b>-ECANCELED</b>. This is useful when later operations depend on earlier ones succeeding.</p>
<p><b>Hard links (IOSQE_IO_HARDLINK)</b></p>
<p>The chain continues executing even if a request fails. Each request runs regardless of the outcome of previous requests. This is useful when you want to attempt all operations even if some fail.</p>

<pre>/* Soft link: write is canceled if read fails */
sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_LINK;
sqe = io_uring_get_sqe(ring);
io_uring_prep_write(sqe, fd2, buf, len, 0);
/* Hard link: write runs even if read fails */
sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_HARDLINK;
sqe = io_uring_get_sqe(ring);
io_uring_prep_write(sqe, fd2, buf, len, 0);
</pre><h3>Link timeouts</h3>
<p>A common use of linked requests is to add a timeout to an operation. The <b>IORING_OP_LINK_TIMEOUT</b> operation (set up with <b>io_uring_prep_link_timeout</b>(3)) is designed specifically for this:</p>

<pre>struct __kernel_timespec ts = { .tv_sec = 5, .tv_nsec = 0 };
/* The operation to be timed */
sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_LINK;
/* The timeout, linked to the read */
sqe = io_uring_get_sqe(ring);
io_uring_prep_link_timeout(sqe, &amp;ts, 0);
io_uring_submit(ring);
</pre><p>If the read completes before the timeout:</p>
<ul> <li>The read CQE has the actual result</li> <li>The timeout CQE has <b>-ECANCELED</b></li>
</ul>
<p>If the timeout expires first:</p>
<ul> <li>The read CQE has <b>-ECANCELED</b> (or <b>-EINTR</b> if it was in progress)</li> <li>The timeout CQE has <b>-ETIME</b></li>
</ul>
<p>Link timeouts only apply to the immediately preceding request in the chain. To timeout an entire chain, the timeout must be linked after the last operation.</p> <h3>Completion ordering</h3>
<p>Each request in a linked chain generates its own CQE. Completions for linked requests are ordered — the CQE for an earlier request in the chain will be posted before the CQE for a later request.</p>
<p>Applications can rely on this ordering when processing completions. However, if other unlinked requests are in flight, their completions may be interleaved with the chain's completions.</p> <h3>Error handling</h3>
<p>For soft-linked chains, error handling is straightforward:</p>
<ul> <li>Check each CQE's result</li> <li>If a request failed, all subsequent requests will have <b>-ECANCELED</b></li> <li>The first non-canceled error indicates where the chain broke</li>
</ul>

<pre>/* Processing a linked chain's completions */
for (int i = 0; i &lt; chain_length; i++) {
    io_uring_wait_cqe(ring, &amp;cqe);
    if (cqe-&gt;res == -ECANCELED) {
        /* Previous request in chain failed */
    } else if (cqe-&gt;res &lt; 0) {
        /* This request failed, caused chain break */
        handle_error(cqe-&gt;res);
    } else {
        /* Success */
        handle_success(cqe-&gt;res);
    }
    io_uring_cqe_seen(ring, cqe);
}
</pre><h3>Common patterns</h3>
<p><b>Copy with sync:</b></p>
<p>Read data, write it elsewhere, then sync:</p>
<pre>io_uring_prep_read(sqe1, src_fd, buf, len, 0);
sqe1-&gt;flags |= IOSQE_IO_LINK;
io_uring_prep_write(sqe2, dst_fd, buf, len, 0);
sqe2-&gt;flags |= IOSQE_IO_LINK;
io_uring_prep_fsync(sqe3, dst_fd, 0);
</pre>
<p><b>Connect with timeout:</b></p>
<p>Attempt connection with a time limit:</p>
<pre>io_uring_prep_connect(sqe1, sockfd, addr, addrlen);
sqe1-&gt;flags |= IOSQE_IO_LINK;
io_uring_prep_link_timeout(sqe2, &amp;timeout, 0);
</pre>
<p><b>Send after connect:</b></p>
<p>Connect then immediately send data:</p>
<pre>io_uring_prep_connect(sqe1, sockfd, addr, addrlen);
sqe1-&gt;flags |= IOSQE_IO_LINK;
io_uring_prep_send(sqe2, sockfd, data, len, 0);
</pre> <h2>NOTES</h2>
<ul> <li>Linked requests must be submitted together in the same <b>io_uring_submit</b>(3) call. The chain is defined by the order of SQEs in the submission.</li> <li>The link flag on the last request in a chain is ignored (it has nothing to link to).</li> <li>Chains can be arbitrarily long, limited only by SQ ring size.</li> <li>Mixing <b>IOSQE_IO_LINK</b> and <b>IOSQE_IO_HARDLINK</b> in the same chain is allowed. Each link's type determines what happens if that specific request fails.</li> <li>Linked requests share the same <i>personality</i> if set, allowing credential inheritance through the chain.</li> <li>If a request in a chain is canceled (e.g., via <b>io_uring_prep_cancel</b>(3)), the chain breaks as if that request had failed.</li> <li>Linked requests have performance implications: they force sequential execution, preventing the kernel from optimizing or parallelizing operations. Use links only when ordering is required. For independent operations, submitting them without links allows the kernel to execute them concurrently or reorder them for better performance.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_prep_link_timeout</b>(3), <b>io_uring_prep_cancel</b>(3), <b>io_uring_sqe_set_flags</b>(3)</p>
