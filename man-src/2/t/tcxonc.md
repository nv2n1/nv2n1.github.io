---
title: "TCXONC(2)"
name: "tcxonc"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tcxonc/"
description: "tcxonc – software flow control"
---

<p>TCXONC – software flow control</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TCXONC */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TCXONC, int arg);</code></pre><h2>DESCRIPTION</h2>
<p>Equivalent to <i>tcflow(fd, arg)</i>.</p>
<p>See <b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3) for the argument values <b>TCOOFF</b>, <b>TCOON</b>, <b>TCIOFF</b>, <b>TCION</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/3-tcflow/">tcflow</a></b>(3), <b><a href="/docs/linux/man/7-termios/">termios</a></b>(7)</p>
