---
title: "FUTEX_WAKE(2)"
name: "futex_wake"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_wake/"
description: "futex_wake – wake waiters that are inside FUTEX_WAIT"
---

<p>FUTEX_WAKE – wake waiters that are inside FUTEX_WAIT</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE, uint32_t val);</code></pre><h2>DESCRIPTION</h2>
<p>This operation wakes at most <i>val</i> of the waiters that are waiting (e.g., inside <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const)) on the futex word at the address <i>uaddr</i>.</p>
<p>Most commonly, <i>val</i> is specified as either 1 (wake up a single waiter) or <b>INT_MAX</b> (wake up all waiters).</p>
<p>No guarantee is provided about which waiters are awoken (e.g., a waiter with a higher scheduling priority is not guaranteed to be awoken in preference to a waiter with a lower priority).</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_WAKE</b> returns the number of waiters that were woken up.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state—that is, it detected a waiter which waits in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on <i>uaddr</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
