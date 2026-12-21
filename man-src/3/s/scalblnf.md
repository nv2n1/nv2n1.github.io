---
title: "scalblnf(3)"
name: "scalblnf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalblnf/"
description: "scalbn, scalbnf, scalbnl, scalbln, scalblnf, scalblnl – scale by an integer power of radix"
---

<p>scalbn, scalbnf, scalbnl, scalbln, scalblnf, scalblnl – scale by an integer power of radix</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double scalbln(double x, long e);
float scalblnf(float x, long e);
long double scalblnl(long double x, long e);
double scalbn(double x, int e);
float scalbnf(float x, int e);
long double scalbnl(long double x, int e);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>scalbln(), scalblnf(), scalblnl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE</code></pre><p>scalbn(), scalbnf(), scalbnl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions multiply their first argument <i>x</i> by <b>FLT_RADIX</b> (probably 2) to the power of <i>e</i>, that is:</p>

<pre>    x * FLT_RADIX ** e</pre>
<p>The definition of <b>FLT_RADIX</b> can be obtained by including <i>&lt;float.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return <i>x</i> * <b>FLT_RADIX</b> ** <i>e</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), positive infinity (negative infinity) is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with a sign the same as <i>x</i>.</p>
<p>If the result underflows, a range error occurs, and the functions return zero, with a sign the same as <i>x</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error, overflow</dt> 
<dd>An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error, underflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>scalbn (), scalbnf (), scalbnl (), scalbln (), scalblnf (), scalblnl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>HISTORY</h2>
<p>These functions differ from the obsolete functions described in <b><a href="/docs/linux/man/3-scalb/">scalb</a></b>(3) in the type of their second argument. The functions described on this page have a second argument of an integral type, while those in <b><a href="/docs/linux/man/3-scalb/">scalb</a></b>(3) have a second argument of type <i>double</i>.</p> <h2>NOTES</h2>
<p>If <b>FLT_RADIX</b> equals 2 (which is usual), then <b>scalbn</b>() is equivalent to <b><a href="/docs/linux/man/3-ldexp/">ldexp</a></b>(3).</p> <h2>BUGS</h2>
<p>Before glibc 2.20, these functions did not set <i>errno</i> for range errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldexp/">ldexp</a></b>(3), <b><a href="/docs/linux/man/3-scalb/">scalb</a></b>(3)</p>
