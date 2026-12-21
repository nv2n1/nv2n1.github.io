---

title: "lgammal_r(3)"
name: "lgammal_r"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lgammal_r/"
description: "lgamma, lgammaf, lgammal, lgamma_r, lgammaf_r, lgammal_r, signgam – log gamma function"
---

<p>lgamma, lgammaf, lgammal, lgamma_r, lgammaf_r, lgammal_r, signgam – log gamma function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double lgamma(double x);
float lgammaf(float x);
long double lgammal(long double x);
double lgamma_r(double x, int *signp);
float lgammaf_r(float x, int *signp);
long double lgammal_r(long double x, int *signp);
extern int signgam;</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>lgamma():
    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L || _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>lgammaf(), lgammal():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>lgamma_r(), lgammaf_r(), lgammal_r():</p><pre><code>    /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>signgam:</p><pre><code>    _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>For the definition of the Gamma function, see <b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3).</p>
<p>The <b>lgamma</b>(), <b>lgammaf</b>(), and <b>lgammal</b>() functions return the natural logarithm of the absolute value of the Gamma function. The sign of the Gamma function is returned in the external integer <i>signgam</i> declared in <i>&lt;math.h&gt;</i>. It is 1 when the Gamma function is positive or zero, -1 when it is negative.</p>
<p>Since using a constant location <i>signgam</i> is not thread-safe, the functions <b>lgamma_r</b>(), <b>lgammaf_r</b>(), and <b>lgammal_r</b>() have been introduced; they return the sign via the argument <i>signp</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the natural logarithm of Gamma(x).</p>
<p>If <i>x</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is 1 or 2, +0 is returned.</p>
<p>If <i>x</i> is positive infinity or negative infinity, positive infinity is returned.</p>
<p>If <i>x</i> is a nonpositive integer, a pole error occurs, and the functions return +<b>HUGE_VAL</b>, +<b>HUGE_VALF</b>, or +<b>HUGE_VALL</b>, respectively.</p>
<p>If the result overflows, a range error occurs, and the functions return <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b>, respectively, with the correct mathematical sign.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Pole error: <i>x</i> is a nonpositive integer</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b> (but see BUGS). A divide-by-zero floating-point exception (<b>FE_DIVBYZERO</b>) is raised.</dd> 
<dt>Range error: result overflow</dt> 
<dd><i>errno</i> is set to <b>ERANGE</b>. An overflow floating-point exception (<b>FE_OVERFLOW</b>) is raised.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>lgamma</b>()</dt> 
 
<dt><b>lgammaf</b>()</dt> 
 
<dt><b>lgammal</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><i>signgam</i></dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>lgamma_r</b>()</dt> 
 
<dt><b>lgammaf_r</b>()</dt> 
 
<dt><b>lgammal_r</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>lgamma</b>()</dt> 
 
<dt><b>lgammaf</b>()</dt> 
 
<dt><b>lgammal</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd> 
<dt><i>signgam</i></dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>lgamma_r</b>()</dt> 
 
<dt><b>lgammaf_r</b>()</dt> 
 
<dt><b>lgammal_r</b>()</dt> 
<dd>None.</dd>
</dl> <h2>BUGS</h2>
<p>In glibc 2.9 and earlier, when a pole error occurs, <i>errno</i> is set to <b>EDOM</b>; instead of the POSIX-mandated <b>ERANGE</b>. Since glibc 2.10, glibc does the right thing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3)</p>
