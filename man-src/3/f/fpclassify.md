---

title: "fpclassify(3)"
name: "fpclassify"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fpclassify/"
description: "fpclassify, isfinite, isnormal, isnan, isinf – floating-point classification macros"
---

<p>fpclassify, isfinite, isnormal, isnan, isinf – floating-point classification macros</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
int fpclassify(x);
int isfinite(x);
int isnormal(x);
int isnan(x);
int isinf(x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fpclassify(), isfinite(), isnormal():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><p>isnan():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>isinf():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Floating point numbers can have special values, such as infinite or NaN. With the macro <b>fpclassify(</b><i>x</i><b>)</b> you can find out what type <i>x</i> is. The macro takes any floating-point expression as argument. The result is one of the following values:</p>
<dl> 
<dt><b>FP_NAN</b></dt> 
<dd><i>x</i> is &quot;Not a Number&quot;.</dd> 
<dt><b>FP_INFINITE</b></dt> 
<dd><i>x</i> is either positive infinity or negative infinity.</dd> 
<dt><b>FP_ZERO</b></dt> 
<dd><i>x</i> is zero.</dd> 
<dt><b>FP_SUBNORMAL</b></dt> 
<dd><i>x</i> is too small to be represented in normalized format.</dd> 
<dt><b>FP_NORMAL</b></dt> 
<dd>if nothing of the above is correct then it must be a normal floating-point number.</dd>
</dl>
<p>The other macros provide a short answer to some standard questions.</p>
<dl> 
<dt><b>isfinite(</b><i>x</i><b>)</b></dt> 
<dd>returns a nonzero value if <br/> (fpclassify(x) != FP_NAN &amp;&amp; fpclassify(x) != FP_INFINITE)</dd> 
<dt><b>isnormal(</b><i>x</i><b>)</b></dt> 
<dd>returns a nonzero value if (fpclassify(x) == FP_NORMAL)</dd> 
<dt><b>isnan(</b><i>x</i><b>)</b></dt> 
<dd>returns a nonzero value if (fpclassify(x) == FP_NAN)</dd> 
<dt><b>isinf(</b><i>x</i><b>)</b></dt> 
<dd>returns 1 if <i>x</i> is positive infinity, and -1 if <i>x</i> is negative infinity.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fpclassify (), isfinite (), isnormal (), isnan (), isinf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p>
<p>In glibc 2.01 and earlier, <b>isinf</b>() returns a nonzero value (actually: 1) if <i>x</i> is positive infinity or negative infinity. (This is all that C99 requires.)</p> <h2>NOTES</h2>
<p>For <b>isinf</b>(), the standards merely say that the return value is nonzero if and only if the argument has an infinite value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-finite/">finite</a></b>(3), <b><a href="/docs/linux/man/3-infinity/">INFINITY</a></b>(3), <b><a href="/docs/linux/man/3-isgreater/">isgreater</a></b>(3), <b><a href="/docs/linux/man/3-signbit/">signbit</a></b>(3)</p>
