---

title: "logbl(3)"
name: "logbl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-logbl/"
description: "logb, logbf, logbl – get exponent of a floating-point value"
---

<p>logb, logbf, logbl – get exponent of a floating-point value</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double logb(double x);
float logbf(float x);
long double logbl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>logb():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>logbf(), logbl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions extract the exponent from the internal floating-point representation of <i>x</i> and return it as a floating-point value. The integer constant <b>FLT_RADIX</b>, defined in <i>&lt;float.h&gt;</i>, indicates the radix used for the system's floating-point representation. If <b>FLT_RADIX</b> is 2, <b>logb(</b><i>x</i><b>)</b> is similar to <b>floor(log2(fabs(</b><i>x</i><b>))),</b> except that the latter may give an incorrect integer due to intermediate rounding.</p>
<p>If <i>x</i> is subnormal, <b>logb</b>() returns the exponent <i>x</i> would have if it were normalized.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the exponent of <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is zero, then a pole error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively.</p>
<p>If <i>x</i> is negative infinity or positive infinity, then positive infinity is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Pole error: <i>x</i> is 0</dt> 
<dd>A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd>
</dl>
<p>These functions do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>logb (), logbf (), logbl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<dl> 
<dt><b>logb</b>()</dt> 
<dd>4.3BSD (see IEEE.3 in the 4.3BSD manual).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ilogb/">ilogb</a></b>(3), <b><a href="/docs/linux/man/3-log/">log</a></b>(3)</p>
