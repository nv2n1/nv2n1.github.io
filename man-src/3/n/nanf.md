---
title: "nanf(3)"
name: "nanf"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nanf/"
description: "nan, nanf, nanl – return 'Not a Number'"
---

<p>nan, nanf, nanl – return 'Not a Number'</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double nan(const char *tagp);
float nanf(const char *tagp);
long double nanl(const char *tagp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nan(), nanf(), nanl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a representation (determined by <i>tagp</i>) of a quiet NaN. If the implementation does not support quiet NaNs, these functions return zero.</p>
<p>The call <i>nan(&quot;char-sequence&quot;)</i> is equivalent to:</p>

<pre>strtod(&quot;NAN(char-sequence)&quot;, NULL);
</pre><p>Similarly, calls to <b>nanf</b>() and <b>nanl</b>() are equivalent to analogous calls to <b><a href="/docs/linux/man/3-strtof/">strtof</a></b>(3) and <b><a href="/docs/linux/man/3-strtold/">strtold</a></b>(3).</p>
<p>The argument <i>tagp</i> is used in an unspecified manner. On IEEE 754 systems, there are many representations of NaN, and <i>tagp</i> selects one. On other systems it may do nothing.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nan (), nanf (), nanl ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p>
<p>See also IEC 559 and the appendix with recommended functions in IEEE 754/IEEE 854.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isnan/">isnan</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7)</p>
