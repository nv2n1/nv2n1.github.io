---
title: "FUTEX_CMP_REQUEUE_PI(2)"
name: "futex_cmp_requeue_pi"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_cmp_requeue_pi/"
description: "FUTEX_CMP_REQUEUE_PI – compare a priority-inheritance futex, wake a waiter, and requeue others"
---

<p>FUTEX_CMP_REQUEUE_PI – compare a priority-inheritance futex, wake a waiter, and requeue others</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_CMP_REQUEUE_PI, 1,
             uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);</code></pre><h2>DESCRIPTION</h2>
<p>This operation is a PI-aware variant of <b><a href="/docs/linux/man/2-futex_cmp_requeue/">FUTEX_CMP_REQUEUE</a></b>(2const). It requeues waiters that are blocked via <b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const) on <i>uaddr</i> from a non-PI source futex (<i>uaddr</i>) to a PI target futex (<i>uaddr2</i>).</p>
<p>Unlike with <b><a href="/docs/linux/man/2-futex_cmp_requeue/">FUTEX_CMP_REQUEUE</a></b>(2const), this operation wakes up a maximum of 1 waiter that is waiting on the futex at <i>uaddr</i> (since the main point is to avoid a thundering herd). The remaining waiters are removed from the wait queue of the source futex at <i>uaddr</i> and added to the wait queue of the target futex at <i>uaddr2</i>.</p>
<p>The <i>val2</i> and <i>val3</i> arguments serve the same purposes as for <b><a href="/docs/linux/man/2-futex_cmp_requeue/">FUTEX_CMP_REQUEUE</a></b>(2const).</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_CMP_REQUEUE_PI</b> Returns the total number of waiters that were woken up or requeued to the futex for the futex word at <i>uaddr2</i>. If this value is greater than 1, then difference is the number of waiters requeued to the futex for the futex word at <i>uaddr2</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The value pointed to by <i>uaddr</i> is not equal to the expected value <i>val3</i>.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The futex owner thread ID of <i>uaddr2</i> is about to exit, but has not yet handled the internal state cleanup. Try again.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The futex word at <i>uaddr</i> is already locked by the caller.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>While requeueing a waiter to the PI futex for the futex word at <i>uaddr2</i>, the kernel detected a deadlock.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr2</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr</i> equals <i>uaddr2</i> (i.e., an attempt was made to requeue to the same futex).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr2</i> and the kernel state; that is, the kernel detected a waiter which waits via <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const) on <i>uaddr2</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state; that is, the kernel detected a waiter which waits via <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const) on <i>uaddr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state; that is, the kernel detected a waiter which waits on <i>uaddr</i> via <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) (instead of <b>FUTEX_WAIT_REQUEUE_PI</b>).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An attempt was made to requeue a waiter to a futex other than that specified by the matching <b>FUTEX_WAIT_REQUEUE_PI</b> call for that waiter.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The fourth argument is not 1.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate memory to hold state information.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>A run-time check determined that the operation is not available. The PI-futex operations are not implemented on all architectures and are not supported on some CPU variants.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller is not allowed to attach itself to the futex at <i>uaddr2</i>. (This may be caused by a state corruption in user space.)</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread ID in the futex word at <i>uaddr</i> does not exist.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The thread ID in the futex word at <i>uaddr2</i> does not exist.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.31.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
