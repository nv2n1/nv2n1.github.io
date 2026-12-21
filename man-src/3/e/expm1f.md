---

title: "expm1f(3)"
name: "expm1f"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expm1f/"
description: "expm1, expm1f, expm1l – exponential minus 1"
---

<p>expm1, expm1f, expm1l – exponential minus 1</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double expm1(double x);
float expm1f(float x);
long double expm1l(long double x);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>expm1():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>expm1f(), expm1l():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a value equivalent to</p>

<pre>    exp(x) - 1</pre>
<p>The result is computed in a way that is accurate even if the value of <i>x</i> is near zero—a case where <i>exp(x) - 1</i> would be inaccurate due to subtraction of two numbers that are nearly equal.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return <i>exp(x) - 1</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If <i>x</i> is positive infinity, positive infinity is returned.</p>
<p>If <i>x</i> is negative infinity, -1 is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error, overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> (but see BUGS). An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>expm1 (), expm1f (), expm1l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001. BSD.</p> <h2>BUGS</h2>
<p>Before glibc 2.17, on certain architectures (e.g., x86, but not x86_64) <b>expm1</b>() raised a bogus underflow floating-point exception for some large negative <i>x</i> values (where the function result approaches -1).</p>
<p>Before approximately glibc 2.11, <b>expm1</b>() raised a bogus invalid floating-point exception in addition to the expected overflow exception, and returned a NaN instead of positive infinity, for some large positive <i>x</i> values.</p>
<p>Before glibc 2.11, the glibc implementation did not set <i>errno</i> to <b>ERANGE</b> when a range error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exp/">exp</a></b>(3), <b><a href="/docs/linux/man/3-log/">log</a></b>(3), <b><a href="/docs/linux/man/3-log1p/">log1p</a></b>(3)</p>
