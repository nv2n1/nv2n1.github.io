---
title: "TIOCCONS(2)"
name: "tioccons"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tioccons/"
description: "TIOCCONS – redirecting console output"
---

<p>TIOCCONS – redirecting console output</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOCCONS */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCCONS);</code></pre><h2>DESCRIPTION</h2>
<p>Redirect output that would have gone to <i>/dev/console</i> or <i>/dev/tty0</i> to the given terminal. If that was a pseudoterminal master, send it to the slave.</p>
<p>Only a process with the <b>CAP_SYS_ADMIN</b> capability may do this.</p>
<p>If output was redirected already, then <b>EBUSY</b> is returned, but redirection can be stopped by using this ioctl with <i>fd</i> pointing at <i>/dev/console</i> or <i>/dev/tty0</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>Output was redirected already.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>HISTORY</h2>
<p>Before Linux 2.6.10, anybody can do this as long as the output was not redirected yet; <b>CAP_SYS_ADMIN</b> was not necessary.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
