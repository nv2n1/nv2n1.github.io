---

title: "ctanl(3)"
name: "ctanl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctanl/"
description: "ctan, ctanf, ctanl – complex tangent function"
---

<p>ctan, ctanf, ctanl – complex tangent function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex ctan(double complex z);
float complex ctanf(float complex z);
long double complex ctanl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex tangent of <i>z</i>.</p>
<p>The complex tangent function is defined as:</p>

<pre>ctan(z) = csin(z) / ccos(z)
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ctan (), ctanf (), ctanl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-catan/">catan</a></b>(3), <b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-csin/">csin</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
