---

title: "cimagl(3)"
name: "cimagl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cimagl/"
description: "cimag, cimagf, cimagl – get imaginary part of a complex number"
---

<p>cimag, cimagf, cimagl – get imaginary part of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double cimag(double complex z);
float cimagf(float complex z);
long double cimagl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the imaginary part of the complex number <i>z</i>.</p>
<p>One has:</p>

<pre>z = creal(z) + I * cimag(z)
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cimag (), cimagf (), cimagl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>GCC also supports __imag__. That is a GNU extension.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-creal/">creal</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
