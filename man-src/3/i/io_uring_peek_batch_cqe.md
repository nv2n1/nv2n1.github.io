---
title: "io_uring_peek_batch_cqe(3)"
name: "io_uring_peek_batch_cqe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_peek_batch_cqe/"
description: "io_uring_peek_cqe – check if an io_uring completion event is available"
---

<p>io_uring_peek_cqe – check if an io_uring completion event is available</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_peek_cqe(struct io_uring *ring,
                      struct io_uring_cqe **cqe_ptr);
unsigned io_uring_peek_batch_cqe(struct io_uring *ring,
                                 struct io_uring_cqe **cqe_ptrs,
                                 unsigned count);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_peek_cqe</b>(3) function returns an IO completion from the queue belonging to the <i>ring</i> param, if one is readily available. On successful return, <i>cqe_ptr</i> param is filled with a valid CQE entry.</p>
<p>This function does not enter the kernel to wait for an event, an event is only returned if it's already available in the CQ ring.</p>
<p>The <b>io_uring_peek_batch_cqe</b>(3) function returns up to <i>count</i> request completions in <i>cqe_ptrs</i> belonging to the <i>ring</i> param, if they are readily available. It will not enter the kernel, unless the CQ ring is in an overflow condition. Upon successful return, <i>cqe_ptrs</i> are filled with the number of events indicated by the return value.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_peek_cqe</b>(3) returns <b>0</b> and the cqe_ptr parameter is filled in. On success <b>io_uring_peek_batch_cqe</b>(3) returns the number of completions filled in. On failure, <b>io_uring_peek_cqe</b>(3) may return <b>-EAGAIN</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
