---
title: "confstr(3)"
name: "confstr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-confstr/"
description: "confstr – get configuration dependent string variables"
---

<p>confstr – get configuration dependent string variables</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
size_t confstr(size_t size;
               int name, char buf[size], size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>confstr():</p><pre><code>    _POSIX_C_SOURCE &gt;= 2 || _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>confstr</b>() gets the value of configuration-dependent string variables.</p>
<p>The <i>name</i> argument is the system variable to be queried. The following variables are supported:</p>
<dl> 
<dt><b>_CS_GNU_LIBC_VERSION</b> (GNU C library only; since glibc 2.3.2)</dt> 
<dd>A string which identifies the GNU C library version on this system (e.g., &quot;glibc 2.3.4&quot;).</dd> 
<dt><b>_CS_GNU_LIBPTHREAD_VERSION</b> (GNU C library only; since glibc 2.3.2)</dt> 
<dd>A string which identifies the POSIX implementation supplied by this C library (e.g., &quot;NPTL 2.3.4&quot; or &quot;linuxthreads-0.10&quot;).</dd> 
<dt><b>_CS_PATH</b></dt> 
<dd>A value for the <b>PATH</b> variable which indicates where all the POSIX.2 standard utilities can be found.</dd>
</dl>
<p>If <i>buf</i> is not NULL and <i>size</i> is not zero, <b>confstr</b>() copies the value of the string to <i>buf</i> truncated to <i>size - 1</i> bytes if necessary, with a null byte ('\0') as terminator. This can be detected by comparing the return value of <b>confstr</b>() against <i>size</i>.</p>
<p>If <i>size</i> is zero and <i>buf</i> is NULL, <b>confstr</b>() just returns the value as defined below.</p> <h2>RETURN VALUE</h2>
<p>If <i>name</i> is a valid configuration variable, <b>confstr</b>() returns the number of bytes (including the terminating null byte) that would be required to hold the entire value of that variable. This value may be greater than <i>size</i>, which means that the value in <i>buf</i> is truncated.</p>
<p>If <i>name</i> is a valid configuration variable, but that variable does not have a value, then <b>confstr</b>() returns 0. If <i>name</i> does not correspond to a valid configuration variable, <b>confstr</b>() returns 0, and <i>errno</i> is set to <b>EINVAL</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>name</i> is invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>confstr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The following code fragment determines the path where to find the POSIX.2 system utilities:</p>

<pre>char *pathbuf;
size_t n;
n = confstr(_CS_PATH, NULL, (size_t) 0);
pathbuf = malloc(n);
if (pathbuf == NULL)
    abort();
confstr(_CS_PATH, pathbuf, n);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3), <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/3-system/">system</a></b>(3)</p>
