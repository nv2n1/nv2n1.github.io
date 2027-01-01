---
title: "getfsstat(2)"
name: "getfsstat"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getfsstat/"
description: "getfsstat – get list of all mounted file systems"
---

<p><code>getfsstat</code> – get list of all mounted file systems</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/ucred.h&gt;
#include &lt;sys/mount.h&gt;
int
getfsstat(struct statfs *buf, long bufsize, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getfsstat</code>() system call returns information about all mounted file systems. The <var>buf</var> argument is a pointer to <var>statfs</var> structures, as described in <a href="/docs/linux/man/2-statfs/">statfs</a>(2).</p>
<p>Fields that are undefined for a particular file system are set to -1. The buffer is filled with an array of <var>statfs</var> structures, one for each mounted file system up to the byte count specified by <var>bufsize</var>. Note, the <var>bufsize</var> argument is the number of bytes that <var>buf</var> can hold, not the count of statfs structures it will hold.</p>
<p>If <var>buf</var> is given as NULL, <code>getfsstat</code>() returns just the number of mounted file systems.</p>
<p>Normally <var>mode</var> should be specified as <code>MNT_WAIT</code>. If <var>mode</var> is set to <code>MNT_NOWAIT</code>, <code>getfsstat</code>() will return the information it has available without requesting an update from each file system. Thus, some of the information will be out of date, but <code>getfsstat</code>() will not block waiting for information from a file system that is unable to respond. It will also skip any file system that is in the process of being unmounted, even if the unmount would eventually fail.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the number of <var>statfs</var> structures is returned. Otherwise, -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getfsstat</code>() system call fails if one or more of the following are true:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>buf</var> argument points to an invalid address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd><var>mode</var> is set to a value other than <code>MNT_WAIT</code> or <code>MNT_NOWAIT</code>.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-statfs/">statfs</a>(2), <a href="/docs/linux/man/5-fstab/">fstab</a>(5), <a href="/docs/linux/man/8-mount/">mount</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>getfsstat</code>() system call first appeared in 4.4BSD.</p>
