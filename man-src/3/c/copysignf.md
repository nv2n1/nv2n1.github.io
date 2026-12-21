---

title: "copysignf(3)"
name: "copysignf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-copysignf/"
description: "copysign, copysignf, copysignl – copy sign of a number"
---

<p>copysign, copysignf, copysignl – copy sign of a number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double copysign(double x, double y);
float copysignf(float x, float y);
long double copysignl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>copysign(), copysignf(), copysignl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a value whose absolute value matches that of <i>x</i>, but whose sign bit matches that of <i>y</i>.</p>
<p>For example, <i>copysign(42.0, -1.0)</i> and <i>copysign(-42.0, -1.0)</i> both return -42.0.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a value whose magnitude is taken from <i>x</i> and whose sign is taken from <i>y</i>.</p>
<p>If <i>x</i> is a NaN, a NaN with the sign bit of <i>y</i> is returned.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>copysign (), copysignf (), copysignl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On architectures where the floating-point formats are not IEEE 754 compliant, these functions may treat a negative zero as positive.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p>
<p>This function is defined in IEC 559 (and the appendix with recommended functions in IEEE 754/IEEE 854).</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-signbit/">signbit</a></b>(3)</p>
