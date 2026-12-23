---
title: "_llseek(2)"
name: "_llseek"
section: "2"
letter: "_"
url: "/docs/linux/man/2-_llseek/"
description: "_llseek – reposition read/write file offset"
---

<p>_llseek – reposition read/write file offset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS__llseek, unsigned int fd, unsigned long offset_high,
            unsigned long offset_low, loff_t *result,
            unsigned int whence);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>_llseek</b>() system call repositions the offset of the open file description associated with the file descriptor <i>fd</i> to the value</p>
<div>(offset_high &lt;&lt; 32) | offset_low</div>
<p>This new offset is a byte offset relative to the beginning of the file, the current file offset, or the end of the file, depending on whether <i>whence</i> is <b>SEEK_SET</b>, <b>SEEK_CUR</b>, or <b>SEEK_END</b>, respectively.</p>
<p>The new file offset is returned in the argument <i>result</i>. The type <i>loff_t</i> is a 64-bit signed type.</p>
<p>This system call exists on various 32-bit platforms to support seeking to large file offsets.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>_llseek</b>() returns 0. Otherwise, a value of -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not an open file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Problem with copying results to user space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>whence</i> is invalid.</dd>
</dl> <h2>VERSIONS</h2>
<p>You probably want to use the <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) wrapper function instead.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-llseek/">llseek</a></b>(3), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2)</p>
