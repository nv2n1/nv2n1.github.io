---
title: "tempnam(3)"
name: "tempnam"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tempnam/"
description: "tempnam – create a name for a temporary file"
---

<p>tempnam – create a name for a temporary file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
char *tempnam(const char *dir, const char *pfx);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tempnam():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><i>Never use this function.</i> Use <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3) instead.</p>
<p>The <b>tempnam</b>() function returns a pointer to a string that is a valid filename, and such that a file with this name did not exist when <b>tempnam</b>() checked. The filename suffix of the pathname generated will start with <i>pfx</i> in case <i>pfx</i> is a non-NULL string of at most five bytes. The directory prefix part of the pathname generated is required to be &quot;appropriate&quot; (often that at least implies writable).</p>
<p>Attempts to find an appropriate directory go through the following steps:</p>
<dl> 
<dt>(1)</dt> 
<dd>In case the environment variable <b>TMPDIR</b> exists and contains the name of an appropriate directory, that is used.</dd> 
<dt>(2)</dt> 
<dd>Otherwise, if the <i>dir</i> argument is non-NULL and appropriate, it is used.</dd> 
<dt>(3)</dt> 
<dd>Otherwise, <i>P_tmpdir</i> (as defined in <i>&lt;stdio.h&gt;</i>) is used when appropriate.</dd> 
<dt>(4)</dt> 
<dd>Finally an implementation-defined directory may be used.</dd>
</dl>
<p>The string returned by <b>tempnam</b>() is allocated using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and hence should be freed by <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>tempnam</b>() function returns a pointer to a unique temporary filename. It returns NULL if a unique name cannot be generated, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocation of storage failed.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tempnam ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, POSIX.1-2001. Obsoleted in POSIX.1-2008.</p> <h2>NOTES</h2>
<p>Although <b>tempnam</b>() generates names that are difficult to guess, it is nevertheless possible that between the time that <b>tempnam</b>() returns a pathname, and the time that the program opens it, another program might create that pathname using <b><a href="/docs/linux/man/2-open/">open</a></b>(2), or create it as a symbolic link. This can lead to security holes. To avoid such possibilities, use the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_EXCL</b> flag to open the pathname. Or better yet, use <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3).</p>
<p>SUSv2 does not mention the use of <b>TMPDIR</b>; glibc will use it only when the program is not set-user-ID. On SVr4, the directory used under <b>(4)</b> is <i>/tmp</i> (and this is what glibc does).</p>
<p>Because it dynamically allocates memory used to return the pathname, <b>tempnam</b>() is reentrant, and thus thread safe, unlike <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3).</p>
<p>The <b>tempnam</b>() function generates a different string each time it is called, up to <b>TMP_MAX</b> (defined in <i>&lt;stdio.h&gt;</i>) times. If it is called more than <b>TMP_MAX</b> times, the behavior is implementation defined.</p>
<p><b>tempnam</b>() uses at most the first five bytes from <i>pfx</i>.</p>
<p>The glibc implementation of <b>tempnam</b>() fails with the error <b>EEXIST</b> upon failure to find a unique name.</p> <h2>BUGS</h2>
<p>The precise meaning of &quot;appropriate&quot; is undefined; it is unspecified how accessibility of a directory is determined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3)</p>
