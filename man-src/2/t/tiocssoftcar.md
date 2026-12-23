---
title: "TIOCSSOFTCAR(2)"
name: "tiocssoftcar"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocssoftcar/"
description: "TIOCGSOFTCAR, TIOCSSOFTCAR – marking a line as local"
---

<p>TIOCGSOFTCAR, TIOCSSOFTCAR – marking a line as local</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*SOFTCAR constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCGSOFTCAR, int *argp);
int ioctl(int fd, TIOCSSOFTCAR, const int *argp);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCGSOFTCAR</b></dt> 
<dd>(&quot;Get software carrier flag&quot;) Get the status of the CLOCAL flag in the c_cflag field of the <i>termios</i> structure.</dd> 
<dt><b>TIOCSSOFTCAR</b></dt> 
<dd>(&quot;Set software carrier flag&quot;) Set the CLOCAL flag in the <i>termios</i> structure when *<i>argp</i> is nonzero, and clear it otherwise.</dd>
</dl>
<p>If the <b>CLOCAL</b> flag for a line is off, the hardware carrier detect (DCD) signal is significant, and an <b><a href="/docs/linux/man/2-open/">open</a></b>(2) of the corresponding terminal will block until DCD is asserted, unless the <b>O_NONBLOCK</b> flag is given. If <b>CLOCAL</b> is set, the line behaves as if DCD is always asserted. The software carrier flag is usually turned on for local devices, and is off for lines with modems.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
