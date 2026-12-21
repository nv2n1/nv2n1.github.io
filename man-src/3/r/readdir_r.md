---
title: "readdir_r(3)"
name: "readdir_r"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readdir_r/"
description: "readdir_r – read a directory"
---

<p>readdir_r – read a directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
[[deprecated]] int readdir_r(DIR *restrict dirp,
                             struct dirent *restrict entry,
                             struct dirent **restrict result);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>readdir_r():</p><pre><code>    _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function is deprecated; use <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) instead.</p>
<p>The <b>readdir_r</b>() function was invented as a reentrant version of <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3). It reads the next directory entry from the directory stream <i>dirp</i>, and returns it in the caller-allocated buffer pointed to by <i>entry</i>. For details of the <i>dirent</i> structure, see <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3).</p>
<p>A pointer to the returned buffer is placed in <i>*result</i>; if the end of the directory stream was encountered, then NULL is instead returned in <i>*result</i>.</p>
<p>It is recommended that applications use <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) instead of <b>readdir_r</b>(). Furthermore, since glibc 2.24, glibc deprecates <b>readdir_r</b>(). The reasons are as follows:</p>
<dl> 
<dt>•</dt> 
<dd>On systems where <b>NAME_MAX</b> is undefined, calling <b>readdir_r</b>() may be unsafe because the interface does not allow the caller to specify the length of the buffer used for the returned directory entry.</dd> 
<dt>•</dt> 
<dd>On some systems, <b>readdir_r</b>() can't read directory entries with very long names. When the glibc implementation encounters such a name, <b>readdir_r</b>() fails with the error <b>ENAMETOOLONG</b> <i>after the final directory entry has been read</i>. On some other systems, <b>readdir_r</b>() may return a success status, but the returned <i>d_name</i> field may not be null terminated or may be truncated.</dd> 
<dt>•</dt> 
<dd>In the current POSIX.1 specification (POSIX.1-2008), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) is not required to be thread-safe. However, in modern implementations (including the glibc implementation), concurrent calls to <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) that specify different directory streams are thread-safe. Therefore, the use of <b>readdir_r</b>() is generally unnecessary in multithreaded programs. In cases where multiple threads must read from the same directory stream, using <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) with external synchronization is still preferable to the use of <b>readdir_r</b>(), for the reasons given in the points above.</dd> 
<dt>•</dt> 
<dd>It is expected that a future version of POSIX.1 will make <b>readdir_r</b>() obsolete, and require that <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) be thread-safe when concurrently employed on different directory streams.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>readdir_r</b>() function returns 0 on success. On error, it returns a positive error number (listed under ERRORS). If the end of the directory stream is reached, <b>readdir_r</b>() returns 0, and returns NULL in <i>*result</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>Invalid directory stream descriptor <i>dirp</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A directory entry whose name was too long to be read was encountered.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>readdir_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3)</p>
