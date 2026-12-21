---
title: "nextdownl(3)"
name: "nextdownl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nextdownl/"
description: "nextup, nextupf, nextupl, nextdown, nextdownf, nextdownl – return next floating-point number toward positive/negative infinity"
---

<p>nextup, nextupf, nextupl, nextdown, nextdownf, nextdownl – return next floating-point number toward positive/negative infinity</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE     /* See feature_test_macros(7) */
#include &lt;math.h&gt;
double nextup(double x);
float nextupf(float x);
long double nextupl(long double x);
double nextdown(double x);
float nextdownf(float x);
long double nextdownl(long double x);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nextup</b>(), <b>nextupf</b>(), and <b>nextupl</b>() functions return the next representable floating-point number greater than <i>x</i>.</p>
<p>If <i>x</i> is the smallest representable negative number in the corresponding type, these functions return -0. If <i>x</i> is +0 or -0, the returned value is the smallest representable positive number of the corresponding type.</p>
<p>If <i>x</i> is positive infinity, the returned value is positive infinity. If <i>x</i> is negative infinity, the returned value is the largest representable finite negative number of the corresponding type.</p>
<p>If <i>x</i> is NaN, the returned value is NaN.</p>
<p>The value returned by <i>nextdown(x)</i> is <i>-nextup(-x)</i>, and similarly for the other types.</p> <h2>RETURN VALUE</h2>
<p>See DESCRIPTION.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nextup (), nextupf (), nextupl (), nextdown (), nextdownf (), nextdownl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>These functions are described in <i>IEEE Std 754-2008 - Standard for Floating-Point Arithmetic</i> and <i>ISO/IEC TS 18661</i>.</p> <h2>HISTORY</h2>
<p>glibc 2.24.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nearbyint/">nearbyint</a></b>(3), <b><a href="/docs/linux/man/3-nextafter/">nextafter</a></b>(3)</p>
