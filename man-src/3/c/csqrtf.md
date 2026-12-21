---

title: "csqrtf(3)"
name: "csqrtf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csqrtf/"
description: "csqrt, csqrtf, csqrtl – complex square root"
---

<p>csqrt, csqrtf, csqrtl – complex square root</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex csqrt(double complex z);
float complex csqrtf(float complex z);
long double complex csqrtl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex square root of <i>z</i>, with a branch cut along the negative real axis. (That means that <i>csqrt(-1+eps*I)</i> will be close to I while <i>csqrt(-1-eps*I)</i> will be close to -I, <i>if eps</i> is a small positive real number.)</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>csqrt (), csqrtf (), csqrtl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
