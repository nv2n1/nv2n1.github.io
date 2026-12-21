---

title: "cabsf(3)"
name: "cabsf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cabsf/"
description: "cabs, cabsf, cabsl – absolute value of a complex number"
---

<p>cabs, cabsf, cabsl – absolute value of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double cabs(double complex z);
float cabsf(float complex z);
long double cabsl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the absolute value of the complex number <i>z</i>. The result is a real number.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cabs (), cabsf (), cabsl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The function is actually an alias for <i>hypot(a, b)</i> (or, equivalently, <i>sqrt(a*a + b*b)</i>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-abs/">abs</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/3-hypot/">hypot</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
