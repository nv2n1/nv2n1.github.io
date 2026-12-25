---
title: "FUTEX_LOCK_PI2(2)"
name: "futex_lock_pi2"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_lock_pi2/"
description: "futex_lock_pi2 – lock a priority‐inheritance futex"
---

<p>FUTEX_LOCK_PI2 – lock a priority‐inheritance futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_LOCK_PI2, 0,
             const struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This operation is the same as <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const), except that the clock against which <i>timeout</i> is measured is selectable.</p>
<p>By default, the (absolute) timeout specified in <i>timeout</i> is measured against the <b>CLOCK_MONOTONIC</b> clock.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.14.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
