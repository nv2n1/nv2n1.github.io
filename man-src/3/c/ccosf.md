---

title: "ccosf(3)"
name: "ccosf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ccosf/"
description: "ccos, ccosf, ccosl – complex cosine function"
---

<p>ccos, ccosf, ccosl – complex cosine function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex ccos(double complex z);
float complex ccosf(float complex z);
long double complex ccosl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex cosine of <i>z</i>.</p>
<p>The complex cosine function is defined as:</p>

<pre>ccos(z) = (exp(i * z) + exp(-i * z)) / 2
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ccos (), ccosf (), ccosl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cacos/">cacos</a></b>(3), <b><a href="/docs/linux/man/3-csin/">csin</a></b>(3), <b><a href="/docs/linux/man/3-ctan/">ctan</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
