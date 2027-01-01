---
title: "mkfifoat(2)"
name: "mkfifoat"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mkfifoat/"
description: "mkfifo, mkfifoat – make a fifo file"
---

<p><code>mkfifo</code>, <code>mkfifoat</code> – make a fifo file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
int
mkfifo(const char *path, mode_t mode);
int
mkfifoat(int fd, const char *path, mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mkfifo</code>() system call creates a new fifo file with name <var>path</var>. The access permissions are specified by <var>mode</var> and restricted by the <a href="/docs/linux/man/2-umask/">umask</a>(2) of the calling process.</p>
<p>The fifo's owner ID is set to the process's effective user ID. The fifo's group ID is set to that of the parent directory in which it is created.</p>
<p>The <code>mkfifoat</code>() system call is equivalent to <code>mkfifo</code>() except in the case where <var>path</var> specifies a relative path. In this case the newly created FIFO is created relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. If <code>mkfifoat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used and the behavior is identical to a call to <code>mkfifo</code>().</p> <h2>RETURN VALUES</h2>
<p>The <code>mkfifo</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mkfifo</code>() system call will fail and no fifo will be created if:</p>
<dl> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The kernel has not been configured to support fifo's.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>A component of the path prefix does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>A component of the path prefix denies search permission, or write permission is denied on the parent directory of the fifo to be created.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The named file would reside on a read-only file system.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The named file exists.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The parent directory of the named file has its immutable flag set, see the chflags(2) manual page for more information.</dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>The directory in which the entry for the new fifo is being placed cannot be extended because there is no space left on the file system containing the directory.</dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>There are no free inodes on the file system on which the fifo is being created.</dd> 
<dt>[<code>EDQUOT</code>]</dt> 
<dd>The directory in which the entry for the new fifo is being placed cannot be extended because the user's quota of disk blocks on the file system containing the directory has been exhausted.</dd> 
<dt>[<code>EDQUOT</code>]</dt> 
<dd>The user's quota of inodes on the file system on which the fifo is being created has been exhausted.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while making the directory entry or allocating the inode.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd>
</dl>
<p>In addition to the errors returned by the <code>mkfifo</code>(), the <code>mkfifoat</code>() may fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument is neither <code>AT_FDCWD</code> nor a valid file descriptor open for searching.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>chflags(2), <a href="/docs/linux/man/2-chmod/">chmod</a>(2), <a href="/docs/linux/man/2-mknod/">mknod</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-umask/">umask</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>mkfifo</code>() system call is expected to conform to IEEE Std 1003.1-1990 (“POSIX.1”). The <code>mkfifoat</code>() system call follows The Open Group Extended API Set 2 specification.</p> <h2>HISTORY</h2>
<p>The <code>mkfifoat</code>() system call appeared in FreeBSD 8.0.</p>
