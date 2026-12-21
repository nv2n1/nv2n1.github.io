---
title: "nexttowardf(3)"
name: "nexttowardf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nexttowardf/"
description: "nextafter, nextafterf, nextafterl, nexttoward, nexttowardf, nexttowardl – floating-point number manipulation"
---

<p>nextafter, nextafterf, nextafterl, nexttoward, nexttowardf, nexttowardl – floating-point number manipulation</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double nextafter(double x, double y);
float nextafterf(float x, float y);
long double nextafterl(long double x, long double y);
double nexttoward(double x, long double y);
float nexttowardf(float x, long double y);
long double nexttowardl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nextafter():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>nextafterf(), nextafterl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>nexttoward(), nexttowardf(), nexttowardl():</p><pre><code>    _XOPEN_SOURCE &gt;= 600 || _ISOC99_SOURCE
        || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nextafter</b>(), <b>nextafterf</b>(), and <b>nextafterl</b>() functions return the next representable floating-point value following <i>x</i> in the direction of <i>y</i>. If <i>y</i> is less than <i>x</i>, these functions will return the largest representable number less than <i>x</i>.</p>
<p>If <i>x</i> equals <i>y</i>, the functions return <i>y</i>.</p>
<p>The <b>nexttoward</b>(), <b>nexttowardf</b>(), and <b>nexttowardl</b>() functions do the same as the corresponding <b>nextafter</b>() functions, except that they have a <i>long double</i> second argument.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the next representable floating-point value after <i>x</i> in the direction of <i>y</i>.</p>
<p>If <i>x</i> equals <i>y</i>, then <i>y</i> (cast to the same type as <i>x</i>) is returned.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is finite, and the result would overflow, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the correct mathematical sign.</p>
<p>If <i>x</i> is not equal to <i>y</i>, and the correct function result would be subnormal, zero, or underflow, a range error occurs, and either the correct value (if it can be represented), or 0.0, is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error: result is subnormal or underflows</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nextafter (), nextafterf (), nextafterl (), nexttoward (), nexttowardf (), nexttowardl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p>
<p>This function is defined in IEC 559 (and the appendix with recommended functions in IEEE 754/IEEE 854).</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>BUGS</h2>
<p>In glibc 2.5 and earlier, these functions do not raise an underflow floating-point (<b>FE_UNDERFLOW</b>) exception when an underflow occurs.</p>
<p>Before glibc 2.23 these functions did not set <i>errno</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nearbyint/">nearbyint</a></b>(3)</p>
