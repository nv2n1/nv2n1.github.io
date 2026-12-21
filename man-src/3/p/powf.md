---
title: "powf(3)"
name: "powf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-powf/"
description: "pow, powf, powl – power functions"
---

<p>pow, powf, powl – power functions</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double pow(double x, double y);
float powf(float x, float y);
long double powl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>powf(), powl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the value of <i>x</i> raised to the power of <i>y</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the value of <i>x</i> to the power of <i>y</i>.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the mathematically correct sign.</p>
<p>If result underflows, and is not representable, a range error occurs, and 0.0 with the appropriate sign is returned.</p>
<p>If <i>x</i> is +0 or -0, and <i>y</i> is an odd integer less than 0, a pole error occurs and <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, is returned, with the same sign as <i>x</i>.</p>
<p>If <i>x</i> is +0 or -0, and <i>y</i> is less than 0 and not an odd integer, a pole error occurs and +<b>HUGE_VAL</b>, +<b>HUGE_VALF</b>, or +<b>HUGE_VALL</b>, is returned.</p>
<p>If <i>x</i> is +0 (-0), and <i>y</i> is an odd integer greater than 0, the result is +0 (-0).</p>
<p>If <i>x</i> is 0, and <i>y</i> greater than 0 and not an odd integer, the result is +0.</p>
<p>If <i>x</i> is -1, and <i>y</i> is positive infinity or negative infinity, the result is 1.0.</p>
<p>If <i>x</i> is +1, the result is 1.0 (even if <i>y</i> is a NaN).</p>
<p>If <i>y</i> is 0, the result is 1.0 (even if <i>x</i> is a NaN).</p>
<p>If <i>x</i> is a finite value less than 0, and <i>y</i> is a finite noninteger, a domain error occurs, and a NaN is returned.</p>
<p>If the absolute value of <i>x</i> is less than 1, and <i>y</i> is negative infinity, the result is positive infinity.</p>
<p>If the absolute value of <i>x</i> is greater than 1, and <i>y</i> is negative infinity, the result is +0.</p>
<p>If the absolute value of <i>x</i> is less than 1, and <i>y</i> is positive infinity, the result is +0.</p>
<p>If the absolute value of <i>x</i> is greater than 1, and <i>y</i> is positive infinity, the result is positive infinity.</p>
<p>If <i>x</i> is negative infinity, and <i>y</i> is an odd integer less than 0, the result is -0.</p>
<p>If <i>x</i> is negative infinity, and <i>y</i> less than 0 and not an odd integer, the result is +0.</p>
<p>If <i>x</i> is negative infinity, and <i>y</i> is an odd integer greater than 0, the result is negative infinity.</p>
<p>If <i>x</i> is negative infinity, and <i>y</i> greater than 0 and not an odd integer, the result is positive infinity.</p>
<p>If <i>x</i> is positive infinity, and <i>y</i> less than 0, the result is +0.</p>
<p>If <i>x</i> is positive infinity, and <i>y</i> greater than 0, the result is positive infinity.</p>
<p>Except as specified above, if <i>x</i> or <i>y</i> is a NaN, the result is a NaN.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is negative, and <i>y</i> is a finite noninteger</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Pole error: <i>x</i> is zero, and <i>y</i> is negative</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> (but see BUGS). A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd> 
<dt>Range error: the result overflows</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error: the result underflows</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pow (), powf (), powl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>BUGS</h2> <h3>Historical bugs (now fixed)</h3>
<p>Before glibc 2.28, on some architectures (e.g., x86-64) <b>pow</b>() may be more than 10,000 times slower for some inputs than for other nearby inputs. This affects only <b>pow</b>(), and not <b>powf</b>() nor <b>powl</b>(). This problem was fixed in glibc 2.28.</p>
<p>A number of bugs in the glibc implementation of <b>pow</b>() were fixed in glibc 2.16.</p>
<p>In glibc 2.9 and earlier, when a pole error occurs, <i>errno</i> is set to <b>EDOM</b> instead of the POSIX-mandated <b>ERANGE</b>. Since glibc 2.10, glibc does the right thing.</p>
<p>In glibc 2.3.2 and earlier, when an overflow or underflow error occurs, glibc's <b>pow</b>() generates a bogus invalid floating-point exception (<b>FE_INVALID</b>) in addition to the overflow or underflow exception.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbrt/">cbrt</a></b>(3), <b><a href="/docs/linux/man/3-cpow/">cpow</a></b>(3), <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)</p>
