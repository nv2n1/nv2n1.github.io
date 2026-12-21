---

title: "futimes(3)"
name: "futimes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-futimes/"
description: "futimes, lutimes – change file timestamps"
---

<p>futimes, lutimes – change file timestamps</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int futimes(int fd, const struct timeval tv[2]);
int lutimes(const char *path, const struct timeval tv[2]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>futimes(), lutimes():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>futimes</b>() changes the access and modification times of a file in the same way as <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), with the difference that the file whose timestamps are to be changed is specified via a file descriptor, <i>fd</i>, rather than via a pathname.</p>
<p><b>lutimes</b>() changes the access and modification times of a file in the same way as <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), with the difference that if <i>path</i> refers to a symbolic link, then the link is not dereferenced: instead, the timestamps of the symbolic link are changed.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Errors are as for <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), with the following additions for <b>futimes</b>():</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The <i>/proc</i> filesystem could not be accessed.</dd>
</dl>
<p>The following additional error may occur for <b>lutimes</b>():</p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The kernel does not support this call; Linux 2.6.22 or later is required.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>futimes (), lutimes ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>Linux, BSD.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>futimes</b>()</dt> 
<dd>glibc 2.3.</dd> 
<dt><b>lutimes</b>()</dt> 
<dd>glibc 2.6.</dd>
</dl> <h2>NOTES</h2>
<p><b>lutimes</b>() is implemented using the <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2) system call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
