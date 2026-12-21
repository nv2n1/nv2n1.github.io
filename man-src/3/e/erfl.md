---

title: "erfl(3)"
name: "erfl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-erfl/"
description: "erf, erff, erfl – error function"
---

<p>erf, erff, erfl – error function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double erf(double x);
float erff(float x);
long double erfl(long double x);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>erf():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L || _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>erff(), erfl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the error function of <i>x</i>, defined as</p>

<pre>erf(x) = 2/sqrt(pi) * integral from 0 to x of exp(-t*t) dt
</pre><h2>RETURN VALUE</h2>
<p>On success, these functions return the value of the error function of <i>x</i>, a value in the range [-1, 1].</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), +1 (-1) is returned.</p>
<p>If <i>x</i> is subnormal, a range error occurs, and the return value is 2*x/sqrt(pi).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result underflow (<i>x</i> is subnormal)</dt> 
<dd>An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl>
<p>These functions do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>erf (), erff (), erfl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cerf/">cerf</a></b>(3), <b><a href="/docs/linux/man/3-erfc/">erfc</a></b>(3), <b><a href="/docs/linux/man/3-exp/">exp</a></b>(3)</p>
