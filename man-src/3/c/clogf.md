---

title: "clogf(3)"
name: "clogf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clogf/"
description: "clog, clogf, clogl – natural logarithm of a complex number"
---

<p>clog, clogf, clogl – natural logarithm of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex clog(double complex z);
float complex clogf(float complex z);
long double complex clogl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex natural logarithm of <i>z</i>, with a branch cut along the negative real axis.</p>
<p>The logarithm <b>clog</b>() is the inverse function of the exponential <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3). Thus, if <i>y = clog(z)</i>, then <i>z = cexp(y)</i>. The imaginary part of <i>y</i> is chosen in the interval [-pi,pi].</p>
<p>One has:</p>

<pre>clog(z) = log(cabs(z)) + I * carg(z)
</pre><p>Note that <i>z</i> close to zero will cause an overflow.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clog (), clogf (), clogl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/3-clog10/">clog10</a></b>(3), <b><a href="/docs/linux/man/3-clog2/">clog2</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
