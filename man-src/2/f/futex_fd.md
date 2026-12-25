---
title: "FUTEX_FD(2)"
name: "futex_fd"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_fd/"
description: "futex_fd – create a file descriptor associated with a futex"
---

<p>FUTEX_FD – create a file descriptor associated with a futex</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]]
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_FD, uint32_t val);</code></pre><h2>DESCRIPTION</h2>
<p>This operation creates a file descriptor that is associated with the futex at <i>uaddr</i>. The caller must close the returned file descriptor after use.</p>
<p>When another process or thread performs a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) on the futex word, the file descriptor indicates as being readable with <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
<p>The file descriptor can be used to obtain asynchronous notifications: if <i>val</i> is nonzero, then, when another process or thread executes a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const), the caller will receive the signal number that was passed in <i>val</i>.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_FD</b> Returns the new file descriptor associated with the futex.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The signal number supplied in <i>val</i> is invalid.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>From Linux 2.6.0 up to and including Linux 2.6.25.</p>
<p>Because it was inherently racy, <b>FUTEX_FD</b> has been removed from Linux 2.6.26 onward.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
