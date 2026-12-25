---
title: "FUTEX_CMP_REQUEUE(2)"
name: "futex_cmp_requeue"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_cmp_requeue/"
description: "FUTEX_CMP_REQUEUE – compare a futex, wake some waiters, and requeue others"
---

<p>FUTEX_CMP_REQUEUE – compare a futex, wake some waiters, and requeue others</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_CMP_REQUEUE,
             uint32_t val, uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);</code></pre><h2>DESCRIPTION</h2>
<p>This operation first checks whether the location <i>uaddr</i> still contains the value <i>val3</i>. If not, the operation fails with the error <b>EAGAIN</b>. Otherwise, the operation wakes up a maximum of <i>val</i> waiters that are waiting on the futex at <i>uaddr</i>. If there are more than <i>val</i> waiters, then the remaining waiters are removed from the wait queue of the source futex at <i>uaddr</i> and added to the wait queue of the target futex at <i>uaddr2</i>. The <i>val2</i> argument specifies an upper limit on the number of waiters that are requeued to the futex at <i>uaddr2</i>.</p>
<p>The load from <i>uaddr</i> is an atomic memory access (i.e., using atomic machine instructions of the respective architecture). This load, the comparison with <i>val3</i>, and the requeueing of any waiters are performed atomically and totally ordered with respect to other operations on the same futex word.</p>
<p>Typical values to specify for <i>val</i> are 0 or 1. (Specifying <i>val</i> as <b>INT_MAX</b> is not useful, because it would make the <b>FUTEX_CMP_REQUEUE</b> operation equivalent to <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const).) The limit value specified via <i>val2</i> is typically either 1 or <b>INT_MAX</b>. (Specifying <i>val2</i> as 0 is not useful, because it would make the <b>FUTEX_CMP_REQUEUE</b> operation equivalent to <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const).)</p>
<p>The <b>FUTEX_CMP_REQUEUE</b> operation was added as a replacement for the earlier <b><a href="/docs/linux/man/2-futex_requeue/">FUTEX_REQUEUE</a></b>(2const). The difference is that the check of the value at <i>uaddr</i> can be used to ensure that requeueing happens only under certain conditions, which allows race conditions to be avoided in certain use cases.</p>
<p>Both <b><a href="/docs/linux/man/2-futex_requeue/">FUTEX_REQUEUE</a></b>(2const) and <b>FUTEX_CMP_REQUEUE</b> can be used to avoid &quot;thundering herd&quot; wake-ups that could occur when using <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) in cases where all of the waiters that are woken need to acquire another futex. Consider the following scenario, where multiple waiter threads are waiting on B, a wait queue implemented using a futex:</p>

<pre>lock(A)
while (!check_value(V)) {
    unlock(A);
    block_on(B);
    lock(A);
};
unlock(A);
</pre><p>If a waker thread used <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const), then all waiters waiting on B would be woken up, and they would all try to acquire lock A. However, waking all of the threads in this manner would be pointless because all except one of the threads would immediately block on lock A again. By contrast, a requeue operation wakes just one waiter and moves the other waiters to lock A, and when the woken waiter unlocks A then the next waiter can proceed.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_CMP_REQUEUE</b> returns the total number of waiters that were woken up or requeued to the futex for the futex word at <i>uaddr2</i>. If this value is greater than <i>val</i>, then the difference is the number of waiters requeued to the futex for the futex word at <i>uaddr2</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The value pointed to by <i>uaddr</i> is not equal to the expected value <i>val3</i>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr2</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state—that is, it detected a waiter which waits in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on <i>uaddr</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.7.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
