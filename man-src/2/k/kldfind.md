---
title: "kldfind(2)"
name: "kldfind"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldfind/"
description: "kldfind – returns the fileid of a kld file"
---

<p><code>kldfind</code> – returns the fileid of a kld file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldfind(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldfind</code>() system call returns the fileid of the kld file referenced by <var>file</var>.</p> <h2>RETURN VALUES</h2>
<p>The <code>kldfind</code>() system call returns the fileid of the kld file referenced by <var>file</var>. Upon error, <code>kldfind</code>() returns -1 and sets <var>errno</var> to indicate the error.</p> <h2>ERRORS</h2>
<p><var>errno</var> is set to the following if <code>kldfind</code>() fails:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The data required for this operation could not be read from the kernel space.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file specified is not loaded in the kernel.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfirstmod(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
