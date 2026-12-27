---
title: "io_uring_wait_cqe_timeout(3)"
name: "io_uring_wait_cqe_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_wait_cqe_timeout/"
description: "io_uring_wait_cqe_timeout – wait for one io_uring completion event with timeout"
---

<p>io_uring_wait_cqe_timeout – wait for one io_uring completion event with timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_wait_cqe_timeout(struct io_uring *ring,
                              struct io_uring_cqe **cqe_ptr,
                              struct __kernel_timespec *ts);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_wait_cqe_timeout</b>(3) function waits for one IO completion to be available from the queue belonging to the <i>ring</i> param, waiting for it if necessary or until the timeout <i>ts</i> expires. If an event is already available in the ring when invoked, no waiting will occur.</p>
<p>The <i>cqe_ptr</i> param is filled in on success.</p>
<p>If <i>ts</i> is specified and an older kernel without <b>IORING_FEAT_EXT_ARG</b> is used, the application does not need to call <b>io_uring_submit</b>(3) before calling <b>io_uring_wait_cqes</b>(3). For newer kernels with that feature flag set, there is no implied submit when waiting for a request.</p>
<p>If <i>ts</i> is <b>NULL ,</b> then this behaves like <b>io_uring_wait_cqe</b>(3) in that it will wait forever for an event.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_wait_cqe_timeout</b>(3) returns 0 and the cqe_ptr param is filled in. On failure it returns <b>-errno</b>. The return value indicates the result of waiting for a CQE, and it has no relation to the CQE result itself. If a timeout occurs, it will return <b>-ETIME</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
