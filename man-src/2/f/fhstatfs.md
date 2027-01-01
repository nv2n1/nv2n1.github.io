---
title: "fhstatfs(2)"
name: "fhstatfs"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fhstatfs/"
description: "fhopen, fhstat, fhstatfs – access file via file handle"
---

<p><code>fhopen</code>, <code>fhstat</code>, <code>fhstatfs</code> – access file via file handle</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/mount.h&gt;
#include &lt;sys/stat.h&gt;
int
fhopen(const fhandle_t *fhp, int flags);
int
fhstat(const fhandle_t *fhp, struct stat *sb);
int
fhstatfs(const fhandle_t *fhp, struct statfs *buf);</code></pre><h2>DESCRIPTION</h2>
<p>These system calls provide a means to access a file given the file handle <var>fhp</var>. As this method bypasses directory access restrictions, these calls are restricted to the superuser.</p>
<p>The <code>fhopen</code>() system call opens the file referenced by <var>fhp</var> for reading and/or writing as specified by the argument <var>flags</var> and returns the file descriptor to the calling process. The <var>flags</var> argument is specified by <i>or</i>'ing together the flags used for the <a href="/docs/linux/man/2-open/">open</a>(2) system call. All said flags are valid except for <code>O_CREAT</code>.</p>
<p>The <code>fhstat</code>() and <code>fhstatfs</code>() system calls provide the functionality of the <a href="/docs/linux/man/2-fstat/">fstat</a>(2) and <a href="/docs/linux/man/2-fstatfs/">fstatfs</a>(2) calls except that they return information for the file referred to by <var>fhp</var> rather than an open file.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>fhopen</code>() returns the file descriptor for the opened file; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p> <br/> The <code>fhstat</code>() and <code>fhstatfs</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>In addition to the errors returned by <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), and <a href="/docs/linux/man/2-fstatfs/">fstatfs</a>(2) respectively, <code>fhopen</code>(), <code>fhstat</code>(), and <code>fhstatfs</code>() will return</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Calling <code>fhopen</code>() with <code>O_CREAT</code> set.</dd> 
<dt>[<code>ESTALE</code>]</dt> 
<dd>The file handle <var>fhp</var> is no longer valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-fstatfs/">fstatfs</a>(2), getfh(2), <a href="/docs/linux/man/2-open/">open</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>fhopen</code>(), <code>fhstat</code>(), and <code>fhstatfs</code>() system calls first appeared in NetBSD 1.5 and were adapted to FreeBSD 4.0 by Alfred Perlstein.</p> <h2>AUTHORS</h2>
<p>This manual page was written by William Studenmund for NetBSD.</p>
