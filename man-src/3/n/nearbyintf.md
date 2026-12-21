---
title: "nearbyintf(3)"
name: "nearbyintf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nearbyintf/"
description: "nearbyint, nearbyintf, nearbyintl, rint, rintf, rintl – round to nearest integer"
---

<p>nearbyint, nearbyintf, nearbyintl, rint, rintf, rintl – round to nearest integer</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double nearbyint(double x);
float nearbyintf(float x);
long double nearbyintl(long double x);
double rint(double x);
float rintf(float x);
long double rintl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nearbyint(), nearbyintf(), nearbyintl():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L || _ISOC99_SOURCE</code></pre><p>rint():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>rintf(), rintl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nearbyint</b>(), <b>nearbyintf</b>(), and <b>nearbyintl</b>() functions round their argument to an integer value in floating-point format, using the current rounding direction (see <b><a href="/docs/linux/man/3-fesetround/">fesetround</a></b>(3)) and without raising the <i>inexact</i> exception. When the current rounding direction is to nearest, these functions round halfway cases to the even integer in accordance with IEEE-754.</p>
<p>The <b>rint</b>(), <b>rintf</b>(), and <b>rintl</b>() functions do the same, but will raise the <i>inexact</i> exception (<b>FE_INEXACT</b>, checkable via <b><a href="/docs/linux/man/3-fetestexcept/">fetestexcept</a></b>(3)) when the result differs in value from the argument.</p> <h2>RETURN VALUE</h2>
<p>These functions return the rounded integer value.</p>
<p>If <i>x</i> is integral, +0, -0, NaN, or infinite, <i>x</i> itself is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nearbyint (), nearbyintf (), nearbyintl (), rint (), rintf (), rintl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>SUSv2 and POSIX.1-2001 contain text about overflow (which might set <i>errno</i> to <b>ERANGE</b>, or raise an <b>FE_OVERFLOW</b> exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff was just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 127 (respectively, 1023), and the number of mantissa bits including the implicit bit is 24 (respectively, 53).) This was removed in POSIX.1-2008.</p>
<p>If you want to store the rounded value in an integer type, you probably want to use one of the functions described in <b><a href="/docs/linux/man/3-lrint/">lrint</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-lrint/">lrint</a></b>(3), <b><a href="/docs/linux/man/3-round/">round</a></b>(3), <b><a href="/docs/linux/man/3-trunc/">trunc</a></b>(3)</p>
