---
title: "io_uring_wait_cqe(3)"
name: "io_uring_wait_cqe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_wait_cqe/"
description: "io_uring_wait_cqe – wait for one io_uring completion event"
---

<p>io_uring_wait_cqe – wait for one io_uring completion event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_wait_cqe(struct io_uring *ring,
                      struct io_uring_cqe **cqe_ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_wait_cqe</b>(3) function waits for an IO completion from the queue belonging to the <i>ring</i> param, waiting for it if necessary. If an event is already available in the ring when invoked, no waiting will occur. The <i>cqe_ptr</i> param is filled in on success.</p>
<p>After the caller has submitted a request with <b>io_uring_submit</b>(3), the application can retrieve the completion with <b>io_uring_wait_cqe</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_wait_cqe</b>(3) returns 0 and the cqe_ptr param is filled in. On failure it returns <b>-errno</b>. The return value indicates the result of waiting for a CQE, and it has no relation to the CQE result itself.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqe_timeout</b>(3), <b>io_uring_wait_cqes</b>(3)</p>
