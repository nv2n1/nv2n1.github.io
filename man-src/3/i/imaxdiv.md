---

title: "imaxdiv(3)"
name: "imaxdiv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imaxdiv/"
description: "div, ldiv, lldiv, imaxdiv – compute quotient and remainder of an integer division"
---

<p>div, ldiv, lldiv, imaxdiv – compute quotient and remainder of an integer division</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
div_t div(int numerator, int denominator);
ldiv_t ldiv(long numerator, long denominator);
lldiv_t lldiv(long long numerator, long long denominator);
#include &lt;inttypes.h&gt;
imaxdiv_t imaxdiv(intmax_t numerator, intmax_t denominator);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>lldiv():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>div</b>() function computes the value <i>numerator/denominator</i> and returns the quotient and remainder in a structure named <i>div_t</i> that contains two integer members (in unspecified order) named <i>quot</i> and <i>rem</i>. The quotient is rounded toward zero. The result satisfies <i>quot*denominator+rem = numerator</i>.</p>
<p>The <b>ldiv</b>(), <b>lldiv</b>(), and <b>imaxdiv</b>() functions do the same, dividing numbers of the indicated type and returning the result in a structure of the indicated name, in all cases with fields <i>quot</i> and <i>rem</i> of the same type as the function arguments.</p> <h2>RETURN VALUE</h2>
<p>The <i>div_t</i> (etc.) structure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>div (), ldiv (), lldiv (), imaxdiv ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, C99, SVr4, 4.3BSD.</p>
<p><b>lldiv</b>() and <b>imaxdiv</b>() were added in C99.</p> <h2>EXAMPLES</h2>
<p>After</p>

<pre>div_t q = div(-5, 3);
</pre><p>the values <i>q.quot</i> and <i>q.rem</i> are -1 and -2, respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-abs/">abs</a></b>(3), <b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3)</p>
