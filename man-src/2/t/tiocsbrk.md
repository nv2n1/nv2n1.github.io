---
title: "TIOCSBRK(2)"
name: "tiocsbrk"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocsbrk/"
description: "TCSBRK, TCSBRKP, TIOCSBRK, TIOCCBRK – sending a break"
---

<p>TCSBRK, TCSBRKP, TIOCSBRK, TIOCCBRK – sending a break</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of T*BRK* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TCSBRK, int arg);
int ioctl(int fd, TCSBRKP, int arg);
int ioctl(int fd, TIOCSBRK);
int ioctl(int fd, TIOCCBRK);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TCSBRK</b></dt> 
<dd>Equivalent to <i>tcsendbreak(fd, arg)</i>.</dd>
<dd>If the terminal is using asynchronous serial data transmission, and <i>arg</i> is zero, then send a break (a stream of zero bits) for between 0.25 and 0.5 seconds. If the terminal is not using asynchronous serial data transmission, then either a break is sent, or the function returns without doing anything. When <i>arg</i> is nonzero, nobody knows what will happen.</dd> 
 
<dd>(SVr4, UnixWare, Solaris, and Linux treat <i>tcsendbreak(fd,arg)</i> with nonzero <i>arg</i> like <i>tcdrain(fd)</i>. SunOS treats <i>arg</i> as a multiplier, and sends a stream of bits <i>arg</i> times as long as done for zero <i>arg</i>. DG/UX and AIX treat <i>arg</i> (when nonzero) as a time interval measured in milliseconds. HP-UX ignores <i>arg</i>.)</dd></dl>
<dl> 
<dt><b>TCSBRKP</b></dt> 
<dd>So-called &quot;POSIX version&quot; of <b>TCSBRK</b>. It treats nonzero <i>arg</i> as a time interval measured in deciseconds, and does nothing when the driver does not support breaks.</dd> 
<dt><b>TIOCSBRK</b></dt> 
<dd>Turn break on, that is, start sending zero bits.</dd> 
<dt><b>TIOCCBRK</b></dt> 
<dd>Turn break off, that is, stop sending zero bits.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
