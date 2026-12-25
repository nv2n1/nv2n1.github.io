---
title: "FUTEX_TRYLOCK_PI(2)"
name: "futex_trylock_pi"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_trylock_pi/"
description: "futex_trylock_pi – try to lock a priority-inheritance futex"
---

<p>FUTEX_TRYLOCK_PI – try to lock a priority-inheritance futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_TRYLOCK_PI);</code></pre><h2>DESCRIPTION</h2>
<p>This operation tries to acquire the lock at <i>uaddr</i>. It is invoked when a user-space atomic acquire did not succeed because the futex word was not 0.</p>
<p>Because the kernel has access to more state information than user space, acquisition of the lock might succeed if performed by the kernel in cases where the futex word (i.e., the state information accessible to use-space) contains stale state (<b>FUTEX_WAITERS</b> and/or <b>FUTEX_OWNER_DIED</b>). This can happen when the owner of the futex died. User space cannot handle this condition in a race-free manner, but the kernel can fix this up and acquire the futex.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_TRYLOCK_PI</b> Returns 0 if the futex was successfully locked.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The futex owner thread ID of <i>uaddr</i> is about to exit, but has not yet handled the internal state cleanup. Try again.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The futex word at <i>uaddr</i> is already locked by the caller.</dd> 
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
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
