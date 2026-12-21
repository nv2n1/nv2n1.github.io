---
title: "tanf(3)"
name: "tanf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tanf/"
description: "tan, tanf, tanl – tangent function"
---

<p>tan, tanf, tanl – tangent function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double tan(double x);
float tanf(float x);
long double tanl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tanf(), tanl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the tangent of <i>x</i>, where <i>x</i> is given in radians.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the tangent of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity or negative infinity, a domain error occurs, and a NaN is returned.</p>
<p>If the correct result would overflow, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the mathematically correct sign.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is an infinity</dt> 
<dd><i>errno</i> is set to <b>EDOM</b> (but see BUGS). An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Range error: result overflow</dt> 
<dd>An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tan (), tanf (), tanl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>BUGS</h2>
<p>Before glibc 2.10, the glibc implementation did not set <i>errno</i> to <b>EDOM</b> when a domain error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acos/">acos</a></b>(3), <b><a href="/docs/linux/man/3-asin/">asin</a></b>(3), <b><a href="/docs/linux/man/3-atan/">atan</a></b>(3), <b><a href="/docs/linux/man/3-atan2/">atan2</a></b>(3), <b><a href="/docs/linux/man/3-cos/">cos</a></b>(3), <b><a href="/docs/linux/man/3-ctan/">ctan</a></b>(3), <b><a href="/docs/linux/man/3-sin/">sin</a></b>(3)</p>
