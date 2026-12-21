---

title: "coshl(3)"
name: "coshl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coshl/"
description: "cosh, coshf, coshl – hyperbolic cosine function"
---

<p>cosh, coshf, coshl – hyperbolic cosine function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double cosh(double x);
float coshf(float x);
long double coshl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>coshf(), coshl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the hyperbolic cosine of <i>x</i>, which is defined mathematically as:</p>

<pre>cosh(x) = (exp(x) + exp(-x)) / 2
</pre><h2>RETURN VALUE</h2>
<p>On success, these functions return the hyperbolic cosine of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 or -0, 1 is returned.</p>
<p>If <i>x</i> is positive infinity or negative infinity, positive infinity is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return +<b>HUGE_VAL</b>, +<b>HUGE_VALF</b>, or +<b>HUGE_VALL</b>, respectively.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cosh (), coshf (), coshl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD.</p> <h2>BUGS</h2>
<p>In glibc 2.3.4 and earlier, an overflow floating-point (<b>FE_OVERFLOW</b>) exception is not raised when an overflow occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acosh/">acosh</a></b>(3), <b><a href="/docs/linux/man/3-asinh/">asinh</a></b>(3), <b><a href="/docs/linux/man/3-atanh/">atanh</a></b>(3), <b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-sinh/">sinh</a></b>(3), <b><a href="/docs/linux/man/3-tanh/">tanh</a></b>(3)</p>
