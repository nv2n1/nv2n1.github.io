---

title: "fdopendir(3)"
name: "fdopendir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdopendir/"
description: "opendir, fdopendir – open a directory"
---

<p>opendir, fdopendir – open a directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;dirent.h&gt;
DIR *opendir(const char *name);
DIR *fdopendir(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fdopendir():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opendir</b>() function opens a directory stream corresponding to the directory <i>name</i>, and returns a pointer to the directory stream. The stream is positioned at the first entry in the directory.</p>
<p>The <b>fdopendir</b>() function is like <b>opendir</b>(), but returns a directory stream for the directory referred to by the open file descriptor <i>fd</i>. After a successful call to <b>fdopendir</b>(), <i>fd</i> is used internally by the implementation, and should not otherwise be used by the application.</p> <h2>RETURN VALUE</h2>
<p>The <b>opendir</b>() and <b>fdopendir</b>() functions return a pointer to the directory stream. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Permission denied.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor opened for reading.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>name</i> was too long.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>Directory does not exist, or <i>name</i> is an empty string.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete the operation.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>name</i> is not a directory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>opendir (), fdopendir ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>opendir</b>()</dt> 
<dd>SVr4, 4.3BSD, POSIX.1-2001.</dd> 
<dt><b>fdopendir</b>()</dt> 
<dd>POSIX.1-2008. glibc 2.4.</dd>
</dl> <h2>NOTES</h2>
<p>Filename entries can be read from a directory stream using <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3).</p>
<p>The underlying file descriptor of the directory stream can be obtained using <b><a href="/docs/linux/man/3-dirfd/">dirfd</a></b>(3).</p>
<p>The <b>opendir</b>() function sets the close-on-exec flag for the file descriptor underlying the <i>DIR *</i>. The <b>fdopendir</b>() function leaves the setting of the close-on-exec flag unchanged for the file descriptor, <i>fd</i>. POSIX.1-200x leaves it unspecified whether a successful call to <b>fdopendir</b>() will set the close-on-exec flag for the file descriptor, <i>fd</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b><a href="/docs/linux/man/3-dirfd/">dirfd</a></b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
