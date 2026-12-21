---
title: "ptsname_r(3)"
name: "ptsname_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptsname_r/"
description: "ptsname, ptsname_r – get the name of the slave pseudoterminal"
---

<p>ptsname, ptsname_r – get the name of the slave pseudoterminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
char *ptsname(int fd);
int ptsname_r(size_t size;
              int fd, char buf[size], size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ptsname():</p><pre><code>    Since glibc 2.24:
        _XOPEN_SOURCE &gt;= 500
    glibc 2.23 and earlier:
        _XOPEN_SOURCE</code></pre><p>ptsname_r():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ptsname</b>() function returns the name of the slave pseudoterminal device corresponding to the master referred to by the file descriptor <i>fd</i>.</p>
<p>The <b>ptsname_r</b>() function is the reentrant equivalent of <b>ptsname</b>(). It returns the name of the slave pseudoterminal device as a null-terminated string in the buffer pointed to by <i>buf</i>. The <i>size</i> argument specifies the number of bytes available in <i>buf</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>ptsname</b>() returns a pointer to a string in static storage which will be overwritten by subsequent calls. This pointer must not be freed. On failure, NULL is returned.</p>
<p>On success, <b>ptsname_r</b>() returns 0. On failure, an error number is returned to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>ptsname_r</b>() only) <i>buf</i> is NULL. (This error is returned only for glibc 2.25 and earlier.)</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>fd</i> does not refer to a pseudoterminal master device.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>(<b>ptsname_r</b>() only) <i>buf</i> is too small.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ptsname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:ptsname</td> </tr> <tr> <td>ptsname_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>A version of <b>ptsname_r</b>() is documented on Tru64, HP-UX, and FreeBSD, but on those implementations, -1 is returned on error, with <i>errno</i> set to indicate the error. Avoid using this function in portable programs.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>ptsname</b>():</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>ptsname_r</b>():</dt> 
<dd>POSIX.1-2024.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>ptsname</b>():</dt> 
<dd>POSIX.1-2001. glibc 2.1.</dd>
</dl>
<p><b>ptsname</b>() is part of the UNIX 98 pseudoterminal support (see <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4)).</p>
<dl> 
<dt><b>ptsname_r</b>():</dt> 
<dd>GNU.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3), <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3), <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
