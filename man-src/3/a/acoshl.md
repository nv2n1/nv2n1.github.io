---

title: "acoshl(3)"
name: "acoshl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acoshl/"
description: "acosh, acoshf, acoshl – inverse hyperbolic cosine function"
---

<p>acosh, acoshf, acoshl – inverse hyperbolic cosine function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double acosh(double x);
float acoshf(float x);
long double acoshl(long double x);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>acosh():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>acoshf(), acoshl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the inverse hyperbolic cosine of <i>x</i>; that is the value whose hyperbolic cosine is <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the inverse hyperbolic cosine of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +1, +0 is returned.</p>
<p>If <i>x</i> is positive infinity, positive infinity is returned.</p>
<p>If <i>x</i> is less than 1, a domain error occurs, and the functions return a NaN.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is less than 1</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>acosh (), acoshf (), acoshl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asinh/">asinh</a></b>(3), <b><a href="/docs/linux/man/3-atanh/">atanh</a></b>(3), <b><a href="/docs/linux/man/3-cacosh/">cacosh</a></b>(3), <b><a href="/docs/linux/man/3-cosh/">cosh</a></b>(3), <b><a href="/docs/linux/man/3-sinh/">sinh</a></b>(3), <b><a href="/docs/linux/man/3-tanh/">tanh</a></b>(3)</p>
