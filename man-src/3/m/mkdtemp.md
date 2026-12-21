---

title: "mkdtemp(3)"
name: "mkdtemp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdtemp/"
description: "mkdtemp – create a unique temporary directory"
---

<p>mkdtemp – create a unique temporary directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
char *mkdtemp(char *template);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mkdtemp():</p><pre><code>    /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc 2.19 and earlier: */ _BSD_SOURCE
        || /* Since glibc 2.10: */ _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkdtemp</b>() function generates a uniquely named temporary directory from <i>template</i>. The last six characters of <i>template</i> must be XXXXXX and these are replaced with a string that makes the directory name unique. The directory is then created with permissions 0700. Since it will be modified, <i>template</i> must not be a string constant, but should be declared as a character array.</p> <h2>RETURN VALUE</h2>
<p>The <b>mkdtemp</b>() function returns a pointer to the modified template string on success, and NULL on failure, in which case <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The last six characters of <i>template</i> were not XXXXXX. Now <i>template</i> is unchanged.</dd>
</dl>
<p>Also see <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2) for other possible values for <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mkdtemp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1.91. NetBSD 1.4. POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mktemp/">mktemp</a></b>(1), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3)</p>
