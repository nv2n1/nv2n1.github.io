---
title: "secure_getenv(3)"
name: "secure_getenv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-secure_getenv/"
description: "getenv, secure_getenv – get an environment variable"
---

<p>getenv, secure_getenv – get an environment variable</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
char *getenv(const char *name);
char *secure_getenv(const char *name);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>secure_getenv():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getenv</b>() function searches the environment list to find the environment variable <i>name</i>, and returns a pointer to the corresponding <i>value</i> string.</p>
<p>The <b>secure_getenv</b>() function is just like <b>getenv</b>() except that it returns NULL in cases where &quot;secure execution&quot; is required. Secure execution is required if one of the following conditions was true when the program run by the calling process was loaded:</p>
<dl> 
<dt>•</dt> 
<dd>the process's effective user ID did not match its real user ID or the process's effective group ID did not match its real group ID (typically this is the result of executing a set-user-ID or set-group-ID program);</dd> 
<dt>•</dt> 
<dd>the effective capability bit was set on the executable file; or</dd> 
<dt>•</dt> 
<dd>the process has a nonempty permitted capability set.</dd>
</dl>
<p>Secure execution may also be required if triggered by some Linux security modules.</p>
<p>The <b>secure_getenv</b>() function is intended for use in general-purpose libraries to avoid vulnerabilities that could occur if set-user-ID or set-group-ID programs accidentally trusted the environment.</p> <h2>RETURN VALUE</h2>
<p>The <b>getenv</b>() function returns a pointer to the value in the environment, or NULL if there is no match.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getenv (), secure_getenv ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>getenv</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>secure_getenv</b>()</dt> 
<dd>POSIX.1-2024.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getenv</b>()</dt> 
<dd>POSIX.1-2001, C89, C99, SVr4, 4.3BSD.</dd> 
<dt><b>secure_getenv</b>()</dt> 
<dd>POSIX.1-2024, glibc 2.17.</dd>
</dl> <h2>NOTES</h2>
<p>The strings in the environment list are of the form <i>name=value</i>.</p>
<p>As typically implemented, <b>getenv</b>() returns a pointer to a string within the environment list. The caller must take care not to modify this string, since that would change the environment of the process.</p>
<p>The implementation of <b>getenv</b>() is not required to be reentrant. The string pointed to by the return value of <b>getenv</b>() may be statically allocated, and can be modified by a subsequent call to <b>getenv</b>(), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), or <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3).</p>
<p>The &quot;secure execution&quot; mode of <b>secure_getenv</b>() is controlled by the <b>AT_SECURE</b> flag contained in the auxiliary vector passed from the kernel to user space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-clearenv/">clearenv</a></b>(3), <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)</p>
