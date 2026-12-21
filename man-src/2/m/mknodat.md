---

title: "mknodat(2)"
name: "mknodat"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mknodat/"
description: "mknod, mknodat – create a special or ordinary file"
---

<p>mknod, mknodat – create a special or ordinary file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int mknod(const char *path, mode_t mode, dev_t dev);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int mknodat(int dirfd, const char *path, mode_t mode, dev_t dev);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mknod():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The system call <b>mknod</b>() creates a filesystem node (file, device special file, or named pipe) named <i>path</i>, with attributes specified by <i>mode</i> and <i>dev</i>.</p>
<p>The <i>mode</i> argument specifies both the file mode to use and the type of node to be created. It should be a combination (using bitwise OR) of one of the file types listed below and zero or more of the file mode bits listed in <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7).</p>
<p>The file mode is modified by the process's <i>umask</i> in the usual way: in the absence of a default ACL, the permissions of the created node are (<i>mode</i> &amp; ~<i>umask</i>).</p>
<p>The file type must be one of <b>S_IFREG</b>, <b>S_IFCHR</b>, <b>S_IFBLK</b>, <b>S_IFIFO</b>, or <b>S_IFSOCK</b> to specify a regular file (which will be created empty), character special file, block special file, FIFO (named pipe), or UNIX domain socket, respectively. (Zero file type is equivalent to type <b>S_IFREG</b>.)</p>
<p>If the file type is <b>S_IFCHR</b> or <b>S_IFBLK</b>, then <i>dev</i> specifies the major and minor numbers of the newly created device special file (<b><a href="/docs/linux/man/3-makedev/">makedev</a></b>(3) may be useful to build the value for <i>dev</i>); otherwise it is ignored.</p>
<p>If <i>path</i> already exists, or is a symbolic link, this call fails with an <b>EEXIST</b> error.</p>
<p>The newly created node will be owned by the effective user ID of the process. If the directory containing the node has the set-group-ID bit set, or if the filesystem is mounted with BSD group semantics, the new node will inherit the group ownership from its parent directory; otherwise it will be owned by the effective group ID of the process.</p> <h3>mknodat()</h3>
<p>The <b>mknodat</b>() system call operates in exactly the same way as <b>mknod</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>mknod</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>mknod</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>mknodat</b>().</p> <h2>RETURN VALUE</h2>
<p><b>mknod</b>() and <b>mknodat</b>() return zero on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The parent directory does not allow write permission to the process, or one of the directories in the path prefix of <i>path</i> did not allow search permission. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>mknodat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of disk blocks or inodes on the filesystem has been exhausted.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>path</i> already exists. This includes the case where <i>path</i> is a symbolic link, dangling or not.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> requested creation of something other than a regular file, device special file, FIFO or socket.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing <i>path</i> has no room for the new node.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not, in fact, a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>mknodat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>mode</i> requested creation of something other than a regular file, FIFO (named pipe), or UNIX domain socket, and the caller is not privileged (Linux: does not have the <b>CAP_MKNOD</b> capability); also returned if the filesystem containing <i>path</i> does not support the type of node requested.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a file on a read-only filesystem.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1-2001 says: &quot;The only portable use of <b>mknod</b>() is to create a FIFO-special file. If <i>mode</i> is not <b>S_IFIFO</b> or <i>dev</i> is not 0, the behavior of <b>mknod</b>() is unspecified.&quot; However, nowadays one should never use <b>mknod</b>() for this purpose; one should use <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), a function especially defined for this purpose.</p>
<p>Under Linux, <b>mknod</b>() cannot be used to create directories. One should make directories with <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024 XSI.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mknod</b>()</dt> 
<dd>SVr4, 4.4BSD, SUSv1, POSIX.1-2001 XSI (but see VERSIONS).</dd> 
<dt><b>mknodat</b>()</dt> 
<dd>glibc 2.4, Linux 2.6.16, POSIX.1-2008 XSI.</dd>
</dl> <h2>NOTES</h2>
<p>There are many infelicities in the protocol underlying NFS. Some of these affect <b>mknod</b>() and <b>mknodat</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/3-makedev/">makedev</a></b>(3), <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
