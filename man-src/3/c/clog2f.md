---

title: "clog2f(3)"
name: "clog2f"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clog2f/"
description: "clog2, clog2f, clog2l – base-2 logarithm of a complex number"
---

<p>clog2, clog2f, clog2l – base-2 logarithm of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex clog2(double complex z);
float complex clog2f(float complex z);
long double complex clog2l(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>The call <i>clog2(z)</i> is equivalent to <i>clog(z)/log(2)</i>.</p>
<p>The other functions perform the same task for <i>float</i> and <i>long double</i>.</p>
<p>Note that <i>z</i> close to zero will cause an overflow.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>These function names are reserved for future use in C99.</p>
<p>Not yet in glibc, as at glibc 2.19.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-clog10/">clog10</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
