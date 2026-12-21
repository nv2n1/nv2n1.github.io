---

title: "exp10f(3)"
name: "exp10f"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exp10f/"
description: "exp10, exp10f, exp10l – base-10 exponential function"
---

<p>exp10, exp10f, exp10l – base-10 exponential function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;math.h&gt;
double exp10(double x);
float exp10f(float x);
long double exp10l(long double x);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the value of 10 raised to the power of <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the base-10 exponential value of <i>x</i>.</p>
<p>For various special cases, including the handling of infinity and NaN, as well as overflows and underflows, see <b><a href="/docs/linux/man/3-exp/">exp</a></b>(3).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>For a discussion of the errors that can occur for these functions, see <b><a href="/docs/linux/man/3-exp/">exp</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>exp10 (), exp10f (), exp10l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>BUGS</h2>
<p>Before glibc 2.19, the glibc implementation of these functions did not set <i>errno</i> to <b>ERANGE</b> when an underflow error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbrt/">cbrt</a></b>(3), <b><a href="/docs/linux/man/3-exp/">exp</a></b>(3), <b><a href="/docs/linux/man/3-exp2/">exp2</a></b>(3), <b><a href="/docs/linux/man/3-log10/">log10</a></b>(3), <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)</p>
