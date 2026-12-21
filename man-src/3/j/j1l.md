---

title: "j1l(3)"
name: "j1l"
section: "3"
letter: "j"
url: "/docs/linux/man/3-j1l/"
description: "j0, j0f, j0l, j1, j1f, j1l, jn, jnf, jnl – Bessel functions of the first kind"
---

<p>j0, j0f, j0l, j1, j1f, j1l, jn, jnf, jnl – Bessel functions of the first kind</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double j0(double x);
double j1(double x);
double jn(int n, double x);
float j0f(float x);
float j1f(float x);
float jnf(int n, float x);
long double j0l(long double x);
long double j1l(long double x);
long double jnl(int n, long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>j0(), j1(), jn():</p><pre><code>    _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>j0f(), j0l(), j1f(), j1l(), jnf(), jnl():</p><pre><code>    _XOPEN_SOURCE &gt;= 600
        || (_ISOC99_SOURCE &amp;&amp; _XOPEN_SOURCE)
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>j0</b>() and <b>j1</b>() functions return Bessel functions of <i>x</i> of the first kind of orders 0 and 1, respectively. The <b>jn</b>() function returns the Bessel function of <i>x</i> of the first kind of order <i>n</i>.</p>
<p>The <b>j0f</b>(), <b>j1f</b>(), and <b>jnf</b>(), functions are versions that take and return <i>float</i> values. The <b>j0l</b>(), <b>j1l</b>(), and <b>jnl</b>() functions are versions that take and return <i>long double</i> values.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the appropriate Bessel value of the first kind for <i>x</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is too large in magnitude, or the result underflows, a range error occurs, and the return value is 0.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Range error: result underflow, or <i>x</i> is too large in magnitude</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>.</dd>
</dl>
<p>These functions do not raise exceptions for <b><a href="/docs/linux/man/3-fetestexcept/">fetestexcept</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>j0 (), j0f (), j0l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>j1 (), j1f (), j1l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>jn (), jnf (), jnl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>j0</b>()</dt> 
 
<dt><b>j1</b>()</dt> 
 
<dt><b>jn</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt>Others:</dt> 
<dd>BSD.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>j0</b>()</dt> 
 
<dt><b>j1</b>()</dt> 
 
<dt><b>jn</b>()</dt> 
<dd>SVr4, 4.3BSD, POSIX.1-2001, POSIX.1-2008.</dd> 
<dt>Others:</dt> 
<dd>BSD.</dd>
</dl> <h2>BUGS</h2>
<p>There are errors of up to 2e-16 in the values returned by <b>j0</b>(), <b>j1</b>(), and <b>jn</b>() for values of <i>x</i> between -8 and 8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-y0/">y0</a></b>(3)</p>
