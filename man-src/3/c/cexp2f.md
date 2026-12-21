---

title: "cexp2f(3)"
name: "cexp2f"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cexp2f/"
description: "cexp2, cexp2f, cexp2l – base-2 exponent of a complex number"
---

<p>cexp2, cexp2f, cexp2l – base-2 exponent of a complex number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex cexp2(double complex z);
float complex cexp2f(float complex z);
long double complex cexp2l(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>The function returns 2 raised to the power of <i>z</i>.</p> <h2>STANDARDS</h2>
<p>These function names are reserved for future use in C99.</p>
<p>As at glibc 2.31, these functions are not provided in glibc.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/3-clog10/">clog10</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
