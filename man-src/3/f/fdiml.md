---

title: "fdiml(3)"
name: "fdiml"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdiml/"
description: "fdim, fdimf, fdiml – positive difference"
---

<p>fdim, fdimf, fdiml – positive difference</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double fdim(double x, double y);
float fdimf(float x, float y);
long double fdiml(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fdimf(), fdiml():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the positive difference, <i>max(x-y,0)</i>, between their arguments.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the positive difference.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fdim (), fdimf (), fdiml ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>BUGS</h2>
<p>Before glibc 2.24 on certain architectures (e.g., x86, but not x86_64) these functions did not set <i>errno</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fmax/">fmax</a></b>(3)</p>
