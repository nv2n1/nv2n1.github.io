---
title: "TIOCSTI(2)"
name: "tiocsti"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocsti/"
description: "TIOCSTI – faking input"
---

<p>TIOCSTI – faking input</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOCSTI */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCSTI, const char *argp);</code></pre><h2>DESCRIPTION</h2>
<p>Insert the given byte in the input queue.</p>
<p>Since Linux 6.2, this operation may require the <b>CAP_SYS_ADMIN</b> capability (if the <i>dev.tty.legacy_tiocsti</i> sysctl variable is set to false).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
