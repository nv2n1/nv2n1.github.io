---
title: "telldir(3)"
name: "telldir"
section: "3"
letter: "t"
url: "/docs/linux/man/3-telldir/"
description: "telldir – return current location in directory stream"
---

<p>telldir – return current location in directory stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
long telldir(DIR *dirp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>telldir():</p><pre><code>    _XOPEN_SOURCE
       || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
       || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>telldir</b>() function returns the current location associated with the directory stream <i>dirp</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>telldir</b>() function returns the current location in the directory stream. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>Invalid directory stream descriptor <i>dirp</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>telldir ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p>
<p>Up to glibc 2.1.1, the return type of <b>telldir</b>() was <i>off_t</i>. POSIX.1-2001 specifies <i>long</i>, and this is the type used since glibc 2.1.2.</p>
<p>In early filesystems, the value returned by <b>telldir</b>() was a simple file offset within a directory. Modern filesystems use tree or hash structures, rather than flat tables, to represent directories. On such filesystems, the value returned by <b>telldir</b>() (and used internally by <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3)) is a &quot;cookie&quot; that is used by the implementation to derive a position within a directory. Application programs should treat this strictly as an opaque value, making <i>no</i> assumptions about its contents.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3)</p>
