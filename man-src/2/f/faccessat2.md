---

title: "faccessat2(2)"
name: "faccessat2"
section: "2"
letter: "f"
url: "/docs/linux/man/2-faccessat2/"
description: "access, faccessat, faccessat2 – check user's permissions for a file"
---

<p>access, faccessat, faccessat2 – check user's permissions for a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int access(const char *path, int mode);
#include &lt;fcntl.h&gt;            /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
int faccessat(int dirfd, const char *path, int mode, int flags);
                /* But see C library/kernel differences, below */
#include &lt;fcntl.h&gt;            /* Definition of AT_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_faccessat2,
            int dirfd, const char *path, int mode, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>faccessat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>access</b>() checks whether the calling process can access the file <i>path</i>. If <i>path</i> is a symbolic link, it is dereferenced.</p>
<p>The <i>mode</i> specifies the accessibility check(s) to be performed, and is either the value <b>F_OK</b>, or a mask consisting of the bitwise OR of one or more of <b>R_OK</b>, <b>W_OK</b>, and <b>X_OK</b>. <b>F_OK</b> tests for the existence of the file. <b>R_OK</b>, <b>W_OK</b>, and <b>X_OK</b> test whether the file exists and grants read, write, and execute permissions, respectively.</p>
<p>The check is done using the calling process's <i>real</i> UID and GID, rather than the effective IDs as is done when actually attempting an operation (e.g., <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) on the file. Similarly, for the root user, the check uses the set of permitted capabilities rather than the set of effective capabilities; and for non-root users, the check uses an empty set of capabilities.</p>
<p>This allows set-user-ID programs and capability-endowed programs to easily determine the invoking user's authority. In other words, <b>access</b>() does not answer the &quot;can I read/write/execute this file?&quot; question. It answers a slightly different question: &quot;(assuming I'm a setuid binary) can <i>the user who invoked me</i> read/write/execute this file?&quot;, which gives set-user-ID programs the possibility to prevent malicious users from causing them to read files which users shouldn't be able to read.</p>
<p>If the calling process is privileged (i.e., its real UID is zero), then an <b>X_OK</b> check is successful for a regular file if execute permission is enabled for any of the file owner, group, or other.</p> <h3>faccessat()</h3>
<p><b>faccessat</b>() operates in exactly the same way as <b>access</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>access</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>access</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p><i>flags</i> is constructed by ORing together zero or more of the following values:</p>
<dl> 
<dt><b>AT_EACCESS</b></dt> 
<dd>Perform access checks using the effective user and group IDs. By default, <b>faccessat</b>() uses the real IDs (like <b>access</b>()).</dd> 
<dt><b>AT_EMPTY_PATH</b> (since Linux 5.8)</dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, do not dereference it: instead return information about the link itself.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>faccessat</b>().</p> <h3>faccessat2()</h3>
<p>The description of <b>faccessat</b>() given above corresponds to POSIX.1 and to the implementation provided by glibc. However, the glibc implementation was an imperfect emulation (see BUGS) that papered over the fact that the raw Linux <b>faccessat</b>() system call does not have a <i>flags</i> argument. To allow for a proper implementation, Linux 5.8 added the <b>faccessat2</b>() system call, which supports the <i>flags</i> argument and allows a correct implementation of the <b>faccessat</b>() wrapper function.</p> <h2>RETURN VALUE</h2>
<p>On success (all requested permissions granted, or <i>mode</i> is <b>F_OK</b> and the file exists), zero is returned. On error (at least one bit in <i>mode</i> asked for a permission that is denied, or <i>mode</i> is <b>F_OK</b> and the file does not exist, or some other error occurred), -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The requested access would be denied to the file, or search permission is denied for one of the directories in the path prefix of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>faccessat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> (<b>faccessat</b>()) nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> was incorrectly specified.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>faccessat</b>()) Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not, in fact, a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>faccessat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Write permission was requested to a file that has the immutable flag set. See also <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const).</dd> 
<dt><b>EROFS</b></dt> 
<dd>Write permission was requested for a file on a read-only filesystem.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>Write access was requested to an executable which is being executed.</dd>
</dl> <h2>VERSIONS</h2>
<p>If the calling process has appropriate privileges (i.e., is superuser), POSIX.1-2001 permits an implementation to indicate success for an <b>X_OK</b> check even if none of the execute file permission bits are set. Linux does not do this.</p> <h3>C library/kernel differences</h3>
<p>The raw <b>faccessat</b>() system call takes only the first three arguments. The <b>AT_EACCESS</b> and <b>AT_SYMLINK_NOFOLLOW</b> flags are actually implemented within the glibc wrapper function for <b>faccessat</b>(). If either of these flags is specified, then the wrapper function employs <b><a href="/docs/linux/man/2-fstatat/">fstatat</a></b>(2) to determine access permissions, but see BUGS.</p> <h3>glibc notes</h3>
<p>On older kernels where <b>faccessat</b>() is unavailable (and when the <b>AT_EACCESS</b> and <b>AT_SYMLINK_NOFOLLOW</b> flags are not specified), the glibc wrapper function falls back to the use of <b>access</b>(). When <i>path</i> is relative, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>access</b>()</dt> 
 
<dt><b>faccessat</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>faccessat2</b>()</dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>access</b>()</dt> 
<dd>4.3BSD, SVr4, POSIX.1-1988.</dd> 
<dt><b>faccessat</b>()</dt> 
<dd>Linux 2.6.16, glibc 2.4, POSIX.1-2008.</dd> 
<dt><b>faccessat2</b>()</dt> 
<dd>Linux 5.8.</dd>
</dl> <h2>NOTES</h2>
<p><b>Warning</b>: Using these calls to check if a user is authorized to, for example, open a file before actually doing so using <b><a href="/docs/linux/man/2-open/">open</a></b>(2) creates a security hole, because the user might exploit the short time interval between checking and opening the file to manipulate it. <b>For this reason, the use of this system call should be avoided</b>. (In the example just described, a safer alternative would be to temporarily switch the process's effective user ID to the real ID and then call <b><a href="/docs/linux/man/2-open/">open</a></b>(2).)</p>
<p><b>access</b>() always dereferences symbolic links. If you need to check the permissions on a symbolic link, use <b>faccessat</b>() with the flag <b>AT_SYMLINK_NOFOLLOW</b>.</p>
<p>These calls return an error if any of the access types in <i>mode</i> is denied, even if some of the other access types in <i>mode</i> are permitted.</p>
<p>A file is accessible only if the permissions on each of the directories in the path prefix of <i>path</i> grant search (i.e., execute) access. If any directory is inaccessible, then the <b>access</b>() call fails, regardless of the permissions on the file itself.</p>
<p>Only access bits are checked, not the file type or contents. Therefore, if a directory is found to be writable, it probably means that files can be created in the directory, and not that the directory can be written as a file. Similarly, a DOS file may be reported as executable, but the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call will still fail.</p>
<p>These calls may not work correctly on NFSv2 filesystems with UID mapping enabled, because UID mapping is done on the server and hidden from the client, which checks permissions. (NFS versions 3 and higher perform the check on the server.) Similar problems can occur to FUSE mounts.</p> <h2>BUGS</h2>
<p>Because the Linux kernel's <b>faccessat</b>() system call does not support a <i>flags</i> argument, the glibc <b>faccessat</b>() wrapper function provided in glibc 2.32 and earlier emulates the required functionality using a combination of the <b>faccessat</b>() system call and <b><a href="/docs/linux/man/2-fstatat/">fstatat</a></b>(2). However, this emulation does not take ACLs into account. Starting with glibc 2.33, the wrapper function avoids this bug by making use of the <b>faccessat2</b>() system call where it is provided by the underlying kernel.</p>
<p>In Linux 2.4 (and earlier) there is some strangeness in the handling of <b>X_OK</b> tests for superuser. If all categories of execute permission are disabled for a nondirectory file, then the only <b>access</b>() test that returns -1 is when <i>mode</i> is specified as just <b>X_OK</b>; if <b>R_OK</b> or <b>W_OK</b> is also specified in <i>mode</i>, then <b>access</b>() returns 0 for such files. Early Linux 2.6 (up to and including Linux 2.6.3) also behaved in the same way as Linux 2.4.</p>
<p>Before Linux 2.6.20, these calls ignored the effect of the <b>MS_NOEXEC</b> flag if it was used to <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) the underlying filesystem. Since Linux 2.6.20, the <b>MS_NOEXEC</b> flag is honored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/3-euidaccess/">euidaccess</a></b>(3), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
