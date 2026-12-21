---
title: "remquol(3)"
name: "remquol"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remquol/"
description: "remquo, remquof, remquol – remainder and part of quotient"
---

<p>remquo, remquof, remquol – remainder and part of quotient</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double remquo(double x, double y, int *quo);
float remquof(float x, float y, int *quo);
long double remquol(long double x, long double y, int *quo);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>remquo(), remquof(), remquol():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions compute the remainder and part of the quotient upon division of <i>x</i> by <i>y</i>. A few bits of the quotient are stored via the <i>quo</i> pointer. The remainder is returned as the function result.</p>
<p>The value of the remainder is the same as that computed by the <b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3) function.</p>
<p>The value stored via the <i>quo</i> pointer has the sign of <i>x / y</i> and agrees with the quotient in at least the low order 3 bits.</p>
<p>For example, <i>remquo(29.0, 3.0)</i> returns -1.0 and might store 2. Note that the actual quotient might not fit in an integer.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the same value as the analogous functions described in <b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3).</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is an infinity, and <i>y</i> is not a NaN, a domain error occurs, and a NaN is returned.</p>
<p>If <i>y</i> is zero, and <i>x</i> is not a NaN, a domain error occurs, and a NaN is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is an infinity or <i>y</i> is 0, and the other argument is not a NaN.</dt> 
<dd>An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl>
<p>These functions do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>remquo (), remquof (), remquol ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fmod/">fmod</a></b>(3), <b><a href="/docs/linux/man/3-logb/">logb</a></b>(3), <b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3)</p>
