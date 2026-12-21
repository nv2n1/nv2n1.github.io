---

title: "casinhl(3)"
name: "casinhl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-casinhl/"
description: "casinh, casinhf, casinhl – complex arc sine hyperbolic"
---

<p>casinh, casinhf, casinhl – complex arc sine hyperbolic</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex casinh(double complex z);
float complex casinhf(float complex z);
long double complex casinhl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex arc hyperbolic sine of <i>z</i>. If <i>y = casinh(z)</i>, then <i>z = csinh(y)</i>. The imaginary part of <i>y</i> is chosen in the interval [-pi/2,pi/2].</p>
<p>One has:</p>

<pre>casinh(z) = clog(z + csqrt(z * z + 1))
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>casinh (), casinhf (), casinhl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asinh/">asinh</a></b>(3), <b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/3-csinh/">csinh</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
