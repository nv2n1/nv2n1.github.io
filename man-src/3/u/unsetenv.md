---
title: "unsetenv(3)"
name: "unsetenv"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unsetenv/"
description: "setenv – change or add an environment variable"
---

<p>setenv – change or add an environment variable</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int setenv(const char *name, const char *value, int overwrite);
int unsetenv(const char *name);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setenv(), unsetenv():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>setenv</b>() function adds the variable <i>name</i> to the environment with the value <i>value</i>, if <i>name</i> does not already exist. If <i>name</i> does exist in the environment, then its value is changed to <i>value</i> if <i>overwrite</i> is nonzero; if <i>overwrite</i> is zero, then the value of <i>name</i> is not changed (and <b>setenv</b>() returns a success status). This function makes copies of the strings pointed to by <i>name</i> and <i>value</i> (by contrast with <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3)).</p>
<p>The <b>unsetenv</b>() function deletes the variable <i>name</i> from the environment. If <i>name</i> does not exist in the environment, then the function succeeds, and the environment is unchanged.</p> <h2>RETURN VALUE</h2>
<p><b>setenv</b>() and <b>unsetenv</b>() functions return zero on success, or -1 on error, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>name</i> is NULL, points to a string of length 0, or contains an '=' character.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to add a new variable to the environment.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setenv (), unsetenv ()</td> <td>Thread safety</td> <td>MT-Unsafe const:env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p>
<p>Prior to glibc 2.2.2, <b>unsetenv</b>() was prototyped as returning <i>void</i>; more recent glibc versions follow the POSIX.1-compliant prototype shown in the SYNOPSIS.</p> <h2>CAVEATS</h2>
<p>POSIX.1 does not require <b>setenv</b>() or <b>unsetenv</b>() to be reentrant.</p> <h2>BUGS</h2>
<p>POSIX.1 specifies that if <i>name</i> contains an '=' character, then <b>setenv</b>() should fail with the error <b>EINVAL</b>; however, versions of glibc before glibc 2.3.4 allowed an '=' sign in <i>name</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-clearenv/">clearenv</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)</p>
