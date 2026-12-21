---

title: "creall(3)"
name: "creall"
section: "3"
letter: "c"
url: "/docs/linux/man/3-creall/"
description: "creal, crealf, creall – get real part of a complex number"
---

<p>creal, crealf, creall – get real part of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double creal(double complex z);
float crealf(float complex z);
long double creall(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the real part of the complex number <i>z</i>.</p>
<p>One has:</p>

<pre>    z = creal(z) + I * cimag(z)</pre> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>creal (), crealf (), creall ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>GCC supports also __real__. That is a GNU extension.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
