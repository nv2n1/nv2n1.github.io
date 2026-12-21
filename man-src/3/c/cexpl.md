---

title: "cexpl(3)"
name: "cexpl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cexpl/"
description: "cexp, cexpf, cexpl – complex exponential function"
---

<p>cexp, cexpf, cexpl – complex exponential function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex cexp(double complex z);
float complex cexpf(float complex z);
long double complex cexpl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate e (2.71828..., the base of natural logarithms) raised to the power of <i>z</i>.</p>
<p>One has:</p>

<pre>cexp(I * z) = ccos(z) + I * csin(z)
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cexp (), cexpf (), cexpl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp2/">cexp2</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-cpow/">cpow</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
