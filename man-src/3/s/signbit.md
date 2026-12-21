---
title: "signbit(3)"
name: "signbit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-signbit/"
description: "signbit – test sign of a real floating-point number"
---

<p>signbit – test sign of a real floating-point number</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
int signbit(x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>signbit():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>signbit</b>() is a generic macro which can work on all real floating-point types. It returns a nonzero value if the value of <i>x</i> has its sign bit set.</p>
<p>This is not the same as <i>x &lt; 0.0</i>, because IEEE 754 floating point allows zero to be signed. The comparison <i>-0.0 &lt; 0.0</i> is false, but <i>signbit(-0.0)</i> will return a nonzero value.</p>
<p>NaNs and infinities have a sign bit.</p> <h2>RETURN VALUE</h2>
<p>The <b>signbit</b>() macro returns nonzero if the sign of <i>x</i> is negative; otherwise, it returns zero.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>signbit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p>
<p>This function is defined in IEC 559 (and the appendix with recommended functions in IEEE 754/IEEE 854).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-copysign/">copysign</a></b>(3)</p>
