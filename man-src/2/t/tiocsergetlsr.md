---
title: "TIOCSERGETLSR(2)"
name: "tiocsergetlsr"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocsergetlsr/"
description: "FIONREAD, TIOCINQ, TIOCOUTQ, TCFLSH, TIOCSERGETLSR – buffer count and flushing"
---

<p>FIONREAD, TIOCINQ, TIOCOUTQ, TCFLSH, TIOCSERGETLSR – buffer count and flushing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FIONREAD, int *argp);
int ioctl(int fd, TIOCINQ, int *argp);
int ioctl(int fd, TIOCOUTQ, int *argp);
int ioctl(int fd, TCFLSH, int arg);
int ioctl(int fd, TIOCSERGETLSR, int *argp);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>FIONREAD</b></dt> 
<dd>Get the number of bytes in the input buffer.</dd> 
<dt><b>TIOCINQ</b></dt> 
<dd>Same as <b>FIONREAD</b>.</dd> 
<dt><b>TIOCOUTQ</b></dt> 
<dd>Get the number of bytes in the output buffer.</dd> 
<dt><b>TCFLSH</b></dt> 
<dd>Equivalent to <i>tcflush(fd, arg)</i>.</dd>
<dd>See <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3) for the argument values <b>TCIFLUSH</b>, <b>TCOFLUSH</b>, <b>TCIOFLUSH</b>.</dd></dl>
<dl> 
<dt><b>TIOCSERGETLSR</b></dt> 
<dd>Get line status register. Status register has <b>TIOCSER_TEMT</b> bit set when output buffer is empty and also hardware transmitter is physically empty.</dd>
<dd>Does not have to be supported by all serial tty drivers.</dd> 
 
<dd><b><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></b>(3) does not wait and returns immediately when <b>TIOCSER_TEMT</b> bit is set.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3), <b><a href="/docs/linux/man/7-termios/">termios</a></b>(7)</p>
