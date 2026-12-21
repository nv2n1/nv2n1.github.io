---

title: "dirfd(3)"
name: "dirfd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dirfd/"
description: "dirfd – get directory stream file descriptor"
---

<p>dirfd – get directory stream file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;dirent.h&gt;
int dirfd(DIR *dirp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>dirfd():</p><pre><code>    /* Since glibc 2.10: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>dirfd</b>() returns the file descriptor associated with the directory stream <i>dirp</i>.</p>
<p>This file descriptor is the one used internally by the directory stream. As a result, it is useful only for functions which do not depend on or alter the file position, such as <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) and <b><a href="/docs/linux/man/2-fchdir/">fchdir</a></b>(2). It will be automatically closed when <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3) is called.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>dirfd</b>() returns a file descriptor (a nonnegative integer). On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>POSIX.1-2008 specifies two errors, neither of which is returned by the current implementation.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dirp</i> does not refer to a valid directory stream.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The implementation does not support the association of a file descriptor with a directory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dirfd ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>4.3BSD-Reno (not in 4.2BSD).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
