---

title: "unlinkat(2)"
name: "unlinkat"
section: "2"
letter: "u"
url: "/docs/linux/man/2-unlinkat/"
description: "unlink, unlinkat – delete a name and possibly the file it refers to"
---

<p>unlink, unlinkat – delete a name and possibly the file it refers to</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int unlink(const char *path);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
int unlinkat(int dirfd, const char *path, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>unlinkat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>unlink</b>() deletes a name from the filesystem. If that name was the last link to a file and no processes have the file open, the file is deleted and the space it was using is made available for reuse.</p>
<p>If the name was the last link to a file but any processes still have the file open, the file will remain in existence until the last file descriptor referring to it is closed.</p>
<p>If the name referred to a symbolic link, the link is removed.</p>
<p>If the name referred to a socket, FIFO, or device, the name for it is removed but processes which have the object open may continue to use it.</p> <h3>unlinkat()</h3>
<p>The <b>unlinkat</b>() system call operates in exactly the same way as either <b>unlink</b>() or <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2) (depending on whether or not <i>flags</i> includes the <b>AT_REMOVEDIR</b> flag) except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>unlink</b>() and <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2) for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>unlink</b>() and <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2)).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p><i>flags</i> is a bit mask that can either be specified as 0, or by ORing together flag values that control the operation of <b>unlinkat</b>(). Currently, only one such flag is defined:</p>
<dl> 
<dt><b>AT_REMOVEDIR</b></dt> 
<dd>By default, <b>unlinkat</b>() performs the equivalent of <b>unlink</b>() on <i>path</i>. If the <b>AT_REMOVEDIR</b> flag is specified, it performs the equivalent of <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2) on <i>path</i>.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>unlinkat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write access to the directory containing <i>path</i> is not allowed for the process's effective UID, or one of the directories in <i>path</i> did not allow search permission. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBUSY</b></dt> 
<dd><i>path</i> cannot be unlinked because it is being used by the system or another process; for example, it is a mount point or the NFS client software created it to represent an active but otherwise nameless inode (&quot;NFS silly renamed&quot;).</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>EISDIR</b></dt> 
<dd><i>path</i> refers to a directory. (This is the non-POSIX value returned since Linux 2.1.132.)</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in translating <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component in <i>path</i> does not exist or is a dangling symbolic link, or <i>path</i> is empty.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not, in fact, a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The system does not allow unlinking of directories, or unlinking of directories requires privileges that the calling process doesn't have. (This is the POSIX prescribed error return; as noted above, Linux returns <b>EISDIR</b> for this case.)</dd> 
<dt><b>EPERM</b> (Linux only)</dt> 
<dd>The filesystem does not allow unlinking of files.</dd> 
<dt><b>EPERM</b> or <b>EACCES</b></dt> 
<dd>The directory containing <i>path</i> has the sticky bit (<b>S_ISVTX</b>) set and the process's effective UID is neither the UID of the file to be deleted nor that of the directory containing it, and the process is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file to be unlinked is marked immutable or append-only. (See <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const).)</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a file on a read-only filesystem.</dd>
</dl>
<p>The same errors that occur for <b>unlink</b>() and <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2) can also occur for <b>unlinkat</b>(). The following additional errors can occur for <b>unlinkat</b>():</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid flag value was specified in <i>flags</i>.</dd> 
<dt><b>EISDIR</b></dt> 
<dd><i>path</i> refers to a directory, and <b>AT_REMOVEDIR</b> was not specified in <i>flags</i>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>unlink</b>()</dt> 
<dd>SVr4, 4.3BSD, POSIX.1-2001.</dd> 
<dt><b>unlinkat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd>
</dl> <h3>glibc</h3>
<p>On older kernels where <b>unlinkat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>unlink</b>() or <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2). When <i>path</i> is relative, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h2>BUGS</h2>
<p>Infelicities in the protocol underlying NFS can cause the unexpected disappearance of files which are still being used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rm/">rm</a></b>(1), <b><a href="/docs/linux/man/1-unlink/">unlink</a></b>(1), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2), <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2), <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), <b><a href="/docs/linux/man/3-remove/">remove</a></b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
