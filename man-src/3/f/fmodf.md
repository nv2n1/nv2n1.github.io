---

title: "fmodf(3)"
name: "fmodf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmodf/"
description: "fmod, fmodf, fmodl – floating-point remainder function"
---

<p>fmod, fmodf, fmodl – floating-point remainder function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double fmod(double x, double y);
float fmodf(float x, float y);
long double fmodl(long double x, long double y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fmodf(), fmodl():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions compute the floating-point remainder of dividing <i>x</i> by <i>y</i>. The return value is <i>x</i> - <i>n</i> * <i>y</i>, where <i>n</i> is the quotient of <i>x</i> / <i>y</i>, rounded toward zero to an integer.</p>
<p>To obtain the modulus, more specifically, the Least Positive Residue, you will need to adjust the result from <b>fmod</b>() like so:</p>

<pre>z = fmod(x, y);
if (z &lt; 0)
	z += fabs(y);</pre><p>An alternate way to express this is with <i>fmod(fmod(x, y) + y, y)</i>, but the second <b>fmod</b>() usually costs way more than the one branch.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the value <i>x - n*y</i>, for some integer <i>n</i>, such that the returned value has the same sign as <i>x</i> and a magnitude less than the magnitude of <i>y</i>.</p>
<p>If <i>x</i> or <i>y</i> is a NaN, a NaN is returned.</p>
<p>If <i>x</i> is an infinity, a domain error occurs, and a NaN is returned.</p>
<p>If <i>y</i> is zero, a domain error occurs, and a NaN is returned.</p>
<p>If <i>x</i> is +0 (-0), and <i>y</i> is not zero, +0 (-0) is returned.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is an infinity</dt> 
<dd><i>errno</i> is set to <b>EDOM</b> (but see BUGS). An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd> 
<dt>Domain error: <i>y</i> is zero</dt> 
<dd><i>errno</i> is set to <b>EDOM</b>. An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fmod (), fmodf (), fmodl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p>
<p>The variant returning <i>double</i> also conforms to SVr4, 4.3BSD, C89.</p> <h2>BUGS</h2>
<p>Before glibc 2.10, the glibc implementation did not set <i>errno</i> to <b>EDOM</b> when a domain error occurred for an infinite <i>x</i>.</p> <h2>EXAMPLES</h2>
<p>The call <i>fmod(372, 360)</i> returns 12.</p>
<p>The call <i>fmod(-372, 360)</i> returns -12.</p>
<p>The call <i>fmod(-372, -360)</i> also returns -12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remainder/">remainder</a></b>(3)</p>
