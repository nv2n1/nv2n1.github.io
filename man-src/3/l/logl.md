---

title: "logl(3)"
name: "logl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-logl/"
description: "log, logf, logl – natural logarithmic function"
---

<p>log, logf, logl – natural logarithmic function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double log(double x);
float logf(float x);
long double logl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>logf(), logl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the natural logarithm of <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the natural logarithm of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is 1, the result is +0.</p>
<p>If <i>x</i> is positive infinity, positive infinity is returned.</p>
<p>If <i>x</i> is zero, then a pole error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively.</p>
<p>If <i>x</i> is negative (including negative infinity), then a domain error occurs, and a NaN (not a number) is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is negative</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Pole error: <i>x</i> is zero</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>log (), logf (), logl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>BUGS</h2>
<p>In glibc 2.5 and earlier, taking the <b>log</b>() of a NaN produces a bogus invalid floating-point (<b>FE_INVALID</b>) exception.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbrt/">cbrt</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-log10/">log10</a></b>(3), <b><a href="/docs/linux/man/3-log1p/">log1p</a></b>(3), <b><a href="/docs/linux/man/3-log2/">log2</a></b>(3), <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)</p>
