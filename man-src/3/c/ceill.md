---

title: "ceill(3)"
name: "ceill"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ceill/"
description: "ceil, ceilf, ceill – ceiling function: smallest integral value not less than argument"
---

<p>ceil, ceilf, ceill – ceiling function: smallest integral value not less than argument</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double ceil(double x);
float ceilf(float x);
long double ceill(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ceilf(), ceill():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the smallest integral value that is not less than <i>x</i>.</p>
<p>For example, <i>ceil(0.5)</i> is 1.0, and <i>ceil(-0.5)</i> is 0.0.</p> <h2>RETURN VALUE</h2>
<p>These functions return the ceiling of <i>x</i>.</p>
<p>If <i>x</i> is integral, +0, -0, NaN, or infinite, <i>x</i> itself is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ceil (), ceilf (), ceill ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p>
<p>SUSv2 and POSIX.1-2001 contain text about overflow (which might set <i>errno</i> to <b>ERANGE</b>, or raise an <b>FE_OVERFLOW</b> exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff was just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 127 (respectively, 1023), and the number of mantissa bits including the implicit bit is 24 (respectively, 53).) This was removed in POSIX.1-2008.</p>
<p>The integral value returned by these functions may be too large to store in an integer type (<i>int</i>, <i>long</i>, etc.). To avoid an overflow, which will produce undefined results, an application should perform a range check on the returned value before assigning it to an integer type.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-lrint/">lrint</a></b>(3), <b><a href="/docs/linux/man/3-nearbyint/">nearbyint</a></b>(3), <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3), <b><a href="/docs/linux/man/3-round/">round</a></b>(3), <b><a href="/docs/linux/man/3-trunc/">trunc</a></b>(3)</p>
