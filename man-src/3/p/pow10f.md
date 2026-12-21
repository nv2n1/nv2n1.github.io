---
title: "pow10f(3)"
name: "pow10f"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pow10f/"
description: "pow10, pow10f, pow10l – base-10 power functions"
---

<p>pow10, pow10f, pow10l – base-10 power functions</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;math.h&gt;
double pow10(double x);
float pow10f(float x);
long double pow10l(long double x);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the value of 10 raised to the power <i>x</i>.</p>
<p><b>Note well</b>: These functions perform exactly the same task as the functions described in <b><a href="/docs/linux/man/3-exp10/">exp10</a></b>(3), with the difference that the latter functions are now standardized in TS 18661-4:2015. Those latter functions should be used in preference to the functions described in this page.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pow10 (), pow10f (), pow10l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>VERSIONS</h2>
<p>glibc 2.1. Removed in glibc 2.27.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exp10/">exp10</a></b>(3), <b><a href="/docs/linux/man/3-pow/">pow</a></b>(3)</p>
