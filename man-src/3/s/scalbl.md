---
title: "scalbl(3)"
name: "scalbl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalbl/"
description: "scalb, scalbf, scalbl – scale by an integer power of radix (OBSOLETE)"
---

<p>scalb, scalbf, scalbl – scale by an integer power of radix (OBSOLETE)</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
[[deprecated]] double scalb(double x, double e);
[[deprecated]] float scalbf(float x, float e);
[[deprecated]] long double scalbl(long double x, long double e);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>scalb():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>scalbf(), scalbl():</p><pre><code>    _XOPEN_SOURCE &gt;= 600
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions multiply their first argument <i>x</i> by <b>FLT_RADIX</b> (probably 2) to the power of <i>e</i>, that is:</p>

<pre>    x * FLT_RADIX ** e</pre>
<p>The definition of <b>FLT_RADIX</b> can be obtained by including <i>&lt;float.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return <i>x</i> * <b>FLT_RADIX</b> ** <i>e</i>.</p>
<p>If <i>x</i> or <i>e</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), and <i>e</i> is not negative infinity, positive infinity (negative infinity) is returned.</p>
<p>If <i>x</i> is +0 (-0), and <i>e</i> is not positive infinity, +0 (-0) is returned.</p>
<p>If <i>x</i> is zero, and <i>e</i> is positive infinity, a domain error occurs, and a NaN is returned.</p>
<p>If <i>x</i> is an infinity, and <i>e</i> is negative infinity, a domain error occurs, and a NaN is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with a sign the same as <i>x</i>.</p>
<p>If the result underflows, a range error occurs, and the functions return zero, with a sign the same as <i>x</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is 0, and <i>e</i> is positive infinity, or <i>x</i> is positive infinity and <i>e</i> is negative infinity and the other argument is not a NaN</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Range error, overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error, underflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>scalb (), scalbf (), scalbl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>scalb</b>()</dt> 
<dd>4.3BSD. Obsolescent in POSIX.1-2001; Removed in POSIX.1-2008, recommending the use of <b><a href="/docs/linux/man/3-scalbln/">scalbln</a></b>(3), <b><a href="/docs/linux/man/3-scalblnf/">scalblnf</a></b>(3), or <b><a href="/docs/linux/man/3-scalblnl/">scalblnl</a></b>(3) instead.</dd>
</dl> <h2>BUGS</h2>
<p>Before glibc 2.20, these functions did not set <i>errno</i> for domain and range errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldexp/">ldexp</a></b>(3), <b><a href="/docs/linux/man/3-scalbln/">scalbln</a></b>(3)</p>
