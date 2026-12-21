---

title: "csinhl(3)"
name: "csinhl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csinhl/"
description: "csinh, csinhf, csinhl – complex hyperbolic sine"
---

<p>csinh, csinhf, csinhl – complex hyperbolic sine</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex csinh(double complex z);
float complex csinhf(float complex z);
long double complex csinhl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex hyperbolic sine of <i>z</i>.</p>
<p>The complex hyperbolic sine function is defined as:</p>

<pre>csinh(z) = (exp(z)-exp(-z))/2
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>csinh (), csinhf (), csinhl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-casinh/">casinh</a></b>(3), <b><a href="/docs/linux/man/3-ccosh/">ccosh</a></b>(3), <b><a href="/docs/linux/man/3-ctanh/">ctanh</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
