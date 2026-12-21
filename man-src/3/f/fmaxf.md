---

title: "fmaxf(3)"
name: "fmaxf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmaxf/"
description: "fmax, fmaxf, fmaxl – determine maximum of two floating-point numbers"
---

<p>fmax, fmaxf, fmaxl – determine maximum of two floating-point numbers</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double fmax(double x, double y);
float fmaxf(float x, float y);
long double fmaxl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fmax(), fmaxf(), fmaxl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the larger value of <i>x</i> and <i>y</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return the maximum of <i>x</i> and <i>y</i>.</p>
<p>If one argument is a NaN, the other argument is returned.</p>
<p>If both arguments are NaN, a NaN is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fmax (), fmaxf (), fmaxl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fdim/">fdim</a></b>(3), <b><a href="/docs/linux/man/3-fmin/">fmin</a></b>(3)</p>
