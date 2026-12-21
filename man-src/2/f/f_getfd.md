---
title: "F_GETFD(2)"
name: "f_getfd"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_getfd/"
description: "F_GETFD, F_SETFD – get/set file descriptor flags"
---

<p>F_GETFD, F_SETFD – get/set file descriptor flags</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, F_GETFD);
int fcntl(int fd, F_SETFD, int arg);</code></pre><h2>DESCRIPTION</h2>
<p>These operations manipulate the flags associated with a file descriptor. Currently, only one such flag is defined: <b>FD_CLOEXEC</b>, the close-on-exec flag. If the <b>FD_CLOEXEC</b> bit is set, the file descriptor will automatically be closed during a successful <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). (If the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) fails, the file descriptor is left open.) If the <b>FD_CLOEXEC</b> bit is not set, the file descriptor will remain open across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<dl> 
<dt><b>F_GETFD</b></dt> 
<dd>Return (as the function result) the file descriptor flags; <i>arg</i> is ignored.</dd> 
<dt><b>F_SETFD</b></dt> 
<dd>Set the file descriptor flags to the value specified by <i>arg</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>F_GETFD</b></dt> 
<dd>Value of file descriptor flags.</dd> 
<dt><b>F_SETFD</b></dt> 
<dd>Zero.</dd>
</dl>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, POSIX.1-1988.</p> <h2>CAVEATS</h2>
<p>In multithreaded programs, using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) <b>F_SETFD</b> to set the close-on-exec flag at the same time as another thread performs a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) plus <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) is vulnerable to a race condition that may unintentionally leak the file descriptor to the program executed in the child process. See the discussion of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for details and a remedy to the problem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
