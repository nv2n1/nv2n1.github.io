---

title: "ilogbf(3)"
name: "ilogbf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilogbf/"
description: "ilogb, ilogbf, ilogbl – get integer exponent of a floating-point value"
---

<p>ilogb, ilogbf, ilogbl – get integer exponent of a floating-point value</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
int ilogb(double x);
int ilogbf(float x);
int ilogbl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ilogb():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>ilogbf(), ilogbl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the exponent part of their argument as a signed integer. When no error occurs, these functions are equivalent to the corresponding <b><a href="/docs/linux/man/3-logb/">logb</a></b>(3) functions, cast to <i>int</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the exponent of <i>x</i>, as a signed integer.</p>
<p>If <i>x</i> is zero, then a domain error occurs, and the functions return <b>FP_ILOGB0</b>.</p>
<p>If <i>x</i> is a NaN, then a domain error occurs, and the functions return <b>FP_ILOGBNAN</b>.</p>
<p>If <i>x</i> is negative infinity or positive infinity, then a domain error occurs, and the functions return <b>INT_MAX</b>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is 0 or a NaN</dt> 
<dd>An invalid floating-point exception (<b>FE_INVALID</b>) is raised, and <i>errno</i> is set to <b>EDOM</b> (but see BUGS).</dd> 
<dt>Domain error: <i>x</i> is an infinity</dt> 
<dd>An invalid floating-point exception (<b>FE_INVALID</b>) is raised, and <i>errno</i> is set to <b>EDOM</b> (but see BUGS).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ilogb (), ilogbf (), ilogbl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>BUGS</h2>
<p>Before glibc 2.16, the following bugs existed in the glibc implementation of these functions:</p>
<dl> 
<dt>•</dt> 
<dd>The domain error case where <i>x</i> is 0 or a NaN did not cause <i>errno</i> to be set or (on some architectures) raise a floating-point exception.</dd> 
<dt>•</dt> 
<dd>The domain error case where <i>x</i> is an infinity did not cause <i>errno</i> to be set or raise a floating-point exception.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-log/">log</a></b>(3), <b><a href="/docs/linux/man/3-logb/">logb</a></b>(3), <b><a href="/docs/linux/man/3-significand/">significand</a></b>(3)</p>
