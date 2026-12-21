---

title: "ldexpl(3)"
name: "ldexpl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldexpl/"
description: "ldexp, ldexpf, ldexpl – multiply floating-point number by integral power of 2"
---

<p>ldexp, ldexpf, ldexpl – multiply floating-point number by integral power of 2</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double ldexp(double x, int e);
float ldexpf(float x, int e);
long double ldexpl(long double x, int e);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ldexpf(), ldexpl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the result of multiplying the floating-point number <i>x</i> by 2 raised to the power <i>e</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return <i>x * (2^e)</i>.</p>
<p>If <i>e</i> is zero, then <i>x</i> is returned.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), positive infinity (negative infinity) is returned.</p>
<p>If the result underflows, a range error occurs, and zero is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with a sign the same as <i>x</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error, overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error, underflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ldexp (), ldexpf (), ldexpl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-frexp/">frexp</a></b>(3), <b><a href="/docs/linux/man/3-modf/">modf</a></b>(3), <b><a href="/docs/linux/man/3-scalbln/">scalbln</a></b>(3)</p>
