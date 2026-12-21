---

title: "fchmodat(2)"
name: "fchmodat"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fchmodat/"
description: "chmod, fchmod, fchmodat – change permissions of a file"
---

<p>chmod, fchmod, fchmodat – change permissions of a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int chmod(const char *path, mode_t mode);
int fchmod(int fd, mode_t mode);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int fchmodat(int dirfd, const char *path, mode_t mode, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>fchmod():
    Since glibc 2.24:
        _POSIX_C_SOURCE &gt;= 199309L
    glibc 2.19 to glibc 2.23
        _POSIX_C_SOURCE
    glibc 2.16 to glibc 2.19:
        _BSD_SOURCE || _POSIX_C_SOURCE
    glibc 2.12 to glibc 2.16:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500
            || _POSIX_C_SOURCE &gt;= 200809L
    glibc 2.11 and earlier:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><p>fchmodat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chmod</b>() and <b>fchmod</b>() system calls change a file's mode bits. (The file mode consists of the file permission bits plus the set-user-ID, set-group-ID, and sticky bits.) These system calls differ only in how the file is specified:</p>
<dl> 
<dt>•</dt> 
<dd><b>chmod</b>() changes the mode of the file specified whose pathname is given in <i>path</i>, which is dereferenced if it is a symbolic link.</dd> 
<dt>•</dt> 
<dd><b>fchmod</b>() changes the mode of the file referred to by the open file descriptor <i>fd</i>.</dd>
</dl>
<p>The new file mode is specified in <i>mode</i>, which is a bit mask created by ORing together zero or more of the following:</p>
<dl> 
<dt><b>S_ISUID</b> (04000)</dt> 
<dd>set-user-ID (set process effective user ID on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2))</dd> 
<dt><b>S_ISGID</b> (02000)</dt> 
<dd>set-group-ID (set process effective group ID on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2); mandatory locking, as described in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2); take a new file's group from parent directory, as described in <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) and <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2))</dd> 
<dt><b>S_ISVTX</b> (01000)</dt> 
<dd>sticky bit (restricted deletion flag, as described in <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2))</dd> 
<dt><b>S_IRUSR</b> (00400)</dt> 
<dd>read by owner</dd> 
<dt><b>S_IWUSR</b> (00200)</dt> 
<dd>write by owner</dd> 
<dt><b>S_IXUSR</b> (00100)</dt> 
<dd>execute/search by owner (&quot;search&quot; applies for directories, and means that entries within the directory can be accessed)</dd> 
<dt><b>S_IRGRP</b> (00040)</dt> 
<dd>read by group</dd> 
<dt><b>S_IWGRP</b> (00020)</dt> 
<dd>write by group</dd> 
<dt><b>S_IXGRP</b> (00010)</dt> 
<dd>execute/search by group</dd> 
<dt><b>S_IROTH</b> (00004)</dt> 
<dd>read by others</dd> 
<dt><b>S_IWOTH</b> (00002)</dt> 
<dd>write by others</dd> 
<dt><b>S_IXOTH</b> (00001)</dt> 
<dd>execute/search by others</dd>
</dl>
<p>The effective UID of the calling process must match the owner of the file, or the process must be privileged (Linux: it must have the <b>CAP_FOWNER</b> capability).</p>
<p>If the calling process is not privileged (Linux: does not have the <b>CAP_FSETID</b> capability), and the group of the file does not match the effective group ID of the process or one of its supplementary group IDs, the <b>S_ISGID</b> bit will be turned off, but this will not cause an error to be returned.</p>
<p>As a security measure, depending on the filesystem, the set-user-ID and set-group-ID execution bits may be turned off if a file is written. (On Linux, this occurs if the writing process does not have the <b>CAP_FSETID</b> capability.) On some filesystems, only the superuser can set the sticky bit, which may have a special meaning. For the sticky bit, and for set-user-ID and set-group-ID bits on directories, see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7).</p>
<p>On NFS filesystems, restricting the permissions will immediately influence already open files, because the access control is done on the server, but open files are maintained by the client. Widening the permissions may be delayed for other clients if attribute caching is enabled on them.</p> <h3>fchmodat()</h3>
<p>The <b>fchmodat</b>() system call operates in exactly the same way as <b>chmod</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>chmod</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>chmod</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p><i>flags</i> can either be 0, or include the following flags:</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b> (since Linux 6.6)</dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, do not dereference it: instead operate on the link itself.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>fchmodat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Depending on the filesystem, errors other than those listed below can be returned.</p>
<p>The more general errors for <b>chmod</b>() are listed below:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fchmod</b>()) The file descriptor <i>fd</i> is not valid.</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fchmodat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>fchmodat</b>()) Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The file does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>fchmodat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>(<b>fchmodat</b>()) <i>flags</i> specified <b>AT_SYMLINK_NOFOLLOW</b>, which is not supported.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The effective UID does not match the owner of the file, and the process is not privileged (Linux: it does not have the <b>CAP_FOWNER</b> capability).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file is marked immutable or append-only. (See <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const).)</dd> 
<dt><b>EROFS</b></dt> 
<dd>The named file resides on a read-only filesystem.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The GNU C library <b>fchmodat</b>() wrapper function implements the POSIX-specified interface described in this page. This interface differs from the underlying Linux system call, which does <i>not</i> have a <i>flags</i> argument.</p> <h3>glibc notes</h3>
<p>On older kernels where <b>fchmodat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>chmod</b>(). When <i>path</i> is a relative pathname, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>chmod</b>()</dt> 
<dd>SVr4, POSIX.1-1988, 4.4BSD.</dd> 
<dt><b>fchmod</b>()</dt> 
<dd>SVr4, 4.4BSD, SUSv1, POSIX.1-1996.</dd> 
<dt><b>fchmodat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>POSIX.1-2008, glibc 2.32, Linux 6.5.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
