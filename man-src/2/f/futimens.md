---
title: "futimens(2)"
name: "futimens"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futimens/"
description: "futimens, utimensat – set file access and modification times"
---

<p><code>futimens</code>, <code>utimensat</code> – set file access and modification times</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int
futimens(int fd, const struct timespec times[2]);
int
utimensat(int fd, const char *path, const struct timespec times[2], int flag);</code></pre><h2>DESCRIPTION</h2>
<p>The access and modification times of the file named by <var>path</var> or referenced by <var>fd</var> are changed as specified by the argument <var>times</var>. The inode-change-time of the file is set to the current time.</p>
<p>If <var>path</var> specifies a relative path, it is relative to the current working directory if <var>fd</var> is <code>AT_FDCWD</code> and otherwise relative to the directory associated with the file descriptor <var>fd</var>.</p>
<p>The <var>tv_nsec</var> field of a <var>timespec</var> structure can be set to the special value <code>UTIME_NOW</code> to set the current time, or to <code>UTIME_OMIT</code> to leave the time unchanged. In either case, the <var>tv_sec</var> field is ignored.</p>
<p>If <var>times</var> is non-<code>NULL</code>, it is assumed to point to an array of two timespec structures. The access time is set to the value of the first element, and the modification time is set to the value of the second element. For file systems that support file birth (creation) times (such as <code>UFS2</code>), the birth time will be set to the value of the second element if the second element is older than the currently set birth time. To set both a birth time and a modification time, two calls are required; the first to set the birth time and the second to set the (presumably newer) modification time. Ideally a new system call will be added that allows the setting of all three times at once. If <var>times</var> is <code>NULL</code>, this is equivalent to passing a pointer to an array of two timespec structures with both <var>tv_nsec</var> fields set to <code>UTIME_NOW</code>.</p>
<p>If both <var>tv_nsec</var> fields are <code>UTIME_OMIT</code>, the timestamps remain unchanged and no permissions are needed for the file itself, although search permissions may be required for the path prefix. The call may or may not succeed if the named file does not exist.</p>
<p>If both <var>tv_nsec</var> fields are <code>UTIME_NOW</code>, the caller must be the owner of the file, have permission to write the file, or be the super-user.</p>
<p>For all other values of the timestamps, the caller must be the owner of the file or be the super-user.</p>
<p>The values for the <var>flag</var> argument of the <code>utimensat</code>() system call are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path</var> names a symbolic link, the symbolic link's times are changed. By default, <code>utimensat</code>() changes the times of the file referenced by the symbolic link.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>COMPATIBILITY</h2>
<p>If the running kernel does not support this system call, a wrapper emulates it using <a href="/docs/linux/man/2-fstatat/">fstatat</a>(2), <a href="/docs/linux/man/2-futimesat/">futimesat</a>(2) and lutimes(2). As a result, timestamps will be rounded down to the nearest microsecond, <code>UTIME_OMIT</code> is not atomic and <code>AT_SYMLINK_NOFOLLOW</code> is not available with a path relative to a file descriptor.</p> <h2>ERRORS</h2>
<p>These system calls will fail if:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The <var>times</var> argument is <code>NULL</code>, or both <var>tv_nsec</var> values are <code>UTIME_NOW</code>, and the effective user ID of the process does not match the owner of the file, and is not the super-user, and write access is denied.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>times</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>tv_nsec</var> component of at least one of the values specified by the <var>times</var> argument has a value less than 0 or greater than 999999999 and is not equal to <code>UTIME_NOW</code> or <code>UTIME_OMIT</code>.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading or writing the affected inode.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The <var>times</var> argument is not <code>NULL</code> nor are both <var>tv_nsec</var> values <code>UTIME_NOW</code>, nor are both <var>tv_nsec</var> values <code>UTIME_OMIT</code> and the calling process's effective user ID does not match the owner of the file and is not the super-user.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The named file has its immutable or append-only flag set, see the chflags(2) manual page for more information.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The file system containing the file is mounted read-only.</dd>
</dl>
<p>The <code>futimens</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument does not refer to a valid descriptor.</dd>
</dl>
<p>The <code>utimensat</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded <code>NAME_MAX</code> characters, or an entire path name exceeded <code>PATH_MAX</code> characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>chflags(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-symlink/">symlink</a>(2), <a href="/docs/linux/man/2-utimes/">utimes</a>(2), <a href="/docs/linux/man/3-utime/">utime</a>(3), <a href="/docs/linux/man/7-symlink/">symlink</a>(7)</p> <h2>STANDARDS</h2>
<p>The <code>futimens</code>() and <code>utimensat</code>() system calls are expected to conform to IEEE Std 1003.1-2008 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>futimens</code>() and <code>utimensat</code>() system calls appeared in FreeBSD 10.3.</p>
