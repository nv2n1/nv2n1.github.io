---
title: "getfhat(2)"
name: "getfhat"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getfhat/"
description: "getfh, lgetfh, getfhat – get file handle"
---

<p><code>getfh</code>, <code>lgetfh</code>, <code>getfhat</code> – get file handle</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/mount.h&gt;
int
getfh(const char *path, fhandle_t *fhp);
int
lgetfh(const char *path, fhandle_t *fhp);
int
getfhat(int fd, const char *path, fhandle_t *fhp, int flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getfh</code>() system call returns a file handle for the specified file or directory in the file handle pointed to by <var>fhp</var>.</p>
<p>The <code>lgetfh</code>() system call is like <code>getfh</code>() except in the case where the named file is a symbolic link, in which case <code>lgetfh</code>() returns information about the link, while <code>getfh</code>() returns information about the file the link references.</p>
<p>The <code>getfhat</code>() system call is equivalent to <code>getfh</code>() and <code>lgetfh</code>() except when the <var>path</var> specifies a relative path, or the <code>AT_BENEATH</code> flag is provided. For <code>getfhat</code>() and relative <var>path</var>, the status is retrieved from a file relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. For <code>AT_BENEATH</code> and absolute <var>path</var>, the status is retrieved from a file specified by the <var>path</var>, but additional permission checks are performed, see below.</p>
<p>The values for the <var>flag</var> are constructed by a bitwise-inclusive OR of flags from this list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path</var> names a symbolic link, the status of the symbolic link is returned.</dd> 
<dt><code>AT_BENEATH</code></dt> 
<dd>Only stat files and directories below the topping directory. See the description of the <code>O_BENEATH</code> flag in the <a href="/docs/linux/man/2-open/">open</a>(2) manual page.</dd>
</dl>
<p>If <code>getfhat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used and the behavior is identical to a call to <code>getfth</code>() or <code>lgetfh</code>() respectively, depending on whether or not the <code>AT_SYMLINK_NOFOLLOW</code> bit is set in <var>flag</var>.</p>
<p>When <code>getfhat</code>() is called with an absolute <var>path</var> without the <code>AT_BENEATH</code> flag, it ignores the <var>fd</var> argument. When <code>AT_BENEATH</code> is specified with an absolute <var>path</var>, a directory passed by the <var>fd</var> argument is used as the topping point for the resolution. These system calls are restricted to the superuser.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getfh</code>() and <code>lgetfh</code>() system calls fail if one or more of the following are true:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix of <var>path</var> is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The length of a component of <var>path</var> exceeds 255 characters, or the length of <var>path</var> exceeds 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file referred to by <var>path</var> does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix of <var>path</var>.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating <var>path</var>.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>fhp</var> argument points to an invalid address.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points to an invalid address.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>ESTALE</code>]</dt> 
<dd>The file handle <var>fhp</var> is no longer valid.</dd>
</dl>
<p>In addition to the errors returned by <code>getfh</code>(), and <code>lgetfh</code>(), the <code>getfhat</code>() system call may fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument, is neither <code>AT_FDCWD</code> nor a valid file descriptor open for searching.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>flag</var> argument is not valid.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fhopen(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>getfh</code>() system call first appeared in 4.4BSD.</p>
