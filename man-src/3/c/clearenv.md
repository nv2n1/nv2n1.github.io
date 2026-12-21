---

title: "clearenv(3)"
name: "clearenv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clearenv/"
description: "clearenv – clear the environment"
---

<p>clearenv – clear the environment</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int clearenv(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>clearenv():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clearenv</b>() function clears the environment of all name-value pairs and sets the value of the external variable <i>environ</i> to NULL. After this call, new variables can be added to the environment using <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3) and <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>clearenv</b>() function returns zero on success, and a nonzero value on failure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clearenv ()</td> <td>Thread safety</td> <td>MT-Unsafe const:env</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>putenv</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>clearenv</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>putenv</b>()</dt> 
<dd>glibc 2.0. POSIX.1-2001.</dd> 
<dt><b>clearenv</b>()</dt> 
<dd>glibc 2.0.</dd>
</dl>
<p>Various UNIX variants (DG/UX, HP-UX, QNX, ...). POSIX.9 (bindings for FORTRAN77). POSIX.1-1996 did not accept <b>clearenv</b>() and <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), but changed its mind and scheduled these functions for some later issue of this standard (see §B.4.6.1). However, POSIX.1-2001 adds only <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), and rejected <b>clearenv</b>().</p> <h2>NOTES</h2>
<p>On systems where <b>clearenv</b>() is unavailable, the assignment</p>

<pre>environ = NULL;
</pre><p>will probably do.</p>
<p>The <b>clearenv</b>() function may be useful in security-conscious applications that want to precisely control the environment that is passed to programs executed using <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3). The application would do this by first clearing the environment and then adding select environment variables.</p>
<p>Note that the main effect of <b>clearenv</b>() is to adjust the value of the pointer <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7); this function does not erase the contents of the buffers containing the environment definitions.</p>
<p>The DG/UX and Tru64 man pages write: If <i>environ</i> has been modified by anything other than the <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), or <b>clearenv</b>() functions, then <b>clearenv</b>() will return an error and the process environment will remain unchanged.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)</p>
