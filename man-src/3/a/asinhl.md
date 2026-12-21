---

title: "asinhl(3)"
name: "asinhl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asinhl/"
description: "asinh, asinhf, asinhl – inverse hyperbolic sine function"
---

<p>asinh, asinhf, asinhl – inverse hyperbolic sine function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double asinh(double x);
float asinhf(float x);
long double asinhl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>asinh():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>asinhf(), asinhl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the inverse hyperbolic sine of <i>x</i>; that is the value whose hyperbolic sine is <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the inverse hyperbolic sine of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), positive infinity (negative infinity) is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>asinh (), asinhf (), asinhl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acosh/">acosh</a></b>(3), <b><a href="/docs/linux/man/3-atanh/">atanh</a></b>(3), <b><a href="/docs/linux/man/3-casinh/">casinh</a></b>(3), <b><a href="/docs/linux/man/3-cosh/">cosh</a></b>(3), <b><a href="/docs/linux/man/3-sinh/">sinh</a></b>(3), <b><a href="/docs/linux/man/3-tanh/">tanh</a></b>(3)</p>
