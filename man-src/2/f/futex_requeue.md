---
title: "FUTEX_REQUEUE(2)"
name: "futex_requeue"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_requeue/"
description: "futex_requeue – wake some waiters, and requeue others"
---

<p>FUTEX_REQUEUE – wake some waiters, and requeue others</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_REQUEUE,
             uint32_t val, uint32_t val2, uint32_t *uaddr2);</code></pre><h2>DESCRIPTION</h2>
<p>This operation performs the same task as <b><a href="/docs/linux/man/2-futex_cmp_requeue/">FUTEX_CMP_REQUEUE</a></b>(2const), except that the futex word isn't compared.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_REQUEUE</b> returns the number of waiters that were woken up.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr2</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state—that is, it detected a waiter which waits in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on <i>uaddr</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
