---
title: "seekdir(3)"
name: "seekdir"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seekdir/"
description: "seekdir – set the position of the next readdir() call in the directory stream."
---

<p>seekdir – set the position of the next readdir() call in the directory stream.</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
void seekdir(DIR *dirp, long loc);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>seekdir():</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>seekdir</b>() function sets the location in the directory stream from which the next <b><a href="/docs/linux/man/2-readdir/">readdir</a></b>(2) call will start. The <i>loc</i> argument should be a value returned by a previous call to <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>seekdir</b>() function returns no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>seekdir ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>Up to glibc 2.1.1, the type of the <i>loc</i> argument was <i>off_t</i>. POSIX.1-2001 specifies <i>long</i>, and this is the type used since glibc 2.1.2. See <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3) for information on why you should be careful in making any assumptions about the value in this argument.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
