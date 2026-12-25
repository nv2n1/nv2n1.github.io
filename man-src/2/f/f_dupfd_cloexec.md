---
title: "F_DUPFD_CLOEXEC(2)"
name: "f_dupfd_cloexec"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_dupfd_cloexec/"
description: "F_DUPFD, F_DUPFD_CLOEXEC – duplicate a file descriptor"
---

<p>F_DUPFD, F_DUPFD_CLOEXEC – duplicate a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, F_DUPFD, int arg);
int fcntl(int fd, F_DUPFD_CLOEXEC, int arg);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>F_DUPFD</b></dt> 
<dd>Duplicate the file descriptor <i>fd</i> using the lowest-numbered available file descriptor greater than or equal to <i>arg</i>. This is different from <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2), which uses exactly the file descriptor specified.</dd>
<dd>On success, the new file descriptor is returned.</dd> 
 
<dd>See <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2) for further details.</dd></dl>
<dl> 
<dt><b>F_DUPFD_CLOEXEC</b></dt> 
<dd>As for <b>F_DUPFD</b>, but additionally set the close-on-exec flag for the duplicate file descriptor. Specifying this flag permits a program to avoid an additional <b><a href="/docs/linux/man/2-f_setfd/">F_SETFD</a></b>(2const) operation to set the <b>FD_CLOEXEC</b> flag. For an explanation of why this flag is useful, see the description of <b>O_CLOEXEC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The new file descriptor.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>arg</i> is negative or is greater than the maximum allowable value (see the discussion of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1-2024 specifies <b>F_DUPFD_CLOFORK</b>, but Linux doesn't support it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>F_DUPFD</b></dt> 
<dd>SVr4, 4.3BSD, POSIX.1-1988.</dd> 
<dt><b>F_DUPFD_CLOEXEC</b></dt> 
<dd>Linux 2.6.24. POSIX.1-2008. (To get this definition, define <b>_POSIX_C_SOURCE</b> with the value 200809L or greater, or <b>_XOPEN_SOURCE</b> with the value 700 or greater.)</dd>
</dl> <h2>CAVEATS</h2>
<p>The errors returned by <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2) are different from those returned by <b>F_DUPFD</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
