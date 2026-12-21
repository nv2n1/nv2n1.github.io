---
title: "tmpnam_r(3)"
name: "tmpnam_r"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tmpnam_r/"
description: "tmpnam, tmpnam_r – create a name for a temporary file"
---

<p>tmpnam, tmpnam_r – create a name for a temporary file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
[[deprecated]] char *tmpnam(char *s);
[[deprecated]] char *tmpnam_r(char *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>tmpnam_r()
    Since glibc 2.19:
        _DEFAULT_SOURCE
    Up to and including glibc 2.19:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b> avoid using these functions; use <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3) instead.</p>
<p>The <b>tmpnam</b>() function returns a pointer to a string that is a valid filename, and such that a file with this name did not exist at some point in time, so that naive programmers may think it a suitable name for a temporary file. If the argument <i>s</i> is NULL, this name is generated in an internal static buffer and may be overwritten by the next call to <b>tmpnam</b>(). If <i>s</i> is not NULL, the name is copied to the character array (of length at least <i>L_tmpnam</i>) pointed to by <i>s</i> and the value <i>s</i> is returned in case of success.</p>
<p>The created pathname has a directory prefix <i>P_tmpdir</i>. (Both <i>L_tmpnam</i> and <i>P_tmpdir</i> are defined in <i>&lt;stdio.h&gt;</i>, just like the <b>TMP_MAX</b> mentioned below.)</p>
<p>The <b>tmpnam_r</b>() function performs the same task as <b>tmpnam</b>(), but returns NULL (to indicate an error) if <i>s</i> is NULL.</p> <h2>RETURN VALUE</h2>
<p>These functions return a pointer to a unique temporary filename, or NULL if a unique name cannot be generated.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tmpnam ()</td> <td>Thread safety</td> <td>MT-Unsafe race:tmpnam/!s</td> </tr> <tr> <td>tmpnam_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>tmpnam</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>tmpnam_r</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>tmpnam</b>()</dt> 
<dd>SVr4, 4.3BSD, C89, POSIX.1-2001. Obsolete in POSIX.1-2008.</dd> 
<dt><b>tmpnam_r</b>()</dt> 
<dd>Solaris.</dd>
</dl> <h2>NOTES</h2>
<p>The <b>tmpnam</b>() function generates a different string each time it is called, up to <b>TMP_MAX</b> times. If it is called more than <b>TMP_MAX</b> times, the behavior is implementation defined.</p>
<p>Although these functions generate names that are difficult to guess, it is nevertheless possible that between the time that the pathname is returned and the time that the program opens it, another program might create that pathname using <b><a href="/docs/linux/man/2-open/">open</a></b>(2), or create it as a symbolic link. This can lead to security holes. To avoid such possibilities, use the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_EXCL</b> flag to open the pathname. Or better yet, use <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3).</p>
<p>Portable applications that use threads cannot call <b>tmpnam</b>() with a NULL argument if either <b>_POSIX_THREADS</b> or <b>_POSIX_THREAD_SAFE_FUNCTIONS</b> is defined.</p> <h2>BUGS</h2>
<p>Never use these functions. Use <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3)</p>
