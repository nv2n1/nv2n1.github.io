---
title: "significandf(3)"
name: "significandf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-significandf/"
description: "significand, significandf, significandl – get mantissa of floating-point number"
---

<p>significand, significandf, significandl – get mantissa of floating-point number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
double significand(double x);
float significandf(float x);
long double significandl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>significand(), significandf(), significandl():</p><pre><code>    /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the mantissa of <i>x</i> scaled to the range [<b>1</b>, <b>FLT_RADIX</b>). They are equivalent to</p>

<pre>scalb(x, (double) -ilogb(x))
</pre><p>This function exists mainly for use in certain standardized tests for IEEE 754 conformance.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>significand (), significandf (), significandl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p>
<dl> 
<dt><b>significand</b>()</dt> 
<dd>BSD.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>significand</b>()</dt> 
<dd>BSD.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ilogb/">ilogb</a></b>(3), <b><a href="/docs/linux/man/3-scalb/">scalb</a></b>(3)</p>
