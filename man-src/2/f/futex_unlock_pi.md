---
title: "FUTEX_UNLOCK_PI(2)"
name: "futex_unlock_pi"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_unlock_pi/"
description: "futex_unlock_pi – unlock a priority‐inheritance futex"
---

<p>FUTEX_UNLOCK_PI – unlock a priority‐inheritance futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_UNLOCK_PI);</code></pre><h2>DESCRIPTION</h2>
<p>This operation wakes the top priority waiter that is waiting in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on the futex address provided by the <i>uaddr</i> argument.</p>
<p>This is called when the user-space value at <i>uaddr</i> cannot be changed atomically from a TID (of the owner) to 0.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_UNLOCK_PI</b> returns 0 if the futex was successfully unlocked.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state. This indicates either state corruption or that the kernel found a waiter on <i>uaddr</i> which is waiting via <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const).</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>A run-time check determined that the operation is not available. The PI-futex operations are not implemented on all architectures and are not supported on some CPU variants.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not own the lock represented by the futex word.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
