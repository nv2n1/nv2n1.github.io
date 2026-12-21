---

title: "hypotf(3)"
name: "hypotf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hypotf/"
description: "hypot, hypotf, hypotl – Euclidean distance function"
---

<p>hypot, hypotf, hypotl – Euclidean distance function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double hypot(double x, double y);
float hypotf(float x, float y);
long double hypotl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>hypot():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>hypotf(), hypotl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return sqrt(<i>x</i>*<i>x</i>+<i>y</i>*<i>y</i>). This is the length of the hypotenuse of a right-angled triangle with sides of length <i>x</i> and <i>y</i>, or the distance of the point (<i>x</i>,<i>y</i>) from the origin.</p>
<p>The calculation is performed without undue overflow or underflow during the intermediate steps of the calculation.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the length of the hypotenuse of a right-angled triangle with sides of length <i>x</i> and <i>y</i>.</p>
<p>If <i>x</i> or <i>y</i> is an infinity, positive infinity is returned.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, and the other argument is not an infinity, a NaN is returned.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively.</p>
<p>If both arguments are subnormal, and the result is subnormal, a range error occurs, and the correct result is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd> 
<dt>Range error: result underflow</dt> 
<dd>An underflow floating-point exception (<b>FE_UNDERFLOW</b>) is raised.</dd>
<dd>These functions do not set <i>errno</i> for this case.</dd></dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>hypot (), hypotf (), hypotl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)</p>
