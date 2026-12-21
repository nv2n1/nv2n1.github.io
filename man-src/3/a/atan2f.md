---

title: "atan2f(3)"
name: "atan2f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atan2f/"
description: "atan2, atan2f, atan2l – arc tangent function of two variables"
---

<p>atan2, atan2f, atan2l – arc tangent function of two variables</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double atan2(double y, double x);
float atan2f(float y, float x);
long double atan2l(long double y, long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>atan2f(), atan2l():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the principal value of the arc tangent of <i>y/x</i>, using the signs of the two arguments to determine the quadrant of the result.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the principal value of the arc tangent of <i>y/x</i> in radians; the return value is in the range [-pi, pi].</p>
<p>If <i>y</i> is +0 (-0) and <i>x</i> is less than 0, +pi (-pi) is returned.</p>
<p>If <i>y</i> is +0 (-0) and <i>x</i> is greater than 0, +0 (-0) is returned.</p>
<p>If <i>y</i> is less than 0 and <i>x</i> is +0 or -0, -pi/2 is returned.</p>
<p>If <i>y</i> is greater than 0 and <i>x</i> is +0 or -0, pi/2 is returned.</p>
<p>If either <i>x</i> or <i>y</i> is NaN, a NaN is returned.</p>
<p>If <i>y</i> is +0 (-0) and <i>x</i> is -0, +pi (-pi) is returned.</p>
<p>If <i>y</i> is +0 (-0) and <i>x</i> is +0, +0 (-0) is returned.</p>
<p>If <i>y</i> is a finite value greater (less) than 0, and <i>x</i> is negative infinity, +pi (-pi) is returned.</p>
<p>If <i>y</i> is a finite value greater (less) than 0, and <i>x</i> is positive infinity, +0 (-0) is returned.</p>
<p>If <i>y</i> is positive infinity (negative infinity), and <i>x</i> is finite, pi/2 (-pi/2) is returned.</p>
<p>If <i>y</i> is positive infinity (negative infinity) and <i>x</i> is negative infinity, +3*pi/4 (-3*pi/4) is returned.</p>
<p>If <i>y</i> is positive infinity (negative infinity) and <i>x</i> is positive infinity, +pi/4 (-pi/4) is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>atan2 (), atan2f (), atan2l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acos/">acos</a></b>(3), <b><a href="/docs/linux/man/3-asin/">asin</a></b>(3), <b><a href="/docs/linux/man/3-atan/">atan</a></b>(3), <b><a href="/docs/linux/man/3-carg/">carg</a></b>(3), <b><a href="/docs/linux/man/3-cos/">cos</a></b>(3), <b><a href="/docs/linux/man/3-sin/">sin</a></b>(3), <b><a href="/docs/linux/man/3-tan/">tan</a></b>(3)</p>
