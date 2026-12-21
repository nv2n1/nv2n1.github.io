---
title: "TIOCTTYGSTRUCT(2)"
name: "tiocttygstruct"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocttygstruct/"
description: "TIOCTTYGSTRUCT – kernel debugging"
---

<p>TIOCTTYGSTRUCT – kernel debugging</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCTTYGSTRUCT, struct tty_struct *argp);
#include &lt;linux/tty.h&gt;
struct tty_struct;</code></pre><h2>DESCRIPTION</h2>
<p>Get the <i>tty_struct</i> corresponding to <i>fd</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>HISTORY</h2>
<p>This operation was removed in Linux 2.5.67.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
