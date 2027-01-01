---
title: "lutimes(2)"
name: "lutimes"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lutimes/"
description: "utimes, lutimes, futimes, futimesat – set file access and modification times"
---

<p><code>utimes</code>, <code>lutimes</code>, <code>futimes</code>, <code>futimesat</code> – set file access and modification times</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int
utimes(const char *path, const struct timeval *times);
int
lutimes(const char *path, const struct timeval *times);
int
futimes(int fd, const struct timeval *times);
int
futimesat(int fd, const char *path, const struct timeval times[2]);</code></pre><h2>DESCRIPTION</h2>
<p>These interfaces are obsoleted by futimens(2) and <a href="/docs/linux/man/2-utimensat/">utimensat</a>(2) because they are not accurate to nanoseconds.</p>
<p>The access and modification times of the file named by <var>path</var> or referenced by <var>fd</var> are changed as specified by the argument <var>times</var>.</p>
<p>If <var>times</var> is <code>NULL</code>, the access and modification times are set to the current time. The caller must be the owner of the file, have permission to write the file, or be the super-user.</p>
<p>If <var>times</var> is non-<code>NULL</code>, it is assumed to point to an array of two timeval structures. The access time is set to the value of the first element, and the modification time is set to the value of the second element. For file systems that support file birth (creation) times (such as <code>UFS2</code>), the birth time will be set to the value of the second element if the second element is older than the currently set birth time. To set both a birth time and a modification time, two calls are required; the first to set the birth time and the second to set the (presumably newer) modification time. Ideally a new system call will be added that allows the setting of all three times at once. The caller must be the owner of the file or be the super-user.</p>
<p>In either case, the inode-change-time of the file is set to the current time.</p>
<p>The <code>lutimes</code>() system call is like <code>utimes</code>() except in the case where the named file is a symbolic link, in which case <code>lutimes</code>() changes the access and modification times of the link, while <code>utimes</code>() changes the times of the file the link references.</p>
<p>The <code>futimesat</code>() system call is equivalent to <code>utimes</code>() except in the case where <var>path</var> specifies a relative path. In this case the access and modification time is set to that of a file relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. If <code>futimesat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used and the behavior is identical to a call to <code>utimes</code>().</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>All of the system call will fail if:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The <var>times</var> argument is <code>NULL</code> and the effective user ID of the process does not match the owner of the file, and is not the super-user, and write access is denied.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> or <var>times</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>times</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>tv_usec</var> component of at least one of the values specified by the <var>times</var> argument has a value less than 0 or greater than 999999.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading or writing the affected inode.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded <code>NAME_MAX</code> characters, or an entire path name exceeded <code>PATH_MAX</code> characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The <var>times</var> argument is not <code>NULL</code> and the calling process's effective user ID does not match the owner of the file and is not the super-user.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The named file has its immutable or append-only flags set. See the chflags(2) manual page for more information.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The file system containing the file is mounted read-only.</dd>
</dl>
<p>The <code>futimes</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument does not refer to a valid descriptor.</dd>
</dl>
<p>In addition to the errors returned by the <code>utimes</code>(), the <code>futimesat</code>() may fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument is neither <code>AT_FDCWD</code> nor a valid file descriptor open for searching.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>chflags(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-utimensat/">utimensat</a>(2), <a href="/docs/linux/man/3-utime/">utime</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>utimes</code>() function is expected to conform to X/Open Portability Guide Issue 4, Version 2 (“XPG4.2”). The <code>futimesat</code>() system call follows The Open Group Extended API Set 2 specification but was replaced by <code>utimensat</code>() in IEEE Std 1003.1-2008 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>utimes</code>() system call appeared in 4.2BSD. The <code>futimes</code>() and <code>lutimes</code>() system calls first appeared in FreeBSD 3.0. The <code>futimesat</code>() system call appeared in FreeBSD 8.0.</p>
