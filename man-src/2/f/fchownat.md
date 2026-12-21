---

title: "fchownat(2)"
name: "fchownat"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fchownat/"
description: "chown, fchown, lchown, fchownat – change ownership of a file"
---

<p>chown, fchown, lchown, fchownat – change ownership of a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int chown(const char *path, uid_t owner, gid_t group);
int fchown(int fd, uid_t owner, gid_t group);
int lchown(const char *path, uid_t owner, gid_t group);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
int fchownat(int dirfd, const char *path,
             uid_t owner, gid_t group, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fchown(), lchown():</p><pre><code>    /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || _XOPEN_SOURCE &gt;= 500
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><p>fchownat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These system calls change the owner and group of a file. The <b>chown</b>(), <b>fchown</b>(), and <b>lchown</b>() system calls differ only in how the file is specified:</p>
<dl> 
<dt>•</dt> 
<dd><b>chown</b>() changes the ownership of the file specified by <i>path</i>, which is dereferenced if it is a symbolic link.</dd> 
<dt>•</dt> 
<dd><b>fchown</b>() changes the ownership of the file referred to by the open file descriptor <i>fd</i>.</dd> 
<dt>•</dt> 
<dd><b>lchown</b>() is like <b>chown</b>(), but does not dereference symbolic links.</dd>
</dl>
<p>Only a privileged process (Linux: one with the <b>CAP_CHOWN</b> capability) may change the owner of a file. The owner of a file may change the group of the file to any group of which that owner is a member. A privileged process (Linux: with <b>CAP_CHOWN</b>) may change the group arbitrarily.</p>
<p>If the <i>owner</i> or <i>group</i> is specified as -1, then that ID is not changed.</p>
<p>When the owner or group of an executable file is changed by an unprivileged user, the <b>S_ISUID</b> and <b>S_ISGID</b> mode bits are cleared. POSIX does not specify whether this also should happen when root does the <b>chown</b>(); the Linux behavior depends on the kernel version, and since Linux 2.2.13, root is treated like other users. In case of a non-group-executable file (i.e., one for which the <b>S_IXGRP</b> bit is not set) the <b>S_ISGID</b> bit indicates mandatory locking, and is not cleared by a <b>chown</b>().</p>
<p>When the owner or group of an executable file is changed (by any user), all capability sets for the file are cleared.</p> <h3>fchownat()</h3>
<p>The <b>fchownat</b>() system call operates in exactly the same way as <b>chown</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>chown</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>chown</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>The <i>flags</i> argument is a bit mask created by ORing together 0 or more of the following values;</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b> (since Linux 2.6.39)</dt> 
<dd>If <i>path</i> is an empty string, operate on the file referred to by <i>dirfd</i> (which may have been obtained using the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_PATH</b> flag). In this case, <i>dirfd</i> can refer to any type of file, not just a directory. If <i>dirfd</i> is <b>AT_FDCWD</b>, the call operates on the current working directory. This flag is Linux-specific; define <b>_GNU_SOURCE</b> to obtain its definition.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, do not dereference it: instead operate on the link itself, like <b>lchown</b>(). (By default, <b>fchownat</b>() dereferences symbolic links, like <b>chown</b>().)</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>fchownat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Depending on the filesystem, errors other than those listed below can be returned.</p>
<p>The more general errors for <b>chown</b>() are listed below.</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fchown</b>()) <i>fd</i> is not a valid open file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fchownat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>fchownat</b>()) Invalid flag specified in <i>flags</i>.</dd> 
<dt><b>EIO</b></dt> 
<dd>(<b>fchown</b>()) A low-level I/O error occurred while modifying the inode.</dd> 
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
<dd>(<b>fchownat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process did not have the required permissions (see above) to change owner and/or group.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file is marked immutable or append-only. (See <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const).)</dd> 
<dt><b>EROFS</b></dt> 
<dd>The named file resides on a read-only filesystem.</dd>
</dl> <h2>VERSIONS</h2>
<p>The 4.4BSD version can be used only by the superuser (that is, ordinary users cannot give away files).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>chown</b>()</dt> 
<dd>SVr4, POSIX.1-1988, 4.4BSD.</dd> 
<dt><b>fchown</b>()</dt> 
<dd>SVr4, 4.4BSD, SUSv1, POSIX.1-2001.</dd> 
<dt><b>lchown</b>()</dt> 
<dd>SVr4, 4.4BSD, SUSv1, POSIX.1-2001 XSI, POSIX.1-2008.</dd> 
<dt><b>fchownat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd>
</dl> <h2>NOTES</h2> <h3>Ownership of new files</h3>
<p>When a new file is created (by, for example, <b><a href="/docs/linux/man/2-open/">open</a></b>(2) or <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2)), its owner is made the same as the filesystem user ID of the creating process. The group of the file depends on a range of factors, including the type of filesystem, the options used to mount the filesystem, and whether or not the set-group-ID mode bit is enabled on the parent directory. If the filesystem supports the <b>-o grpid</b> (or, synonymously <b>-o bsdgroups</b>) and <b>-o nogrpid</b> (or, synonymously <b>-o sysvgroups</b>) <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) options, then the rules are as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If the filesystem is mounted with <b>-o grpid</b>, then the group of a new file is made the same as that of the parent directory.</dd> 
<dt>•</dt> 
<dd>If the filesystem is mounted with <b>-o nogrpid</b> and the set-group-ID bit is disabled on the parent directory, then the group of a new file is made the same as the process's filesystem GID.</dd> 
<dt>•</dt> 
<dd>If the filesystem is mounted with <b>-o nogrpid</b> and the set-group-ID bit is enabled on the parent directory, then the group of a new file is made the same as that of the parent directory.</dd>
</dl>
<p>As at Linux 4.12, the <b>-o grpid</b> and <b>-o nogrpid</b> mount options are supported by ext2, ext3, ext4, and XFS. Filesystems that don't support these mount options follow the <b>-o nogrpid</b> rules.</p> <h3>glibc notes</h3>
<p>On older kernels where <b>fchownat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>chown</b>() and <b>lchown</b>(). When <i>path</i> is relative, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>dirfd</i> argument.</p> <h3>NFS</h3>
<p>The <b>chown</b>() semantics are deliberately violated on NFS filesystems which have UID mapping enabled. Additionally, the semantics of all system calls which access the file contents are violated, because <b>chown</b>() may cause immediate access revocation on already open files. Client side caching may lead to a delay between the time where ownership have been changed to allow access for a user and the time where the file can actually be accessed by the user on other clients.</p> <h3>Historical details</h3>
<p>The original Linux <b>chown</b>(), <b>fchown</b>(), and <b>lchown</b>() system calls supported only 16-bit user and group IDs. Subsequently, Linux 2.4 added <b>chown32</b>(), <b>fchown32</b>(), and <b>lchown32</b>(), supporting 32-bit IDs. The glibc <b>chown</b>(), <b>fchown</b>(), and <b>lchown</b>() wrapper functions transparently deal with the variations across kernel versions.</p>
<p>Before Linux 2.1.81 (except 2.1.46), <b>chown</b>() did not follow symbolic links. Since Linux 2.1.81, <b>chown</b>() does follow symbolic links, and there is a new system call <b>lchown</b>() that does not follow symbolic links. Since Linux 2.1.86, this new call (that has the same semantics as the old <b>chown</b>()) has got the same syscall number, and <b>chown</b>() got the newly introduced number.</p> <h2>EXAMPLES</h2>
<p>The following program changes the ownership of the file named in its second command-line argument to the value specified in its first command-line argument. The new owner can be specified either as a numeric user ID, or as a username (which is converted to a user ID by using <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) to perform a lookup in the system password file).</p> <h3>Program source</h3>
<pre>#include &lt;pwd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    char           *endptr;
    uid_t          uid;
    struct passwd  *pwd;
    if (argc != 3 || argv[1][0] == '\0') {
        fprintf(stderr, &quot;%s &lt;owner&gt; &lt;file&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    uid = strtol(argv[1], &amp;endptr, 10);  /* Allow a numeric string */
    if (*endptr != '\0') {         /* Was not pure numeric string */
        pwd = getpwnam(argv[1]);   /* Try getting UID for username */
        if (pwd == NULL) {
            perror(&quot;getpwnam&quot;);
            exit(EXIT_FAILURE);
        }
        uid = pwd-&gt;pw_uid;
    }
    if (chown(argv[2], uid, -1) == -1) {
        perror(&quot;chown&quot;);
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
