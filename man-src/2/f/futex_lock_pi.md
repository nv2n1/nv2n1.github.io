---
title: "FUTEX_LOCK_PI(2)"
name: "futex_lock_pi"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_lock_pi/"
description: "futex_lock_pi – lock a priority-inheritance futex"
---

<p>FUTEX_LOCK_PI – lock a priority-inheritance futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_LOCK_PI, 0,
             const struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This operation is used after an attempt to acquire the lock via an atomic user-mode instruction failed because the futex word has a nonzero value—specifically, because it contained the (PID-namespace-specific) TID of the lock owner.</p>
<p>The operation checks the value of the futex word at the address <i>uaddr</i>. If the value is 0, then the kernel tries to atomically set the futex value to the caller's TID. If the futex word's value is nonzero, the kernel atomically sets the <b>FUTEX_WAITERS</b> bit, which signals the futex owner that it cannot unlock the futex in user space atomically by setting the futex value to 0. After that, the kernel:</p>
<dl> 
<dt>(1)</dt> 
<dd>Tries to find the thread which is associated with the owner TID.</dd> 
<dt>(2)</dt> 
<dd>Creates or reuses kernel state on behalf of the owner. (If this is the first waiter, there is no kernel state for this futex, so kernel state is created by locking the RT-mutex and the futex owner is made the owner of the RT-mutex. If there are existing waiters, then the existing state is reused.)</dd> 
<dt>(3)</dt> 
<dd>Attaches the waiter to the futex (i.e., the waiter is enqueued on the RT-mutex waiter list).</dd>
</dl>
<p>If more than one waiter exists, the enqueueing of the waiter is in descending priority order. (For information on priority ordering, see the discussion of the <b>SCHED_DEADLINE</b>, <b>SCHED_FIFO</b>, and <b>SCHED_RR</b> scheduling policies in <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).) The owner inherits either the waiter's CPU bandwidth (if the waiter is scheduled under the <b>SCHED_DEADLINE</b> policy) or the waiter's priority (if the waiter is scheduled under the <b>SCHED_RR</b> or <b>SCHED_FIFO</b> policy). This inheritance follows the lock chain in the case of nested locking and performs deadlock detection.</p>
<p>The <i>timeout</i> argument provides a timeout for the lock attempt. If <i>timeout</i> is not NULL, the structure it points to specifies an absolute timeout. If <i>timeout</i> is NULL, the operation will block indefinitely.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_LOCK_PI</b> returns 0 if the futex was successfully locked.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The futex owner thread ID of <i>uaddr</i> is about to exit, but has not yet handled the internal state cleanup. Try again.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The futex word at <i>uaddr</i> is already locked by the caller.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>timeout</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The supplied <i>timeout</i> argument was invalid (<i>tv_sec</i> was less than zero, or <i>tv_nsec</i> was not less than 1,000,000,000).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state. This indicates either state corruption or that the kernel found a waiter on <i>uaddr</i> which is waiting via <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate memory to hold state information.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>A run-time check determined that the operation is not available. The PI-futex operations are not implemented on all architectures and are not supported on some CPU variants.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller is not allowed to attach itself to the futex at <i>uaddr</i>. (This may be caused by a state corruption in user space.)</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread ID in the futex word at <i>uaddr</i> does not exist.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The timeout expired before the operation completed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18.</p> <h2>CAVEATS</h2>
<p>Unlike other <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) operations, the timeout is measured against the <b>CLOCK_REALTIME</b> clock.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
