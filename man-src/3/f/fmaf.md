---

title: "fmaf(3)"
name: "fmaf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmaf/"
description: "fma, fmaf, fmal – floating-point multiply and add"
---

<p>fma, fmaf, fmal – floating-point multiply and add</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double fma(double x, double y, double z);
float fmaf(float x, float y, float z);
long double fmal(long double x, long double y, long double z);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fma(), fmaf(), fmal():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions compute <i>x</i> * <i>y</i> + <i>z</i>. The result is rounded as one ternary operation according to the current rounding mode (see <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)).</p> <h2>RETURN VALUE</h2>
<p>These functions return the value of <i>x</i> * <i>y</i> + <i>z</i>, rounded as one ternary operation.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> times <i>y</i> is an exact infinity, and <i>z</i> is an infinity with the opposite sign, a domain error occurs, and a NaN is returned.</p>
<p>If one of <i>x</i> or <i>y</i> is an infinity, the other is 0, and <i>z</i> is not a NaN, a domain error occurs, and a NaN is returned.</p>
<p>If one of <i>x</i> or <i>y</i> is an infinity, and the other is 0, and <i>z</i> is a NaN, a domain error occurs, and a NaN is returned.</p>
<p>If <i>x</i> times <i>y</i> is not an infinity times zero (or vice versa), and <i>z</i> is a NaN, a NaN is returned.</p>
<p>If the result overflows, a range error occurs, and an infinity with the correct sign is returned.</p>
<p>If the result underflows, a range error occurs, and a signed 0 is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x * y + z</i> or <i>x * y</i> is invalid.</dt> 
<dd>An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Range error: result overflow</dt> 
<dd>An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error: result underflow</dt> 
<dd>An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl>
<p>These functions do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fma (), fmaf (), fmal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3), <b><a href="/docs/linux/man/3-remquo/">remquo</a></b>(3)</p>
