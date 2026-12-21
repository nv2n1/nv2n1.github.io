---

title: "csinl(3)"
name: "csinl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csinl/"
description: "csin, csinf, csinl – complex sine function"
---

<p>csin, csinf, csinl – complex sine function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex csin(double complex z);
float complex csinf(float complex z);
long double complex csinl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex sine of <i>z</i>.</p>
<p>The complex sine function is defined as:</p>

<pre>csin(z) = (exp(i * z) - exp(-i * z)) / (2 * i)
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>csin (), csinf (), csinl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-casin/">casin</a></b>(3), <b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-ctan/">ctan</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
