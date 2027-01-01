---
title: "fhlinkat(2)"
name: "fhlinkat"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fhlinkat/"
description: "fhlink, fhlinkat – make a hard file link"
---

<p><code>fhlink</code>, <code>fhlinkat</code> – make a hard file link</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
fhlink(fhandle_t *fhp, const char *to);
int
fhlinkat(fhandle_t *fhp, int tofd, const char *to);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fhlink</code>() system call atomically creates the specified directory entry (hard link) <var>to</var> with the attributes of the underlying object pointed at by <var>fhp</var>. If the link is successful: the link count of the underlying object is incremented; <var>fhp</var> and <var>to</var> share equal access and rights to the underlying object.</p>
<p>If <var>fhp</var> is removed, the file <var>to</var> is not deleted and the link count of the underlying object is decremented.</p>
<p>The object pointed at by the <var>fhp</var> argument must exist for the hard link to succeed and both <var>fhp</var> and <var>to</var> must be in the same file system. The <var>fhp</var> argument may not be a directory.</p>
<p>The <code>fhlinkat</code>() system call is equivalent to <var>fhlink</var> except in the case where <var>to</var> is a relative paths. In this case a relative path <var>to</var> is interpreted relative to the directory associated with the file descriptor <var>tofd</var> instead of the current working directory.</p>
<p>Values for <var>flag</var> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_SYMLINK_FOLLOW</code></dt> 
<dd>If <var>fhp</var> names a symbolic link, a new link for the target of the symbolic link is created.</dd> 
<dt><code>AT_BENEATH</code></dt> 
<dd>Only allow to link to a file which is beneath of the topping directory. See the description of the <code>O_BENEATH</code> flag in the <a href="/docs/linux/man/2-open/">open</a>(2) manual page.</dd>
</dl>
<p>If <code>fhlinkat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>tofd</var> parameter, the current working directory is used for the <var>to</var> argument. If <var>tofd</var> has value <code>AT_FDCWD</code>, the behavior is identical to a call to <code>link</code>(). Unless <var>flag</var> contains the <code>AT_SYMLINK_FOLLOW</code> flag, if <var>fhp</var> names a symbolic link, a new link is created for the symbolic link <var>fhp</var> and not its target.</p> <h2>RETURN VALUES</h2>
<p>The <code>link</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>fhlink</code>() system call will fail and no link will be created if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of <var>to</var> prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of <var>to</var> exceeded 255 characters, or entire length of <var>to</var> name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>A component of <var>to</var> prefix does not exist.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>The file system containing the file pointed at by <var>fhp</var> does not support links.</dd> 
<dt>[<code>EMLINK</code>]</dt> 
<dd>The link count of the file pointed at by <var>fhp</var> would exceed 32767.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>A component of <var>to</var> prefix denies search permission.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The requested link requires writing in a directory with a mode that denies write permission.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating one of the pathnames.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file pointed at by <var>fhp</var> does not exist.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The link named by <var>to</var> does exist.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The file pointed at by <var>fhp</var> is a directory.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The file pointed at by <var>fhp</var> has its immutable or append-only flag set, see the chflags(2) manual page for more information.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The parent directory of the file named by <var>to</var> has its immutable flag set.</dd> 
<dt>[<code>EXDEV</code>]</dt> 
<dd>The link named by <var>to</var> and the file pointed at by <var>fhp</var> are on different file systems.</dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>The directory in which the entry for the new link is being placed cannot be extended because there is no space left on the file system containing the directory.</dd> 
<dt>[<code>EDQUOT</code>]</dt> 
<dd>The directory in which the entry for the new link is being placed cannot be extended because the user's quota of disk blocks on the file system containing the directory has been exhausted.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system to make the directory entry.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The requested link requires writing in a directory on a read-only file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>One of the pathnames specified is outside the process's allocated address space.</dd> 
<dt>[<code>ESTALE</code>]</dt> 
<dd>The file handle <var>fhp</var> is no longer valid</dd>
</dl>
<p>In addition to the errors returned by the <code>fhlink</code>(), the <code>fhlinkat</code>() system call may fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fhp</var> or <var>to</var> argument does not specify an absolute path and the <var>tofd</var> argument, is not <code>AT_FDCWD</code> nor a valid file descriptor open for searching.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>flag</var> argument is not valid.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>fhp</var> or <var>to</var> argument is not an absolute path and <var>tofd</var> is not <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fhstat(2), fhreadlink(2), fhopen(2),</p>
