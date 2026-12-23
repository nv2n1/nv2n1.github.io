---
title: "uimaxabs(3)"
name: "uimaxabs"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uimaxabs/"
description: "abs, labs, llabs, imaxabs, uabs, ulabs, ullabs, umaxabs – compute the absolute value of an integer"
---

<p>abs, labs, llabs, imaxabs, uabs, ulabs, ullabs, umaxabs – compute the absolute value of an integer</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int abs(int j);
long labs(long j);
long long llabs(long long j);
unsigned int uabs(int j);
unsigned long ulabs(long j);
unsigned long long ullabs(long long j);
#include &lt;inttypes.h&gt;
intmax_t imaxabs(intmax_t j);
uintmax_t umaxabs(intmax_t j);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>llabs():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><p>uabs(), ulabs(), ullabs(), umaxabs():</p><pre><code>    _ISOC2Y_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions compute the absolute value of the argument <i>j</i> of the appropriate integer type for the function.</p> <h2>RETURN VALUE</h2>
<p>Returns the absolute value of the integer argument, of the appropriate integer type for the function.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>abs (), labs (), llabs (), imaxabs (), uabs (), ulabs (), ullabs (), umaxabs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>abs</b>()</dt> 
 
<dt><b>labs</b>()</dt> 
 
<dt><b>llabs</b>()</dt> 
 
<dt><b>imaxabs</b>()</dt> 
<dd>C23, POSIX.1-2024</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>abs</b>()</dt> 
<dd>C89, POSIX.1-1996, SVr4, 4.3BSD.</dd> 
<dt><b>labs</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>llabs</b>()</dt> 
<dd>C99, POSIX.1-2001; glibc 2.0.</dd> 
<dt><b>imaxabs</b>()</dt> 
<dd>C99, POSIX.1-2001; glibc 2.1.1.</dd> 
<dt><b>uabs</b>()</dt> 
 
<dt><b>ulabs</b>()</dt> 
 
<dt><b>ullabs</b>()</dt> 
<dd>C2y; glibc 2.42.</dd> 
<dt><b>umaxabs</b>()</dt> 
<dd>C2y; glibc 2.43.</dd>
</dl> <h2>BUGS</h2>
<p>For <b>abs</b>(), <b>labs</b>(), <b>llabs</b>(), and <b>imaxabs</b>(), trying to take the absolute value of the most negative integer is not defined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), <b><a href="/docs/linux/man/3-fabs/">fabs</a></b>(3), <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3)</p>
