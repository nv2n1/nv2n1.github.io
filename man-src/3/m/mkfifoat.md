---

title: "mkfifoat(3)"
name: "mkfifoat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkfifoat/"
description: "mkfifo, mkfifoat – make a FIFO special file (a named pipe)"
---

<p>mkfifo, mkfifoat – make a FIFO special file (a named pipe)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
int mkfifo(const char *path, mode_t mode);
#include &lt;fcntl.h&gt;           /* Definition of AT_* constants */
#include &lt;sys/stat.h&gt;
int mkfifoat(int dirfd, const char *path, mode_t mode);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mkfifoat():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _ATFILE_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>mkfifo</b>() makes a FIFO special file with name <i>path</i>. <i>mode</i> specifies the FIFO's permissions. It is modified by the process's <b>umask</b> in the usual way: the permissions of the created file are <i>(mode &amp; ~umask)</i>.</p>
<p>A FIFO special file is similar to a pipe, except that it is created in a different way. Instead of being an anonymous communications channel, a FIFO special file is entered into the filesystem by calling <b>mkfifo</b>().</p>
<p>Once you have created a FIFO special file in this way, any process can open it for reading or writing, in the same way as an ordinary file. However, it has to be open at both ends simultaneously before you can proceed to do any input or output operations on it. Opening a FIFO for reading normally blocks until some other process opens the same FIFO for writing, and vice versa. See <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7) for nonblocking handling of FIFO special files.</p> <h3>mkfifoat()</h3>
<p>The <b>mkfifoat</b>() function operates in exactly the same way as <b>mkfifo</b>(), except for the differences described here.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>mkfifo</b>() for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b>mkfifo</b>()).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>mkfifoat</b>().</p> <h2>RETURN VALUE</h2>
<p>On success <b>mkfifo</b>() and <b>mkfifoat</b>() return 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>One of the directories in <i>path</i> did not allow search (execute) permission.</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>mkfifoat</b>()) <i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of disk blocks or inodes on the filesystem has been exhausted.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>path</i> already exists. This includes the case where <i>path</i> is a symbolic link, dangling or not.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>Either the total size of <i>path</i> is greater than <b>PATH_MAX</b>, or an individual filename component has a length greater than <b>NAME_MAX</b>. In the GNU system, there is no imposed limit on overall filename length, but some filesystems may place limits on the length of a component.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The directory or filesystem has no room for the new file.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not, in fact, a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>mkfifoat</b>()) <i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a read-only filesystem.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mkfifo (), mkfifoat ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>It is implemented using <b><a href="/docs/linux/man/2-mknodat/">mknodat</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mkfifo</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>mkfifoat</b>()</dt> 
<dd>glibc 2.4. POSIX.1-2008.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfifo/">mkfifo</a></b>(1), <b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/7-fifo/">fifo</a></b>(7)</p>
