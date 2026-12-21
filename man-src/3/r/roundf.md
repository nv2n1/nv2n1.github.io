---
title: "roundf(3)"
name: "roundf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-roundf/"
description: "round, roundf, roundl – round to nearest integer, away from zero"
---

<p>round, roundf, roundl – round to nearest integer, away from zero</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double round(double x);
float roundf(float x);
long double roundl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>round(), roundf(), roundl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions round <i>x</i> to the nearest integer, but round halfway cases away from zero (regardless of the current rounding direction, see <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)), instead of to the nearest even integer like <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3).</p>
<p>For example, <i>round(0.5)</i> is 1.0, and <i>round(-0.5)</i> is -1.0.</p> <h2>RETURN VALUE</h2>
<p>These functions return the rounded integer value.</p>
<p>If <i>x</i> is integral, +0, -0, NaN, or infinite, <i>x</i> itself is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>round (), roundf (), roundl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p>
<p>POSIX.1-2001 contains text about overflow (which might set <i>errno</i> to <b>ERANGE</b>, or raise an <b>FE_OVERFLOW</b> exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff was just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 127 (respectively, 1023), and the number of mantissa bits including the implicit bit is 24 (respectively, 53).) This was removed in POSIX.1-2008.</p>
<p>If you want to store the rounded value in an integer type, you probably want to use one of the functions described in <b><a href="/docs/linux/man/3-lround/">lround</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-lround/">lround</a></b>(3), <b><a href="/docs/linux/man/3-nearbyint/">nearbyint</a></b>(3), <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3), <b><a href="/docs/linux/man/3-trunc/">trunc</a></b>(3)</p>
