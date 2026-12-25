---
title: "FUTEX_WAIT_REQUEUE_PI(2)"
name: "futex_wait_requeue_pi"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_wait_requeue_pi/"
description: "futex_wait_requeue_pi – wait on a non-PI futex, and potentially be requeued onto a PI futex"
---

<p>FUTEX_WAIT_REQUEUE_PI – wait on a non-PI futex, and potentially be requeued onto a PI futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT_REQUEUE_PI,
             uint32_t val,
             const struct timespec *timeout,
             uint32_t *uaddr2);</code></pre><h2>DESCRIPTION</h2>
<p>Wait on a non-PI futex at <i>uaddr</i> and potentially be requeued (via a <b><a href="/docs/linux/man/2-futex_cmp_requeue_pi/">FUTEX_CMP_REQUEUE_PI</a></b>(2const) operation in another task) onto a PI futex at <i>uaddr2</i>. The wait operation on <i>uaddr</i> is the same as for <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const).</p>
<p>The waiter can be removed from the wait on <i>uaddr</i> without requeueing on <i>uaddr2</i> via a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) operation in another task. In this case, the <b>FUTEX_WAIT_REQUEUE_PI</b> operation fails with the error <b>EAGAIN</b>.</p>
<p>If <i>timeout</i> is not NULL, the structure it points to specifies an absolute timeout for the wait operation. If <i>timeout</i> is NULL, the operation can block indefinitely.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_WAIT_REQUEUE_PI</b> returns 0 if the caller was successfully requeued to the futex for the futex word at <i>uaddr2</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The value pointed to by <i>uaddr</i> was not equal to the expected value <i>val</i> at the time of the call.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr2</i> or <i>timeout</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The supplied <i>timeout</i> argument was invalid (<i>tv_sec</i> was less than zero, or <i>tv_nsec</i> was not less than 1,000,000,000).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>A run-time check determined that the operation is not available. The PI-futex operations are not implemented on all architectures and are not supported on some CPU variants.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The timeout expired before the operation completed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.31.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
