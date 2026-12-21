---
title: "sys_errlist(3)"
name: "sys_errlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys_errlist/"
description: "perror – print a system error message"
---

<p>perror – print a system error message</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
void perror(const char *s);
#include &lt;errno.h&gt;
int errno;  /* Not really declared this way; see errno(3) */
[[deprecated]] const char *const sys_errlist[];
[[deprecated]] int sys_nerr;</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sys_errlist, sys_nerr:</p><pre><code>    From glibc 2.19 to glibc 2.31:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>perror</b>() function produces a message on standard error describing the last error encountered during a call to a system or library function.</p>
<p>First (if <i>s</i> is not NULL and <i>*s</i> is not a null byte ('\0')), the argument string <i>s</i> is printed, followed by a colon and a blank. Then an error message corresponding to the current value of <i>errno</i> and a new-line.</p>
<p>To be of most use, the argument string should include the name of the function that incurred the error.</p>
<p>The global error list <i>sys_errlist</i>[], which can be indexed by <i>errno</i>, can be used to obtain the error message without the newline. The largest message number provided in the table is <i>sys_nerr</i>-1. Be careful when directly accessing this list, because new error values may not have been added to <i>sys_errlist</i>[]. The use of <i>sys_errlist</i>[] is nowadays deprecated; use <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) instead.</p>
<p>When a system call fails, it usually returns -1 and sets the variable <i>errno</i> to a value describing what went wrong. (These values can be found in <i>&lt;errno.h&gt;</i>.) Many library functions do likewise. The function <b>perror</b>() serves to translate this error code into human-readable form. Note that <i>errno</i> is undefined after a successful system call or library function call: this call may well change this variable, even though it succeeds, for example because it internally used some other library function that failed. Thus, if a failing call is not immediately followed by a call to <b>perror</b>(), the value of <i>errno</i> should be saved.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>perror ()</td> <td>Thread safety</td> <td>MT-Safe race:stderr</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><i>errno</i></dt> 
 
<dt><b>perror</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><i>sys_nerr</i></dt> 
 
<dt><i>sys_errlist</i></dt> 
<dd>BSD.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><i>errno</i></dt> 
 
<dt><b>perror</b>()</dt> 
<dd>POSIX.1-2001, C89, 4.3BSD.</dd> 
<dt><i>sys_nerr</i></dt> 
 
<dt><i>sys_errlist</i></dt> 
<dd>Removed in glibc 2.32.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-err/">err</a></b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-error/">error</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
