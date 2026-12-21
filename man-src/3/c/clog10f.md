---

title: "clog10f(3)"
name: "clog10f"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clog10f/"
description: "clog10, clog10f, clog10l – base-10 logarithm of a complex number"
---

<p>clog10, clog10f, clog10l – base-10 logarithm of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;complex.h&gt;
double complex clog10(double complex z);
float complex clog10f(float complex z);
long double complex clog10l(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>The call <i>clog10(z)</i> is equivalent to:</p>

<pre>clog(z)/log(10)
</pre><p>or equally:</p>

<pre>log10(cabs(c)) + I * carg(c) / log(10)
</pre><p>The other functions perform the same task for <i>float</i> and <i>long double</i>.</p>
<p>Note that <i>z</i> close to zero will cause an overflow.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clog10 (), clog10f (), clog10l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p>
<p>The identifiers are reserved for future use in C99 and C11.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-clog2/">clog2</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
