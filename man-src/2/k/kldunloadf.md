---
title: "kldunloadf(2)"
name: "kldunloadf"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldunloadf/"
description: "kldunload, kldunloadf – unload kld files"
---

<p><code>kldunload</code>, <code>kldunloadf</code> – unload kld files</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldunload(int fileid);
int
kldunloadf(int fileid, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldunload</code>() system call unloads a kld file from the kernel that was previously linked via kldload(2).</p>
<p>The <code>kldunloadf</code>() system call accepts an additional flags argument, which may be one of <code>LINKER_UNLOAD_NORMAL</code>, giving the same behavior as <code>kldunload</code>(), or <code>LINKER_UNLOAD_FORCE</code>, which causes the unload to ignore a failure to quiesce the module.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The file referred to by <var>fileid</var> is unloaded unless:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>You do not have access to unlink the file from the kernel.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file was not found.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>You attempted to unload a file linked by the kernel.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>kldunloadf</code>() system call was passed invalid flags.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldfirstmod(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldunload(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
