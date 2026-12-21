---

title: "cargl(3)"
name: "cargl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cargl/"
description: "carg, cargf, cargl – calculate the complex argument"
---

<p>carg, cargf, cargl – calculate the complex argument</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double carg(double complex z);
float cargf(float complex z);
long double cargl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex argument (also called phase angle) of <i>z</i>, with a branch cut along the negative real axis.</p>
<p>A complex number can be described by two real coordinates. One may use rectangular coordinates and gets</p>

<pre>z = x + I * y
</pre><p>where <i>x = creal(z)</i> and <i>y = cimag(z)</i>.</p>
<p>Or one may use polar coordinates and gets</p>

<pre>z = r * cexp(I * a)
</pre><p>where <i>r = cabs(z)</i> is the &quot;radius&quot;, the &quot;modulus&quot;, the absolute value of <i>z</i>, and <i>a = carg(z)</i> is the &quot;phase angle&quot;, the argument of <i>z</i>.</p>
<p>One has:</p>

<pre>tan(carg(z)) = cimag(z) / creal(z)
</pre><h2>RETURN VALUE</h2>
<p>The return value is in the range of [-pi,pi].</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>carg (), cargf (), cargl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
