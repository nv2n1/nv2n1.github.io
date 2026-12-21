---

title: "log1pf(3)"
name: "log1pf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log1pf/"
description: "log1p, log1pf, log1pl – logarithm of 1 plus argument"
---

<p>log1p, log1pf, log1pl – logarithm of 1 plus argument</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double log1p(double x);
float log1pf(float x);
long double log1pl(long double x);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>log1p():
    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>log1pf(), log1pl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a value equivalent to</p>

<pre>log(1 + <i>x</i>)
</pre><p>The result is computed in a way that is accurate even if the value of <i>x</i> is near zero.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the natural logarithm of <i>(1 + x)</i>.</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is positive infinity, positive infinity is returned.</p>
<p>If <i>x</i> is -1, a pole error occurs, and the functions return -<b>HUGE_VAL</b>, -<b>HUGE_VALF</b>, or -<b>HUGE_VALL</b>, respectively.</p>
<p>If <i>x</i> is less than -1 (including negative infinity), a domain error occurs, and a NaN (not a number) is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is less than -1.</dt> 
<dd><i>errno</i> is set to <b>EDOM</b> (but see BUGS). An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Pole error: <i>x</i> is -1.</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> (but see BUGS). A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>log1p (), log1pf (), log1pl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>BUGS</h2>
<p>Before glibc 2.22, the glibc implementation did not set <i>errno</i> to <b>EDOM</b> when a domain error occurred.</p>
<p>Before glibc 2.22, the glibc implementation did not set <i>errno</i> to <b>ERANGE</b> when a range error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exp/">exp</a></b>(3), <b><a href="/docs/linux/man/3-expm1/">expm1</a></b>(3), <b><a href="/docs/linux/man/3-log/">log</a></b>(3)</p>
