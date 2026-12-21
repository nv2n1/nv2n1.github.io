---

title: "log10f(3)"
name: "log10f"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log10f/"
description: "log10, log10f, log10l – base-10 logarithmic function"
---

<p>log10, log10f, log10l – base-10 logarithmic function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double log10(double x);
float log10f(float x);
long double log10l(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>log10f(), log10l():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the base-10 logarithm of <i>x</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the base-10 logarithm of <i>x</i>.</p>
<p>For special cases, including where <i>x</i> is 0, 1, negative, infinity, or NaN, see <b><a href="/docs/linux/man/3-log/">log</a></b>(3).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>For a discussion of the errors that can occur for these functions, see <b><a href="/docs/linux/man/3-log/">log</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>log10 (), log10f (), log10l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbrt/">cbrt</a></b>(3), <b><a href="/docs/linux/man/3-clog10/">clog10</a></b>(3), <b><a href="/docs/linux/man/3-exp10/">exp10</a></b>(3), <b><a href="/docs/linux/man/3-log/">log</a></b>(3), <b><a href="/docs/linux/man/3-log2/">log2</a></b>(3), <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3)</p>
