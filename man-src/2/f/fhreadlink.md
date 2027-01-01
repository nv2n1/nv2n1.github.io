---
title: "fhreadlink(2)"
name: "fhreadlink"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fhreadlink/"
description: "fhreadlink – read value of a symbolic link"
---

<p><code>fhreadlink</code> – read value of a symbolic link</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/mount.h&gt;
int
fhreadlink(fhandle_t *fhp, char *buf, size_t bufsize);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fhreadlink</code>() system call places the contents of the symbolic link <var>fhp</var> in the buffer <var>buf</var>, which has size <var>bufsiz</var>. The <code>fhreadlink</code>() system call does not append a <code>NUL</code> character to <var>buf</var>.</p> <h2>RETURN VALUES</h2>
<p>The call returns the count of characters placed in the buffer if it succeeds, or a -1 if an error occurs, placing the error code in the global variable <var>errno</var>.</p> <h2>ERRORS</h2>
<p>The <code>readlink</code>() system call will fail if:</p>
<dl> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the file handle <var>fhp</var>.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The named file is not a symbolic link.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>buf</var> argument extends outside the process's allocated address space.</dd> 
<dt>[<code>ESTALE</code>]</dt> 
<dd>The file handle <var>fhp</var> is no longer valid</dd>
</dl> <h2>SEE ALSO</h2>
<p>fhstat(2), fhlink(2),</p>
