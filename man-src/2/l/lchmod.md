---
title: "lchmod(2)"
name: "lchmod"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lchmod/"
description: "chmod, fchmod, lchmod, fchmodat – change mode of file"
---

<p><code>chmod</code>, <code>fchmod</code>, <code>lchmod</code>, <code>fchmodat</code> – change mode of file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int
chmod(const char *path, mode_t mode);
int
fchmod(int fd, mode_t mode);
int
lchmod(const char *path, mode_t mode);
int
fchmodat(int fd, const char *path, mode_t mode, int flag);</code></pre><h2>DESCRIPTION</h2>
<p>The file permission bits of the file named specified by <var>path</var> or referenced by the file descriptor <var>fd</var> are changed to <var>mode</var>. The <code>chmod</code>() system call verifies that the process owner (user) either owns the file specified by <var>path</var> (or <var>fd</var>), or is the super-user. The <code>chmod</code>() system call follows symbolic links to operate on the target of the link rather than the link itself.</p>
<p>The <code>lchmod</code>() system call is similar to <code>chmod</code>() but does not follow symbolic links.</p>
<p>The <code>fchmodat</code>() is equivalent to either <code>chmod</code>() or <code>lchmod</code>() depending on the <var>flag</var> except in the case where <var>path</var> specifies a relative path. In this case the file to be changed is determined relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. The values for the <var>flag</var> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path</var> names a symbolic link, then the mode of the symbolic link is changed.</dd>
</dl>
<p>If <code>fchmodat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used. If also <var>flag</var> is zero, the behavior is identical to a call to <code>chmod</code>().</p>
<p>A mode is created from <i>or'd</i> permission bit masks defined in <code>&lt;sys/stat.h&gt;</code>:</p>
 <pre>#define S_IRWXU 0000700    /* RWX mask for owner */
#define S_IRUSR 0000400    /* R for owner */
#define S_IWUSR 0000200    /* W for owner */
#define S_IXUSR 0000100    /* X for owner */

#define S_IRWXG 0000070    /* RWX mask for group */
#define S_IRGRP 0000040    /* R for group */
#define S_IWGRP 0000020    /* W for group */
#define S_IXGRP 0000010    /* X for group */

#define S_IRWXO 0000007    /* RWX mask for other */
#define S_IROTH 0000004    /* R for other */
#define S_IWOTH 0000002    /* W for other */
#define S_IXOTH 0000001    /* X for other */

#define S_ISUID 0004000    /* set user id on execution */
#define S_ISGID 0002000    /* set group id on execution */
#define S_ISVTX 0001000    /* sticky bit */</pre> <p>The non-standard <code>S_ISTXT</code> is a synonym for <code>S_ISVTX</code>.</p>
<p>The FreeBSD VM system totally ignores the sticky bit (<code>S_ISVTX</code>) for executables. On UFS-based file systems (FFS, LFS) the sticky bit may only be set upon directories.</p>
<p>If mode <code>S_ISVTX</code> (the `sticky bit') is set on a directory, an unprivileged user may not delete or rename files of other users in that directory. The sticky bit may be set by any user on a directory which the user owns or has appropriate permissions. For more details of the properties of the sticky bit, see sticky(7).</p>
<p>If mode ISUID (set UID) is set on a directory, and the MNT_SUIDDIR option was used in the mount of the file system, then the owner of any new files and sub-directories created within this directory are set to be the same as the owner of that directory. If this function is enabled, new directories will inherit the bit from their parents. Execute bits are removed from the file, and it will not be given to root. This behavior does not change the requirements for the user to be allowed to write the file, but only the eventual owner after it has been created. Group inheritance is not affected.</p>
<p>This feature is designed for use on fileservers serving PC users via ftp, SAMBA, or netatalk. It provides security holes for shell users and as such should not be used on shell machines, especially on home directories. This option requires the SUIDDIR option in the kernel to work. Only UFS file systems support this option. For more details of the suiddir mount option, see <a href="/docs/linux/man/8-mount/">mount</a>(8).</p>
<p>Writing or changing the owner of a file turns off the set-user-id and set-group-id bits unless the user is the super-user. This makes the system somewhat more secure by protecting set-user-id (set-group-id) files from remaining set-user-id (set-group-id) if they are modified, at the expense of a degree of compatibility.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>chmod</code>() system call will fail and the file mode will be unchanged if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The effective user ID does not match the owner of the file and the effective user ID is not the super-user.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The effective user ID is not the super-user, the effective user ID do match the owner of the file, but the group ID of the file does not match the effective group ID nor one of the supplementary group IDs.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The named file has its immutable or append-only flag set, see the chflags(2) manual page for more information.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The named file resides on a read-only file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EFTYPE</code>]</dt> 
<dd>The effective user ID is not the super-user, the mode includes the sticky bit (<code>S_ISVTX</code>), and path does not refer to a directory.</dd>
</dl>
<p>The <code>fchmod</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The descriptor is not valid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>fd</var> argument refers to a socket, not to a file.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The file resides on a read-only file system.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl>
<p>In addition to the <code>chmod</code>() errors, <code>fchmodat</code>() fails if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument is neither <var>AT_FDCWD</var> nor a valid file descriptor open for searching.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>flag</var> argument is not valid.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chmod/">chmod</a>(1), chflags(2), <a href="/docs/linux/man/2-chown/">chown</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), sticky(7)</p> <h2>STANDARDS</h2>
<p>The <code>chmod</code>() system call is expected to conform to IEEE Std 1003.1-1990 (“POSIX.1”), except for the return of <code>EFTYPE</code>. The <code>S_ISVTX</code> bit on directories is expected to conform to Version 3 of the Single UNIX Specification (“SUSv3”). The <code>fchmodat</code>() system call is expected to conform to IEEE Std 1003.1-2008 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>chmod</code>() function appeared in Version 1 AT&amp;T UNIX. The <code>fchmod</code>() system call appeared in 4.2BSD. The <code>lchmod</code>() system call appeared in FreeBSD 3.0. The <code>fchmodat</code>() system call appeared in FreeBSD 8.0.</p>
