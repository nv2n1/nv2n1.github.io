---
title: "TIOCGETD(2)"
name: "tiocgetd"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocgetd/"
description: "TIOCGETD, TIOCSETD – get or set the line discipline of the terminal"
---

<p>TIOCGETD, TIOCSETD – get or set the line discipline of the terminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*ETD constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCGETD, int *argp);
int ioctl(int fd, TIOCSETD, const int *argp);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCGETD</b></dt> 
<dd>Get the line discipline of the terminal.</dd> 
<dt><b>TIOCSETD</b></dt> 
<dd>Set the line discipline of the terminal.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
