---
title: "ioctl_fs(2)"
name: "ioctl_fs"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_fs/"
description: "ioctl_fs – filesystem operations"
---

<p>ioctl_fs – filesystem operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fs.h&gt;  /* Definition of op constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The following <i>op</i> values are available.</p> <h3>Share some of the data of one file with another file</h3>
<dl> 
<dt><b>FICLONE</b>(2const)</dt> 
 
<dt><b>FICLONERANGE</b>(2const)</dt> 
 
<dt><b>FIDEDUPERANGE</b>(2const)</dt> 

</dl> <h3>Operations for inode flags</h3>
<dl> 
<dt><b>FS_IOC_GETFLAGS</b>(2const)</dt> 
 
<dt><b>FS_IOC_SETFLAGS</b>(2const)</dt> 

</dl> <h3>Get or set a filesystem label</h3>
<dl> 
<dt><b>FS_IOC_GETFSLABEL</b>(2const)</dt> 
 
<dt><b>FS_IOC_SETFSLABEL</b>(2const)</dt> 

</dl> <h3>Get and/or clear page flags</h3>
<dl> 
<dt><b>PAGEMAP_SCAN</b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, a nonnegative value is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
