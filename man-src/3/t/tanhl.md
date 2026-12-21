---
title: "tanhl(3)"
name: "tanhl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tanhl/"
description: "tanh, tanhf, tanhl – hyperbolic tangent function"
---

<p>tanh, tanhf, tanhl – hyperbolic tangent function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double tanh(double x);
float tanhf(float x);
long double tanhl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tanhf(), tanhl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the hyperbolic tangent of <i>x</i>, which is defined mathematically as:</p>

<pre>    tanh(x) = sinh(x) / cosh(x)</pre> <h2>RETURN VALUE</h2>
<p>On success, these functions return the hyperbolic tangent of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), +1 (-1) is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tanh (), tanhf (), tanhl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acosh/">acosh</a></b>(3), <b><a href="/docs/linux/man/3-asinh/">asinh</a></b>(3), <b><a href="/docs/linux/man/3-atanh/">atanh</a></b>(3), <b><a href="/docs/linux/man/3-cosh/">cosh</a></b>(3), <b><a href="/docs/linux/man/3-ctanh/">ctanh</a></b>(3), <b><a href="/docs/linux/man/3-sinh/">sinh</a></b>(3)</p>
