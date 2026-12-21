---

title: "frexpf(3)"
name: "frexpf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-frexpf/"
description: "frexp, frexpf, frexpl – convert floating-point number to fractional and integral components"
---

<p>frexp, frexpf, frexpl – convert floating-point number to fractional and integral components</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double frexp(double x, int *e);
float frexpf(float x, int *e);
long double frexpl(long double x, int *e);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>frexpf(), frexpl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to split the number <i>x</i> into a normalized fraction and an exponent which is stored in <i>e</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return the normalized fraction. If the argument <i>x</i> is not zero, the normalized fraction is <i>x</i> times a power of two, and its absolute value is always in the range 1/2 (inclusive) to 1 (exclusive), that is, [0.5,1).</p>
<p>If <i>x</i> is zero, then the normalized fraction is zero and zero is stored in <i>e</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned, and the value of <i>*e</i> is unspecified.</p>
<p>If <i>x</i> is positive infinity (negative infinity), positive infinity (negative infinity) is returned, and the value of <i>*e</i> is unspecified.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>frexp (), frexpf (), frexpl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>EXAMPLES</h2>
<p>The program below produces results such as the following:</p>

<pre>$<b> ./a.out 2560</b>
frexp(2560, &amp;e) = 0.625: 0.625 * 2^12 = 2560
$<b> ./a.out -4</b>
frexp(-4, &amp;e) = -0.5: -0.5 * 2^3 = -4
</pre><h3>Program source</h3>

<pre>#include &lt;float.h&gt;
#include &lt;math.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    double x, r;
    int e;
    x = strtod(argv[1], NULL);
    r = frexp(x, &amp;e);
    printf(&quot;frexp(%g, &amp;e) = %g: %g * %d^%d = %g\n&quot;, x, r, r, 2, e, x);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldexp/">ldexp</a></b>(3), <b><a href="/docs/linux/man/3-modf/">modf</a></b>(3)</p>
