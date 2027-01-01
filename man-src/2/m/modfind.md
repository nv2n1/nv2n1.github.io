---
title: "modfind(2)"
name: "modfind"
section: "2"
letter: "m"
url: "/docs/linux/man/2-modfind/"
description: "modfind – returns the modid of a kernel module"
---

<p><code>modfind</code> – returns the modid of a kernel module</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/module.h&gt;
int
modfind(const char *modname);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>modfind</code>() system call returns the modid of the kernel module referenced by <var>modname</var>.</p> <h2>RETURN VALUES</h2>
<p>The <code>modfind</code>() system call returns the modid of the kernel module referenced by <var>modname</var>. Upon error, <code>modfind</code>() returns -1 and sets <var>errno</var> to indicate the error.</p> <h2>ERRORS</h2>
<p><var>errno</var> is set to the following if <code>modfind</code>() fails:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The data required for this operation could not be read from the kernel space.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file specified is not loaded in the kernel.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfnext(2), modnext(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
