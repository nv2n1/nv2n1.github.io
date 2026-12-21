---

title: "atanl(3)"
name: "atanl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atanl/"
description: "atan, atanf, atanl – arc tangent function"
---

<p>atan, atanf, atanl – arc tangent function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double atan(double x);
float atanf(float x);
long double atanl(long double x);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>atanf(), atanl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the principal value of the arc tangent of <i>x</i>; that is the value whose tangent is <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the principal value of the arc tangent of <i>x</i> in radians; the return value is in the range [-pi/2, pi/2].</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), +0 (-0) is returned.</p>
<p>If <i>x</i> is positive infinity (negative infinity), +pi/2 (-pi/2) is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>atan (), atanf (), atanl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acos/">acos</a></b>(3), <b><a href="/docs/linux/man/3-asin/">asin</a></b>(3), <b><a href="/docs/linux/man/3-atan2/">atan2</a></b>(3), <b><a href="/docs/linux/man/3-carg/">carg</a></b>(3), <b><a href="/docs/linux/man/3-catan/">catan</a></b>(3), <b><a href="/docs/linux/man/3-cos/">cos</a></b>(3), <b><a href="/docs/linux/man/3-sin/">sin</a></b>(3), <b><a href="/docs/linux/man/3-tan/">tan</a></b>(3)</p>
