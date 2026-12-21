---

title: "llroundf(3)"
name: "llroundf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llroundf/"
description: "lround, lroundf, lroundl, llround, llroundf, llroundl – round to nearest integer"
---

<p>lround, lroundf, lroundl, llround, llroundf, llroundl – round to nearest integer</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
long lround(double x);
long lroundf(float x);
long lroundl(long double x);
long long llround(double x);
long long llroundf(float x);
long long llroundl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>These functions round their argument to the nearest integer value, rounding halfway cases away from zero, regardless of the current rounding direction (see <b><a href="/docs/linux/man/3-fenv/">fenv</a></b>(3)).</p>
<p>Note that unlike the <b><a href="/docs/linux/man/3-round/">round</a></b>(3) and <b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), functions, the return type of these functions differs from that of their arguments.</p> <h2>RETURN VALUE</h2>
<p>These functions return the rounded integer value.</p>
<p>If <i>x</i> is a NaN or an infinity, or the rounded value is too large to be stored in a <i>long</i> (<i>long long</i> in the case of the <b>ll*</b> functions), then a domain error occurs, and the return value is unspecified.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is a NaN or infinite, or the rounded value is too large</dt> 
<dd>An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl>
<p>These functions do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>lround (), lroundf (), lroundl (), llround (), llroundf (), llroundl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3), <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3), <b><a href="/docs/linux/man/3-lrint/">lrint</a></b>(3), <b><a href="/docs/linux/man/3-nearbyint/">nearbyint</a></b>(3), <b><a href="/docs/linux/man/3-rint/">rint</a></b>(3), <b><a href="/docs/linux/man/3-round/">round</a></b>(3)</p>
