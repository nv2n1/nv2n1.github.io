---
title: "sincosf(3)"
name: "sincosf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sincosf/"
description: "sincos, sincosf, sincosl – calculate sin and cos simultaneously"
---

<p>sincos, sincosf, sincosl – calculate sin and cos simultaneously</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;math.h&gt;
void sincos(double x, double *sin, double *cos);
void sincosf(float x, float *sin, float *cos);
void sincosl(long double x, long double *sin, long double *cos);</code></pre><h2>DESCRIPTION</h2>
<p>Several applications need sine and cosine of the same angle <i>x</i>. These functions compute both at the same time, and store the results in <i>*sin</i> and <i>*cos</i>. Using this function can be more efficient than two separate calls to <b><a href="/docs/linux/man/3-sin/">sin</a></b>(3) and <b><a href="/docs/linux/man/3-cos/">cos</a></b>(3).</p>
<p>If <i>x</i> is a NaN, a NaN is returned in <i>*sin</i> and <i>*cos</i>.</p>
<p>If <i>x</i> is positive infinity or negative infinity, a domain error occurs, and a NaN is returned in <i>*sin</i> and <i>*cos</i>.</p> <h2>RETURN VALUE</h2>
<p>These functions return <i>void</i>.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/7-math_error/">math_error</a></b>(7) for information on how to determine whether an error has occurred when calling these functions.</p>
<p>The following errors can occur:</p>
<dl> 
<dt>Domain error: <i>x</i> is an infinity</dt> 
<dd><i>errno</i> is set to <b>EDOM</b> (but see BUGS). An invalid floating-point exception (<b>FE_INVALID</b>) is raised.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sincos (), sincosf (), sincosl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>NOTES</h2>
<p>To see the performance advantage of <b>sincos</b>(), it may be necessary to disable <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) built-in optimizations, using flags such as:</p>

<pre>cc -O -lm -fno-builtin prog.c
</pre><h2>BUGS</h2>
<p>Before glibc 2.22, the glibc implementation did not set <i>errno</i> to <b>EDOM</b> when a domain error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cos/">cos</a></b>(3), <b><a href="/docs/linux/man/3-sin/">sin</a></b>(3), <b><a href="/docs/linux/man/3-tan/">tan</a></b>(3)</p>
