---

title: "finitef(3)"
name: "finitef"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finitef/"
description: "finite, finitef, finitel, isinf, isinff, isinfl, isnan, isnanf, isnanl – BSD floating-point classification functions"
---

<p>finite, finitef, finitel, isinf, isinff, isinfl, isnan, isnanf, isnanl – BSD floating-point classification functions</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
int finite(double x);
int finitef(float x);
int finitel(long double x);
int isinf(double x);
int isinff(float x);
int isinfl(long double x);
int isnan(double x);
int isnanf(float x);
int isnanl(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>finite(), finitef(), finitel():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
isinf():
    _XOPEN_SOURCE &gt;= 600 || _ISOC99_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>isinff(), isinfl():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>isnan():</p><pre><code>    _XOPEN_SOURCE || _ISOC99_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>isnanf(), isnanl():</p><pre><code>    _XOPEN_SOURCE &gt;= 600
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>finite</b>(), <b>finitef</b>(), and <b>finitel</b>() functions return a nonzero value if <i>x</i> is neither infinite nor a &quot;not-a-number&quot; (NaN) value, and 0 otherwise.</p>
<p>The <b>isnan</b>(), <b>isnanf</b>(), and <b>isnanl</b>() functions return a nonzero value if <i>x</i> is a NaN value, and 0 otherwise.</p>
<p>The <b>isinf</b>(), <b>isinff</b>(), and <b>isinfl</b>() functions return 1 if <i>x</i> is positive infinity, -1 if <i>x</i> is negative infinity, and 0 otherwise.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>finite (), finitef (), finitel (), isinf (), isinff (), isinfl (), isnan (), isnanf (), isnanl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>NOTES</h2>
<p>Note that these functions are obsolete. C99 defines macros <b>isfinite</b>(), <b>isinf</b>(), and <b>isnan</b>() (for all types) replacing them. Further note that the C99 <b>isinf</b>() has weaker guarantees on the return value. See <b><a href="/docs/linux/man/3-fpclassify/">fpclassify</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fpclassify/">fpclassify</a></b>(3)</p>
