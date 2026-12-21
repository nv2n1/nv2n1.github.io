---
title: "putenv(3)"
name: "putenv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putenv/"
description: "putenv – change or add an environment variable"
---

<p>putenv – change or add an environment variable</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int putenv(char *string);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>putenv():</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>putenv</b>() function adds or changes the value of environment variables. The argument <i>string</i> is of the form <i>name</i>=<i>value</i>. If <i>name</i> does not already exist in the environment, then <i>string</i> is added to the environment. If <i>name</i> does exist, then the value of <i>name</i> in the environment is changed to <i>value</i>. The string pointed to by <i>string</i> becomes part of the environment, so altering the string changes the environment.</p> <h2>RETURN VALUE</h2>
<p>The <b>putenv</b>() function returns zero on success. On failure, it returns a nonzero value, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient space to allocate new environment.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>putenv ()</td> <td>Thread safety</td> <td>MT-Unsafe const:env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr2, 4.3BSD-Reno.</p>
<p>The <b>putenv</b>() function is not required to be reentrant, and the one in glibc 2.0 is not, but the glibc 2.1 version is.</p>
<p>Since glibc 2.1.2, the glibc implementation conforms to SUSv2: the pointer <i>string</i> given to <b>putenv</b>() is used. In particular, this string becomes part of the environment; changing it later will change the environment. (Thus, it is an error to call <b>putenv</b>() with an automatic variable as the argument, then return from the calling function while <i>string</i> is still part of the environment.) However, from glibc 2.0 to glibc 2.1.1, it differs: a copy of the string is used. On the one hand this causes a memory leak, and on the other hand it violates SUSv2.</p>
<p>The 4.3BSD-Reno version, like glibc 2.0, uses a copy; this is fixed in all modern BSDs.</p>
<p>SUSv2 removes the <i>const</i> from the prototype, and so does glibc 2.1.3.</p>
<p>The GNU C library implementation provides a nonstandard extension. If <i>string</i> does not include an equal sign:</p>

<pre>putenv(&quot;NAME&quot;);
</pre><p>then the named variable is removed from the caller's environment.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-clearenv/">clearenv</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)</p>
