---
title: "y1f(3)"
name: "y1f"
section: "3"
letter: "y"
url: "/docs/linux/man/3-y1f/"
description: "y0, y0f, y0l, y1, y1f, y1l, yn, ynf, ynl – Bessel functions of the second kind"
---

<p>y0, y0f, y0l, y1, y1f, y1l, yn, ynf, ynl – Bessel functions of the second kind</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double y0(double x);
double y1(double x);
double yn(int n, double x);
float y0f(float x);
float y1f(float x);
float ynf(int n, float x);
long double y0l(long double x);
long double y1l(long double x);
long double ynl(int n, long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>y0(), y1(), yn():</p><pre><code>    _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>y0f(), y0l(), y1f(), y1l(), ynf(), ynl():</p><pre><code>    _XOPEN_SOURCE &gt;= 600
        || (_ISOC99_SOURCE &amp;&amp; _XOPEN_SOURCE)
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>y0</b>() and <b>y1</b>() functions return Bessel functions of <i>x</i> of the second kind of orders 0 and 1, respectively. The <b>yn</b>() function returns the Bessel function of <i>x</i> of the second kind of order <i>n</i>.</p>
<p>The value of <i>x</i> must be positive.</p>
<p>The <b>y0f</b>(), <b>y1f</b>(), and <b>ynf</b>() functions are versions that take and return <i>float</i> values. The <b>y0l</b>(), <b>y1l</b>(), and <b>ynl</b>() functions are versions that take and return <i>long double</i> values.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the appropriate Bessel value of the second kind for <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is negative, a domain error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively. (POSIX.1-2001 also allows a NaN return for this case.)</p>
<p>If <i>x</i> is 0.0, a pole error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively.</p>
<p>If the result underflows, a range error occurs, and the functions return 0.0</p>
<p>If the result overflows, a range error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively. (POSIX.1-2001 also allows a 0.0 return for this case.)</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is negative</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Pole error: <i>x</i> is 0.0</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> and an <b>FE_DIVBYZERO</b> exception is raised (but see BUGS).</dd> 
<dt>Range error: result underflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. No <b>FE_UNDERFLOW</b> exception is returned by <b><a href="/docs/linux/man/3-fetestexcept/">fetestexcept</a></b>(3) for this case.</dd> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> (but see BUGS). An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>y0 (), y0f (), y0l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>y1 (), y1f (), y1l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>yn (), ynf (), ynl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>y0</b>()</dt> 
 
<dt><b>y1</b>()</dt> 
 
<dt><b>yn</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt>Others:</dt> 
<dd>BSD.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>y0</b>()</dt> 
 
<dt><b>y1</b>()</dt> 
 
<dt><b>yn</b>()</dt> 
<dd>SVr4, 4.3BSD, POSIX.1-2001.</dd> 
<dt>Others:</dt> 
<dd>BSD.</dd>
</dl> <h2>BUGS</h2>
<p>Before glibc 2.19, these functions misdiagnosed pole errors: <i>errno</i> was set to <b>EDOM</b>, instead of <b>ERANGE</b> and no <b>FE_DIVBYZERO</b> exception was raised.</p>
<p>Before glibc 2.17, did not set <i>errno</i> for &quot;range error: result underflow&quot;.</p>
<p>In glibc 2.3.2 and earlier, these functions do not raise an invalid floating-point exception (<b>FE_INVALID</b>) when a domain error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-j0/">j0</a></b>(3)</p>
