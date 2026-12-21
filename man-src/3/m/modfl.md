---
title: "modfl(3)"
name: "modfl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modfl/"
description: "modf, modff, modfl – extract signed integral and fractional values from floating-point number"
---

<p>modf, modff, modfl – extract signed integral and fractional values from floating-point number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double modf(double x, double *iptr);
float modff(float x, float *iptr);
long double modfl(long double x, long double *iptr);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>modff(), modfl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions break the argument <i>x</i> into an integral part and a fractional part, each of which has the same sign as <i>x</i>. The integral part is stored in the location pointed to by <i>iptr</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return the fractional part of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned, and <i>*iptr</i> is set to a NaN.</p>
<p>If <i>x</i> is positive infinity (negative infinity), +0 (-0) is returned, and <i>*iptr</i> is set to positive infinity (negative infinity).</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>modf (), modff (), modfl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-frexp/">frexp</a></b>(3), <b><a href="/docs/linux/man/3-ldexp/">ldexp</a></b>(3)</p>
