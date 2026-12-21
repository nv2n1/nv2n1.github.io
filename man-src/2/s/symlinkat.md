---

title: "symlinkat(2)"
name: "symlinkat"
section: "2"
letter: "s"
url: "/docs/linux/man/2-symlinkat/"
description: "symlink, symlinkat – make a new name for a file"
---

<p>symlink, symlinkat – make a new name for a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int symlink(const char *target, const char *linkpath);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;unistd.h&gt;
int symlinkat(const char *target, int newdirfd, const char *linkpath);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>symlink():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><p>symlinkat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>symlink</b>() creates a symbolic link named <i>linkpath</i> which contains the string <i>target</i>.</p>
<p>Symbolic links are interpreted at run time as if the contents of the link had been substituted into the path being followed to find a file or directory.</p>
<p>Symbolic links may contain <i>..</i> path components, which (if used at the start of the link) refer to the parent directories of that in which the link resides.</p>
<p>A symbolic link (also known as a soft link) may point to an existing file or to a nonexistent one; the latter case is known as a dangling link.</p>
<p>The permissions of a symbolic link are irrelevant; the ownership is ignored when following the link (except when the <i>protected_symlinks</i> feature is enabled, as explained in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)), but is checked when removal or renaming of the link is requested and the link is in a directory with the sticky bit (<b>S_ISVTX</b>) set.</p>
<p>If <i>linkpath</i> exists, it will <i>not</i> be overwritten.</p> <h3>symlinkat()</h3>
<p>The <b>symlinkat</b>() system call operates in exactly the same way as <b>symlink</b>(), except for the differences described here.</p>
<p>If the pathname given in <i>linkpath</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>newdirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>symlink</b>() for a relative pathname).</p>
<p>If <i>linkpath</i> is relative and <i>newdirfd</i> is the special value <b>AT_FDCWD</b>, then <i>linkpath</i> is interpreted relative to the current working directory of the calling process (like <b>symlink</b>()).</p>
<p>If <i>linkpath</i> is absolute, then <i>newdirfd</i> is ignored.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>symlinkat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write access to the directory containing <i>linkpath</i> is denied, or one of the directories in the path prefix of <i>linkpath</i> did not allow search permission. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>symlinkat</b>()) <i>linkpath</i> is relative but <i>newdirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of resources on the filesystem has been exhausted. The resources could be inodes or disk blocks, depending on the filesystem implementation.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>linkpath</i> already exists.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>target</i> or <i>linkpath</i> points outside your accessible address space.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>linkpath</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>target</i> or <i>linkpath</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>linkpath</i> does not exist or is a dangling symbolic link, or <i>target</i> or <i>linkpath</i> is an empty string.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>symlinkat</b>()) <i>linkpath</i> is a relative pathname and <i>newdirfd</i> refers to a directory that has been deleted.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing the file has no room for the new directory entry.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>linkpath</i> is not, in fact, a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>symlinkat</b>()) <i>linkpath</i> is relative and <i>newdirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The filesystem containing <i>linkpath</i> does not support the creation of symbolic links.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>linkpath</i> is on a read-only filesystem.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>symlink</b>()</dt> 
<dd>SVr4, 4.3BSD, POSIX.1-2001.</dd> 
<dt><b>symlinkat</b>()</dt> 
<dd>POSIX.1-2008. Linux 2.6.16, glibc 2.4.</dd>
</dl> <h3>glibc notes</h3>
<p>On older kernels where <b>symlinkat</b>() is unavailable, the glibc wrapper function falls back to the use of <b>symlink</b>(). When <i>linkpath</i> is a relative pathname, glibc constructs a pathname based on the symbolic link in <i>/proc/self/fd</i> that corresponds to the <i>newdirfd</i> argument.</p> <h2>NOTES</h2>
<p>No checking of <i>target</i> is done.</p>
<p>Deleting the name referred to by a symbolic link will actually delete the file (unless it also has other hard links). If this behavior is not desired, use <b><a href="/docs/linux/man/2-link/">link</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ln/">ln</a></b>(1), <b><a href="/docs/linux/man/1-namei/">namei</a></b>(1), <b><a href="/docs/linux/man/2-lchown/">lchown</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
