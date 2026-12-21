---

title: "ccoshl(3)"
name: "ccoshl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ccoshl/"
description: "ccosh, ccoshf, ccoshl – complex hyperbolic cosine"
---

<p>ccosh, ccoshf, ccoshl – complex hyperbolic cosine</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex ccosh(double complex z);
float complex ccoshf(float complex z);
long double complex ccoshl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex hyperbolic cosine of <i>z</i>.</p>
<p>The complex hyperbolic cosine function is defined as:</p>

<pre>ccosh(z) = (exp(z)+exp(-z))/2
</pre><h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cacosh/">cacosh</a></b>(3), <b><a href="/docs/linux/man/3-csinh/">csinh</a></b>(3), <b><a href="/docs/linux/man/3-ctanh/">ctanh</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
