---
title: "TIOCGEXCL(2)"
name: "tiocgexcl"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tiocgexcl/"
description: "TIOCEXCL, TIOCGEXCL, TIOCNXCL – exclusive mode"
---

<p>TIOCEXCL, TIOCGEXCL, TIOCNXCL – exclusive mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/termbits.h&gt;  /* Definition of TIOC*XCL constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCEXCL);
int ioctl(int fd, TIOCGEXCL, int *argp);
int ioctl(int fd, TIOCNXCL);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>TIOCEXCL</b></dt> 
<dd>Put the terminal into exclusive mode. No further <b><a href="/docs/linux/man/2-open/">open</a></b>(2) operations on the terminal are permitted. (They fail with <b>EBUSY</b>, except for a process with the <b>CAP_SYS_ADMIN</b> capability.)</dd> 
<dt><b>TIOCGEXCL</b></dt> 
<dd>If the terminal is currently in exclusive mode, place a nonzero value in the location pointed to by <i>argp</i>; otherwise, place zero in <i>*argp</i>.</dd> 
<dt><b>TIOCNXCL</b></dt> 
<dd>Disable exclusive mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>TIOCGEXCL</b></dt> 
<dd>Linux 3.8.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)</p>
