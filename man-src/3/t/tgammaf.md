---
title: "tgammaf(3)"
name: "tgammaf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgammaf/"
description: "tgamma, tgammaf, tgammal – true gamma function"
---

<p>tgamma, tgammaf, tgammal – true gamma function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double tgamma(double x);
float tgammaf(float x);
long double tgammal(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tgamma(), tgammaf(), tgammal():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the Gamma function of <i>x</i>.</p>
<p>The Gamma function is defined by</p>

<p>Gamma(x) = integral from 0 to infinity of t^(x-1) e^-t dt</p>
<p>It is defined for every real number except for nonpositive integers. For nonnegative integral <i>m</i> one has</p>

<p>Gamma(m+1) = m!</p>
<p>and, more generally, for all <i>x</i>:</p>

<p>Gamma(x+1) = x * Gamma(x)</p>
<p>Furthermore, the following is valid for all values of <i>x</i> outside the poles:</p>

<p>Gamma(x) * Gamma(1 - x) = PI / sin(PI * x)</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return Gamma(x).</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity, positive infinity is returned.</p>
<p>If <i>x</i> is a negative integer, or is negative infinity, a domain error occurs, and a NaN is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the correct mathematical sign.</p>
<p>If the result underflows, a range error occurs, and the functions return 0, with the correct mathematical sign.</p>
<p>If <i>x</i> is -0 or +0, a pole error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the same sign as the 0.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is a negative integer, or negative infinity</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised (but see BUGS).</dd> 
<dt>Pole error: <i>x</i> is +0 or -0</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl>
<p>glibc also gives the following error which is not specified in C99 or POSIX.1-2001.</p>
<dl> 
<dt>Range error: result underflow</dt> 
<dd>An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised, and <i>errno</i> is set to <b>ERANGE</b>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tgamma (), tgammaf (), tgammal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>This function had to be called &quot;true gamma function&quot; since there is already a function <b><a href="/docs/linux/man/3-gamma/">gamma</a></b>(3) that returns something else (see <b><a href="/docs/linux/man/3-gamma/">gamma</a></b>(3) for details).</p> <h2>BUGS</h2>
<p>Before glibc 2.18, the glibc implementation of these functions did not set <i>errno</i> to <b>EDOM</b> when <i>x</i> is negative infinity.</p>
<p>Before glibc 2.19, the glibc implementation of these functions did not set <i>errno</i> to <b>ERANGE</b> on an underflow range error.</p>
<p>In glibc versions 2.3.3 and earlier, an argument of +0 or -0 incorrectly produced a domain error (<i>errno</i> set to <b>EDOM</b> and an <b>FE_INVALID</b> exception raised), rather than a pole error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gamma/">gamma</a></b>(3), <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3)</p>
