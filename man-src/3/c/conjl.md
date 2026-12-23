---
title: "conjl(3)"
name: "conjl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-conjl/"
description: "conj, conjf, conjl – calculate the complex conjugate"
---

<p>conj, conjf, conjl – calculate the complex conjugate</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex conj(double complex z);
float complex conjf(float complex z);
long double complex conjl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the complex conjugate value of <i>z</i>. That is the value obtained by changing the sign of the imaginary part.</p>
<p>One has:</p>

<pre>cabs(z) = csqrt(z * conj(z))
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>conj (), conjf (), conjl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-csqrt/">csqrt</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
