---
title: "kldload(2)"
name: "kldload"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldload/"
description: "kldload – load KLD files into the kernel"
---

<p><code>kldload</code> – load KLD files into the kernel</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldload(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldload</code>() system call loads a kld file into the kernel using the kernel linker.</p> <h2>RETURN VALUES</h2>
<p>The <code>kldload</code>() system call returns the fileid of the kld file which was loaded into the kernel. If an error occurs, <code>kldload</code>() will return -1 and set <var>errno</var> to indicate the error.</p> <h2>ERRORS</h2>
<p>The named file is loaded unless:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>You do not have access to read the file or link it with the kernel. You should be the root user to be able to use the <code>kld</code> system calls.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>Bad address encountered when adding kld info into the kernel space.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>There is no memory to load the file into the kernel.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file was not found.</dd> 
<dt>[<code>ENOEXEC</code>]</dt> 
<dd>The file format of <var>file</var> was unrecognized.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The supplied <var>file</var> has already been loaded.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldload(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
