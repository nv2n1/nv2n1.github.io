---
title: "io_uring_wait_cqes_min_timeout(3)"
name: "io_uring_wait_cqes_min_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_wait_cqes_min_timeout/"
description: "io_uring_wait_cqes_min_timeout – wait for completions with both batch and normal timeout"
---

<p>io_uring_wait_cqes_min_timeout – wait for completions with both batch and normal timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_wait_cqes_min_timeout(struct io_uring *ring,
                                   struct io_uring_cqe **cqe_ptr,
                                   unsigned wait_nr,
                                   struct __kernel_timespec *ts,
                                   unsigned int min_wait_usec,
                                   sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_wait_cqes_min_timeout</b>(3) waits for completions from the submission queue belonging to the <i>ring</i> and waits for <i>wait_nr</i> completion events, or until the timeout <i>ts</i> expires. The completion events are stored in the <i>cqe_ptr</i> array. If non-zero, <i>min_wait_usec</i> denotes a timeout for the <i>wait_nr</i> batch.</p>
<p>The <i>sigmask</i> specifies the set of signals to block. If set, it is equivalent to atomically executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ret = io_uring_wait_cqes_min_timeout(ring, cqe, wait_nr, ts, min_wait, NULL);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>This works like <b>io_uring_submit_and_wait_min_timeout</b>(3) except that it doesn't submit requests. See that man page for a description for how the min timeout waiting works.</p>
<p>Available since 6.12.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_wait_cqes_min_timeout</b>(3) returns the 0.On failure it returns <b>-errno</b>. If the kernel doesn't support this functionality, <b>-EINVAL</b> will be returned. See note on the feature flag. The most common failure case is not receiving a completion within the specified timeout, <b>-ETIME</b> is returned in this case.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_wait_cqe</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_wait_cqe_timeout</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_submit_and_wait_min_timeout</b>(3)</p>
