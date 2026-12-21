---

title: "cprojf(3)"
name: "cprojf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cprojf/"
description: "cproj, cprojf, cprojl – project into Riemann Sphere"
---

<p>cproj, cprojf, cprojl – project into Riemann Sphere</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex cproj(double complex z);
float complex cprojf(float complex z);
long double complex cprojl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions project a point in the plane onto the surface of a Riemann Sphere, the one-point compactification of the complex plane. Each finite point <i>z</i> projects to <i>z</i> itself. Every complex infinite value is projected to a single infinite value, namely to positive infinity on the real axis.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cproj (), cprojf (), cprojl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p>
<p>In glibc 2.11 and earlier, the implementation does something different (a <i>stereographic</i> projection onto a Riemann Sphere).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
