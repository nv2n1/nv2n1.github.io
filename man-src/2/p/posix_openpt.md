---
title: "posix_openpt(2)"
name: "posix_openpt"
section: "2"
letter: "p"
url: "/docs/linux/man/2-posix_openpt/"
description: "posix_openpt – open a pseudo-terminal device"
---

<p><code>posix_openpt</code> – open a pseudo-terminal device</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;stdlib.h&gt;
int
posix_openpt(int oflag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>posix_openpt</code>() function allocates a new pseudo-terminal and establishes a connection with its master device. A slave device shall be created in /dev/pts. After the pseudo-terminal has been allocated, the slave device should have the proper permissions before it can be used (see <a href="/docs/linux/man/3-grantpt/">grantpt</a>(3)). The name of the slave device can be determined by calling <a href="/docs/linux/man/3-ptsname/">ptsname</a>(3).</p>
<p>The file status flags and file access modes of the open file description shall be set according to the value of <var>oflag</var>. Values for <var>oflag</var> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>O_RDWR</code></dt> 
<dd>Open for reading and writing.</dd> 
<dt><code>O_NOCTTY</code></dt> 
<dd>If set <code>posix_openpt</code>() shall not cause the terminal device to become the controlling terminal for the process.</dd> 
<dt><code>O_CLOEXEC</code></dt> 
<dd>Set the close-on-exec flag for the new file descriptor.</dd>
</dl>
<p>The <code>posix_openpt</code>() function shall fail when <var>oflag</var> contains other values.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the <code>posix_openpt</code>() function shall allocate a new pseudo-terminal device and return a non-negative integer representing a file descriptor, which is connected to its master device. Otherwise, -1 shall be returned and errno set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>posix_openpt</code>() function shall fail if:</p>
<dl> 
<dt>[<code>ENFILE</code>]</dt> 
<dd>The system file table is full.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of <var>oflag</var> is not valid.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>Out of pseudo-terminal resources.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ptsname/">ptsname</a>(3), <a href="/docs/linux/man/4-pts/">pts</a>(4), <a href="/docs/linux/man/4-tty/">tty</a>(4)</p> <h2>STANDARDS</h2>
<p>The <code>posix_openpt</code>() function conforms to IEEE Std 1003.1-2001 (“POSIX.1”). The ability to use <code>O_CLOEXEC</code> is an extension to the standard.</p> <h2>HISTORY</h2>
<p>The <code>posix_openpt</code>() function appeared in FreeBSD 5.0. In FreeBSD 8.0, this function was changed to a system call.</p> <h2>NOTES</h2>
<p>The flag <code>O_NOCTTY</code> is included for compatibility; in FreeBSD, opening a terminal does not cause it to become a process's controlling terminal.</p> <h2>AUTHORS</h2>
<p>Ed Schouten &lt;<a href="mailto:ed@FreeBSD.org">ed@FreeBSD.org</a>&gt;</p>
