---
title: "io_uring_wait_cqes(3)"
name: "io_uring_wait_cqes"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_wait_cqes/"
description: "io_uring_wait_cqes – wait for one or more io_uring completion events"
---

<p>io_uring_wait_cqes – wait for one or more io_uring completion events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_wait_cqes(struct io_uring *ring,
                       struct io_uring_cqe **cqe_ptr,
                       unsigned wait_nr,
                       struct __kernel_timespec *ts,
                       sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_wait_cqes</b>(3) function returns <i>wait_nr</i> IO completions from the queue belonging to the <i>ring</i> param, waiting for them if necessary or until the timeout <i>ts</i> expires.</p>
<p>The <i>sigmask</i> specifies the set of signals to block. If set, it is equivalent to atomically executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ret = io_uring_wait_cqes(ring, cqe, wait_nr, ts, NULL);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>The <i>cqe_ptr</i> param is filled in on success with the first CQE. Callers of this function should use <b>io_uring_for_each_cqe</b>(3) to iterate all available CQEs.</p>
<p>If <i>ts</i> is specified and an older kernel without <b>IORING_FEAT_EXT_ARG</b> is used, the application does not need to call <b>io_uring_submit</b>(3) before calling <b>io_uring_wait_cqes</b>(3). For newer kernels with that feature flag set, there is no implied submit when waiting for a request.</p>
<p>If <i>ts</i> is <b>NULL ,</b> then this behaves like <b>io_uring_wait_cqe</b>(3) in that it will wait forever for an event.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_wait_cqes</b>(3) returns 0 and the cqe_ptr param is filled in. On failure it returns <b>-errno</b>. If a timeout occurs, it will return <b>-ETIME</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_for_each_cqe</b>(3), <b>io_uring_wait_cqe_timeout</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
