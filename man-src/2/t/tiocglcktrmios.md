---
title: "TIOCGLCKTRMIOS(2)"
name: "tiocglcktrmios"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocglcktrmios/"
description: "TIOCGLCKTRMIOS, TIOCSLCKTRMIOS – locking the termios structre"
---

<p>TIOCGLCKTRMIOS, TIOCSLCKTRMIOS – locking the termios structre</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*CLKTRMIOS constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCGLCKTRMIOS, struct termios *argp);
int ioctl(int fd, TIOCSLCKTRMIOS, const struct termios *argp);
#include &lt;asm/termbits.h&gt;
struct termios;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>termios</i> structure of a terminal can be locked. The lock is itself a <i>termios</i> structure, with nonzero bits or fields indicating a locked value.</p>
<dl> 
<dt><b>TIOCGLCKTRMIOS</b></dt> 
<dd>Gets the locking status of the <i>termios</i> structure of the terminal.</dd> 
<dt><b>TIOCSLCKTRMIOS</b></dt> 
<dd>Sets the locking status of the <i>termios</i> structure of the terminal. Only a process with the <b>CAP_SYS_ADMIN</b> capability can do this.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>CAVEATS</h2>
<p>Please note that <b>struct termios</b> from <i>&lt;asm/termbits.h&gt;</i> is different and incompatible with <b>struct termios</b> from <i>&lt;termios.h&gt;</i>. These ioctl calls require <b>struct termios</b> from <i>&lt;asm/termbits.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/2-tcsets/">TCSETS</a></b>(2const)</p>
