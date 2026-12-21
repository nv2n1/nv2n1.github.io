---
title: "TIOCSWINSZ(2)"
name: "tiocswinsz"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocswinsz/"
description: "TIOCGWINSZ, TIOCSWINSZ – get and set window size"
---

<p>TIOCGWINSZ, TIOCSWINSZ – get and set window size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*WINSZ constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCGWINSZ, struct winsize *argp);
int ioctl(int fd, TIOCSWINSZ, const struct winsize *argp);
#include &lt;asm/termios.h&gt;
struct winsize {
    unsigned short ws_row;
    unsigned short ws_col;
    unsigned short ws_xpixel;  /* unused */
    unsigned short ws_ypixel;  /* unused */
};</code></pre><h2>DESCRIPTION</h2>
<p>Window sizes are kept in the kernel, but not used by the kernel (except in the case of virtual consoles, where the kernel will update the window size when the size of the virtual console changes, for example, by loading a new font).</p>
<dl> 
<dt><b>TIOCGWINSZ</b></dt> 
<dd>Get window size.</dd> 
<dt><b>TIOCSWINSZ</b></dt> 
<dd>Set window size.</dd>
</dl>
<p>When the window size changes, a <b>SIGWINCH</b> signal is sent to the foreground process group.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2const)</p>
