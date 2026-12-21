---

title: "renameat2(2)"
name: "renameat2"
section: "2"
letter: "r"
url: "/docs/linux/man/2-renameat2/"
description: "rename, renameat, renameat2 – change the name or location of a file"
---

<p>rename, renameat, renameat2 – change the name or location of a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int rename(const char *oldpath, const char *newpath);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;stdio.h&gt;
int renameat(int olddirfd, const char *oldpath,
             int newdirfd, const char *newpath);
int renameat2(int olddirfd, const char *oldpath,
             int newdirfd, const char *newpath, unsigned int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>renameat():
    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE
renameat2():
    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>rename</b>() renames a file, moving it between directories if required. Any other hard links to the file (as created using <b><a href="/docs/linux/man/2-link/">link</a></b>(2)) are unaffected. Open file descriptors for <i>oldpath</i> are also unaffected.</p>
<p>Various restrictions determine whether or not the rename operation succeeds: see ERRORS below.</p>
<p>If <i>newpath</i> already exists, it will be atomically replaced, so that there is no point at which another process attempting to access <i>newpath</i> will find it missing. However, there will probably be a window in which both <i>oldpath</i> and <i>newpath</i> refer to the file being renamed.</p>
<p>If <i>oldpath</i> and <i>newpath</i> are existing hard links referring to the same file, then <b>rename</b>() does nothing, and returns a success status.</p>
<p>If <i>newpath</i> exists but the operation fails for some reason, <b>rename</b>() guarantees to leave an instance of <i>newpath</i> in place.</p>
<p><i>oldpath</i> can specify a directory. In this case, <i>newpath</i> must either not exist, or it must specify an empty directory.</p>
<p>If <i>oldpath</i> refers to a symbolic link, the link is renamed; if <i>newpath</i> refers to a symbolic link, the link will be overwritten.</p> <h3>renameat()</h3>
<p>The <b>renameat</b>() system call operates in exactly the same way as <b>rename</b>(), except for the differences described here.</p>
<p>If the pathname given in <i>oldpath</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>olddirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>rename</b>() for a relative pathname).</p>
<p>If <i>oldpath</i> is relative and <i>olddirfd</i> is the special value <b>AT_FDCWD</b>, then <i>oldpath</i> is interpreted relative to the current working directory of the calling process (like <b>rename</b>()).</p>
<p>If <i>oldpath</i> is absolute, then <i>olddirfd</i> is ignored.</p>
<p>The interpretation of <i>newpath</i> is as for <i>oldpath</i>, except that a relative pathname is interpreted relative to the directory referred to by the file descriptor <i>newdirfd</i>.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>renameat</b>().</p> <h3>renameat2()</h3>
<p><b>renameat2</b>() has an additional <i>flags</i> argument. A <b>renameat2</b>() call with a zero <i>flags</i> argument is equivalent to <b>renameat</b>().</p>
<p>The <i>flags</i> argument is a bit mask consisting of zero or more of the following flags:</p>
<dl> 
<dt><b>RENAME_EXCHANGE</b></dt> 
<dd>Atomically exchange <i>oldpath</i> and <i>newpath</i>. Both pathnames must exist but may be of different types (e.g., one could be a non-empty directory and the other a symbolic link).</dd> 
<dt><b>RENAME_NOREPLACE</b></dt> 
<dd>Don't overwrite <i>newpath</i> of the rename. Return an error if <i>newpath</i> already exists.</dd>
<dd><b>RENAME_NOREPLACE</b> can't be employed together with <b>RENAME_EXCHANGE</b>.</dd> 
 
<dd><b>RENAME_NOREPLACE</b> requires support from the underlying filesystem. Support for various filesystems was added as follows:</dd></dl> <dl> 
<dt>•</dt> 
<dd>ext4 (Linux 3.15);</dd> 
<dt>•</dt> 
<dd>btrfs, tmpfs, and cifs (Linux 3.17);</dd> 
<dt>•</dt> 
<dd>xfs (Linux 4.0);</dd> 
<dt>•</dt> 
<dd>Support for many other filesystems was added in Linux 4.9, including ext2, minix, reiserfs, jfs, vfat, and bpf.</dd>
</dl> <dl> 
<dt><b>RENAME_WHITEOUT</b> (since Linux 3.18)</dt> 
<dd>This operation makes sense only for overlay/union filesystem implementations.</dd>
<dd>Specifying <b>RENAME_WHITEOUT</b> creates a &quot;whiteout&quot; object at the source of the rename at the same time as performing the rename. The whole operation is atomic, so that if the rename succeeds then the whiteout will also have been created.</dd> 
 
<dd>A &quot;whiteout&quot; is an object that has special meaning in union/overlay filesystem constructs. In these constructs, multiple layers exist and only the top one is ever modified. A whiteout on an upper layer will effectively hide a matching file in the lower layer, making it appear as if the file didn't exist.</dd> 
 
<dd>When a file that exists on the lower layer is renamed, the file is first copied up (if not already on the upper layer) and then renamed on the upper, read-write layer. At the same time, the source file needs to be &quot;whiteouted&quot; (so that the version of the source file in the lower layer is rendered invisible). The whole operation needs to be done atomically.</dd> 
 
<dd>When not part of a union/overlay, the whiteout appears as a character device with a {0,0} device number. (Note that other union/overlay implementations may employ different methods for storing whiteout entries; specifically, BSD union mount employs a separate inode type, <b>DT_WHT</b>, which, while supported by some filesystems available in Linux, such as CODA and XFS, is ignored by the kernel's whiteout support code, as of Linux 4.19, at least.)</dd> 
 
<dd><b>RENAME_WHITEOUT</b> requires the same privileges as creating a device node (i.e., the <b>CAP_MKNOD</b> capability).</dd> 
 
<dd><b>RENAME_WHITEOUT</b> can't be employed together with <b>RENAME_EXCHANGE</b>.</dd> 
 
<dd><b>RENAME_WHITEOUT</b> requires support from the underlying filesystem. Among the filesystems that support it are tmpfs (since Linux 3.18), ext4 (since Linux 3.18), XFS (since Linux 4.1), f2fs (since Linux 4.2), btrfs (since Linux 4.7), and ubifs (since Linux 4.9).</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write permission is denied for the directory containing <i>oldpath</i> or <i>newpath</i>, or, search permission is denied for one of the directories in the path prefix of <i>oldpath</i> or <i>newpath</i>, or <i>oldpath</i> is a directory and does not allow write permission (needed to update the <i>..</i> entry). (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The rename fails because <i>oldpath</i> or <i>newpath</i> is a directory that is in use by some process (perhaps as current working directory, or as root directory, or because it was open for reading) or is in use by the system (for example as a mount point), while the system considers this an error. (Note that there is no requirement to return <b>EBUSY</b> in such cases—there is nothing wrong with doing the rename anyway—but it is allowed to return <b>EBUSY</b> if the system cannot otherwise handle such situations.)</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of disk blocks on the filesystem has been exhausted.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>oldpath</i> or <i>newpath</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The new pathname contained a path prefix of the old, or, more generally, an attempt was made to make a directory a subdirectory of itself.</dd> 
<dt><b>EISDIR</b></dt> 
<dd><i>newpath</i> is an existing directory, but <i>oldpath</i> is not a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>oldpath</i> or <i>newpath</i>.</dd> 
<dt><b>EMLINK</b></dt> 
<dd><i>oldpath</i> already has the maximum number of links to it, or it was a directory and the directory containing <i>newpath</i> has the maximum number of links.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>oldpath</i> or <i>newpath</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The link named by <i>oldpath</i> does not exist; or, a directory component in <i>newpath</i> does not exist; or, <i>oldpath</i> or <i>newpath</i> is an empty string.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing the file has no room for the new directory entry.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>oldpath</i> or <i>newpath</i> is not, in fact, a directory. Or, <i>oldpath</i> is a directory, and <i>newpath</i> exists but is not a directory.</dd> 
<dt><b>ENOTEMPTY</b> or <b>EEXIST</b></dt> 
<dd><i>newpath</i> is a nonempty directory, that is, contains entries other than &quot;.&quot; and &quot;..&quot;.</dd> 
<dt><b>EPERM</b> or <b>EACCES</b></dt> 
<dd>The directory containing <i>oldpath</i> has the sticky bit (<b>S_ISVTX</b>) set and the process's effective user ID is neither the user ID of the file to be deleted nor that of the directory containing it, and the process is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability); or <i>newpath</i> is an existing file and the directory containing it has the sticky bit set and the process's effective user ID is neither the user ID of the file to be replaced nor that of the directory containing it, and the process is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability); or the filesystem containing <i>oldpath</i> does not support renaming of the type requested.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The file is on a read-only filesystem.</dd> 
<dt><b>EXDEV</b></dt> 
<dd><i>oldpath</i> and <i>newpath</i> are not on the same mounted filesystem. (Linux permits a filesystem to be mounted at multiple points, but <b>rename</b>() does not work across different mount points, even if the same filesystem is mounted on both.)</dd>
</dl>
<p>The following additional errors can occur for <b>renameat</b>() and <b>renameat2</b>():</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>oldpath</i> (<i>newpath</i>) is relative but <i>olddirfd</i> (<i>newdirfd</i>) is not a valid file descriptor.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>oldpath</i> is relative and <i>olddirfd</i> is a file descriptor referring to a file other than a directory; or similar for <i>newpath</i> and <i>newdirfd</i></dd>
</dl>
<p>The following additional errors can occur for <b>renameat2</b>():</p>
<dl> 
<dt><b>EEXIST</b></dt> 
<dd><i>flags</i> contains <b>RENAME_NOREPLACE</b> and <i>newpath</i> already exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid flag was specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Both <b>RENAME_NOREPLACE</b> and <b>RENAME_EXCHANGE</b> were specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Both <b>RENAME_WHITEOUT</b> and <b>RENAME_EXCHANGE</b> were specified in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The filesystem does not support one of the flags in <i>flags</i>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>flags</i> contains <b>RENAME_EXCHANGE</b> and <i>newpath</i> does not exist.</dd> 
<dt><b>EPERM</b></dt> 
<dd><b>RENAME_WHITEOUT</b> was specified in <i>flags</i>, but the caller does not have the <b>CAP_MKNOD</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>rename</b>()</dt> 
<dd>C11, POSIX.1-2024.</dd> 
<dt><b>renameat</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>renameat2</b>()</dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>rename</b>()</dt> 
<dd>C89, POSIX.1-2001, 4.3BSD.</dd> 
<dt><b>renameat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd> 
<dt><b>renameat2</b>()</dt> 
<dd>Linux 3.15, glibc 2.28.</dd>
</dl> <h3>glibc notes</h3>
<p>On older kernels where <b>renameat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>rename</b>(). When <i>oldpath</i> and <i>newpath</i> are relative pathnames, glibc constructs pathnames based on the symbolic links in <i>/proc/self/fd</i> that correspond to the <i>olddirfd</i> and <i>newdirfd</i> arguments.</p> <h2>BUGS</h2>
<p>On NFS filesystems, you can not assume that if the operation failed, the file was not renamed. If the server does the rename operation and then crashes, the retransmitted RPC which will be processed when the server is up again causes a failure. The application is expected to deal with this. See <b><a href="/docs/linux/man/2-link/">link</a></b>(2) for a similar problem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mv/">mv</a></b>(1), <b><a href="/docs/linux/man/1-rename/">rename</a></b>(1), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
