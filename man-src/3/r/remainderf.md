---
title: "remainderf(3)"
name: "remainderf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remainderf/"
description: "drem, dremf, dreml, remainder, remainderf, remainderl – floating-point remainder function"
---

<p>drem, dremf, dreml, remainder, remainderf, remainderl – floating-point remainder function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double remainder(double x, double y);
float remainderf(float x, float y);
long double remainderl(long double x, long double y);
/* Obsolete synonyms */
[[deprecated]] double drem(double x, double y);
[[deprecated]] float dremf(float x, float y);
[[deprecated]] long double dreml(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>remainder():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>remainderf(), remainderl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>drem(), dremf(), dreml():</p><pre><code>    /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions compute the remainder of dividing <i>x</i> by <i>y</i>. The return value is <i>x-n*y</i>, where <i>n</i> is the value <i>x / y</i>, rounded to the nearest integer. If the absolute value of <i>x-n*y</i> is 0.5, <i>n</i> is chosen to be even.</p>
<p>These functions are unaffected by the current rounding mode (see <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)).</p>
<p>The <b>drem</b>() function does precisely the same thing.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the floating-point remainder, <i>x-n*y</i>. If the return value is 0, it has the sign of <i>x</i>.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is an infinity, and <i>y</i> is not a NaN, a domain error occurs, and a NaN is returned.</p>
<p>If <i>y</i> is zero, and <i>x</i> is not a NaN, a domain error occurs, and a NaN is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is an infinity and <i>y</i> is not a NaN</dt> 
<dd><i>errno</i> is set to <b>EDOM</b> (but see BUGS). An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
<dd>These functions do not set <i>errno</i> for this case.</dd></dl>
<dl> 
<dt>Domain error: <i>y</i> is zero</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>drem (), dremf (), dreml (), remainder (), remainderf (), remainderl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>remainder</b>()</dt> 
 
<dt><b>remainderf</b>()</dt> 
 
<dt><b>remainderl</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>drem</b>()</dt> 
 
<dt><b>dremf</b>()</dt> 
 
<dt><b>dreml</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>remainder</b>()</dt> 
 
<dt><b>remainderf</b>()</dt> 
 
<dt><b>remainderl</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd> 
<dt><b>drem</b>()</dt> 
<dd>4.3BSD.</dd> 
<dt><b>dremf</b>()</dt> 
 
<dt><b>dreml</b>()</dt> 
<dd>Tru64, glibc2.</dd>
</dl> <h2>BUGS</h2>
<p>Before glibc 2.15, the call</p>

<pre>remainder(nan(&quot;&quot;), 0);
</pre><p>returned a NaN, as expected, but wrongly caused a domain error. Since glibc 2.15, a silent NaN (i.e., no domain error) is returned.</p>
<p>Before glibc 2.15, <i>errno</i> was not set to <b>EDOM</b> for the domain error that occurs when <i>x</i> is an infinity and <i>y</i> is not a NaN.</p> <h2>EXAMPLES</h2>
<p>The call &quot;remainder(29.0, 3.0)&quot; returns -1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-div/">div</a></b>(3), <b><a href="/docs/linux/man/3-fmod/">fmod</a></b>(3), <b><a href="/docs/linux/man/3-remquo/">remquo</a></b>(3)</p>
