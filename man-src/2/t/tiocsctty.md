---
title: "TIOCSCTTY(2)"
name: "tiocsctty"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocsctty/"
description: "TIOCSCTTY, TIOCNOTTY – controlling the terminal"
---

<p>TIOCSCTTY, TIOCNOTTY – controlling the terminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*TTY constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCSCTTY, int arg);
int ioctl(int fd, TIOCNOTTY);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCSCTTY</b></dt> 
<dd>Make the given terminal the controlling terminal of the calling process. The calling process must be a session leader and not have a controlling terminal already. For this case, <i>arg</i> should be specified as zero.</dd>
<dd>If this terminal is already the controlling terminal of a different session group, then the ioctl fails with <b>EPERM</b>, unless the caller has the <b>CAP_SYS_ADMIN</b> capability and <i>arg</i> equals 1, in which case the terminal is stolen, and all processes that had it as controlling terminal lose it.</dd></dl>
<dl> 
<dt><b>TIOCNOTTY</b></dt> 
<dd>If the given terminal was the controlling terminal of the calling process, give up this controlling terminal. If the process was session leader, then send <b>SIGHUP</b> and <b>SIGCONT</b> to the foreground process group and all processes in the current session lose their controlling terminal.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
