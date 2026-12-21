---

title: "fchdir(2)"
name: "fchdir"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fchdir/"
description: "chdir, fchdir – change working directory"
---

<p>chdir, fchdir – change working directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int chdir(const char *path);
int fchdir(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fchdir():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc up to and including 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>chdir</b>() changes the current working directory of the calling process to the directory specified in <i>path</i>.</p>
<p><b>fchdir</b>() is identical to <b>chdir</b>(); the only difference is that the directory is given as an open file descriptor.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Depending on the filesystem, other errors can be returned. The more general errors for <b>chdir</b>() are listed below:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for one of the components of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The directory specified in <i>path</i> does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of <i>path</i> is not a directory.</dd>
</dl>
<p>The general errors for <b>fchdir</b>() are listed below:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission was denied on the directory open on <i>fd</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>fd</i> does not refer to a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>chdir</b>()</dt> 
<dd>SVr4, POSIX.1-1988, 4.4BSD.</dd> 
<dt><b>fchdir</b>()</dt> 
<dd>SVr4, 4.4BSD, SUSv1, POSIX.1-2001 XSI, POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p>The current working directory is the starting point for interpreting relative pathnames (those not starting with '/').</p>
<p>A child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's current working directory. The current working directory is left unchanged by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
