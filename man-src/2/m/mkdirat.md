---

title: "mkdirat(2)"
name: "mkdirat"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mkdirat/"
description: "mkdir, mkdirat – create a directory"
---

<p>mkdir, mkdirat – create a directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int mkdir(const char *path, mode_t mode);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int mkdirat(int dirfd, const char *path, mode_t mode);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mkdirat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>mkdir</b>() attempts to create a directory named <i>path</i>.</p>
<p>The argument <i>mode</i> specifies the mode for the new directory (see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)). It is modified by the process's <i>umask</i> in the usual way: in the absence of a default ACL, the mode of the created directory is (<i>mode</i> &amp; ~<i>umask</i> &amp; 0777). Whether other <i>mode</i> bits are honored for the created directory depends on the operating system. For Linux, see VERSIONS below.</p>
<p>The newly created directory will be owned by the effective user ID of the process. If the directory containing the file has the set-group-ID bit set, or if the filesystem is mounted with BSD group semantics (<i>mount -o bsdgroups</i> or, synonymously <i>mount -o grpid</i>), the new directory will inherit the group ownership from its parent; otherwise it will be owned by the effective group ID of the process.</p>
<p>If the parent directory has the set-group-ID bit set, then so will the newly created directory.</p> <h3>mkdirat()</h3>
<p>The <b>mkdirat</b>() system call operates in exactly the same way as <b>mkdir</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>mkdir</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>mkdir</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>mkdirat</b>().</p> <h2>RETURN VALUE</h2>
<p><b>mkdir</b>() and <b>mkdirat</b>() return zero on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The parent directory does not allow write permission to the process, or one of the directories in <i>path</i> did not allow search permission. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>mkdirat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of disk blocks or inodes on the filesystem has been exhausted.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>path</i> already exists (not necessarily as a directory). This includes the case where <i>path</i> is a symbolic link, dangling or not.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The final component (&quot;basename&quot;) of the new directory's <i>path</i> is invalid (e.g., it contains characters not permitted by the underlying filesystem).</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>EMLINK</b></dt> 
<dd>The number of links to the parent directory would exceed <b>LINK_MAX</b>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing <i>path</i> has no room for the new directory.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The new directory cannot be created because the user's disk quota is exhausted.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not, in fact, a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>mkdirat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The filesystem containing <i>path</i> does not support the creation of directories.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a file on a read-only filesystem.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>UID or GID mappings (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)) have not been configured.</dd>
</dl> <h2>VERSIONS</h2>
<p>Under Linux, apart from the permission bits, the <b>S_ISVTX</b> <i>mode</i> bit is also honored.</p> <h3>glibc notes</h3>
<p>On older kernels where <b>mkdirat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>mkdir</b>(). When <i>path</i> is relative, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mkdir</b>()</dt> 
<dd>4.2BSD, SVr4, POSIX.1-1988.</dd> 
<dt><b>mkdirat</b>()</dt> 
<dd>glibc 2.4, Linux 2.6.16, POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p>There are many infelicities in the protocol underlying NFS. Some of these affect <b>mkdir</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkdir/">mkdir</a></b>(1), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
