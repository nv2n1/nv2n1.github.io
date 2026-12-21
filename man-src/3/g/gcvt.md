---

title: "gcvt(3)"
name: "gcvt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gcvt/"
description: "gcvt – convert a floating-point number to a string"
---

<p>gcvt – convert a floating-point number to a string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
char *gcvt(double number, int ndigit, char *buf);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>gcvt():</p><pre><code>    Since glibc 2.17
        (_XOPEN_SOURCE &gt;= 500 &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L))
            || /* glibc &gt;= 2.20 */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19 */ _SVID_SOURCE
    glibc 2.12 to glibc 2.16:
        (_XOPEN_SOURCE &gt;= 500 &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L))
            || _SVID_SOURCE
    Before glibc 2.12:
        _SVID_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gcvt</b>() function converts <i>number</i> to a minimal length null-terminated ASCII string and stores the result in <i>buf</i>. It produces <i>ndigit</i> significant digits in either <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) F format or E format.</p> <h2>RETURN VALUE</h2>
<p>The <b>gcvt</b>() function returns <i>buf</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gcvt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Marked as LEGACY in POSIX.1-2001. POSIX.1-2008 removed it, recommending the use of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) instead (though <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) may be preferable).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3), <b><a href="/docs/linux/man/3-fcvt/">fcvt</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3)</p>
