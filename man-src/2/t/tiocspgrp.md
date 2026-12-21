---
title: "TIOCSPGRP(2)"
name: "tiocspgrp"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocspgrp/"
description: "TIOCGPGRP, TIOCSPGRP, TIOCGSID – process group and session ID"
---

<p>TIOCGPGRP, TIOCSPGRP, TIOCGSID – process group and session ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCGPGRP, pid_t *argp);
int ioctl(int fd, TIOCSPGRP, const pid_t *argp);
int ioctl(int fd, TIOCGSID, pid_t *argp);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCGPGRP</b></dt> 
<dd>When successful, equivalent to <i>*argp = tcgetpgrp(fd)</i>.</dd>
<dd>Get the process group ID of the foreground process group on this terminal.</dd></dl>
<dl> 
<dt><b>TIOCSPGRP</b></dt> 
<dd>Equivalent to <i>tcsetpgrp(fd, *argp)</i>.</dd>
<dd>Set the foreground process group ID of this terminal.</dd></dl>
<dl> 
<dt><b>TIOCGSID</b></dt> 
<dd>When successful, equivalent to <i>*argp = tcgetsid(fd)</i>.</dd>
<dd>Get the session ID of the given terminal. This fails with the error <b>ENOTTY</b> if the terminal is not a master pseudoterminal and not our controlling terminal. Strange.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTTY</b></dt> 
<dd>The terminal is not a master pseudoterminal and not our controlling terminal.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/3-tcgetpgrp/">tcgetpgrp</a></b>(3), <b><a href="/docs/linux/man/3-tcsetpgrp/">tcsetpgrp</a></b>(3), <b><a href="/docs/linux/man/3-tcgetsid/">tcgetsid</a></b>(3)</p>
