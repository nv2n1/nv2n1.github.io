---

title: "ecvt(3)"
name: "ecvt"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecvt/"
description: "ecvt, fcvt – convert a floating-point number to a string"
---

<p>ecvt, fcvt – convert a floating-point number to a string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[deprecated]] char *ecvt(double number, int ndigits,
                          int *restrict decpt, int *restrict sign);
[[deprecated]] char *fcvt(double number, int ndigits,
                          int *restrict decpt, int *restrict sign);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ecvt(), fcvt():</p><pre><code>    Since glibc 2.17
        (_XOPEN_SOURCE &gt;= 500 &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L))
            || /* glibc &gt;= 2.20 */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19 */ _SVID_SOURCE
    glibc 2.12 to glibc 2.16:
        (_XOPEN_SOURCE &gt;= 500 &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L))
            || _SVID_SOURCE
    Before glibc 2.12:
        _SVID_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ecvt</b>() function converts <i>number</i> to a null-terminated string of <i>ndigits</i> digits (where <i>ndigits</i> is reduced to a system-specific limit determined by the precision of a <i>double</i>), and returns a pointer to the string. The high-order digit is nonzero, unless <i>number</i> is zero. The low order digit is rounded. The string itself does not contain a decimal point; however, the position of the decimal point relative to the start of the string is stored in <i>*decpt</i>. A negative value for <i>*decpt</i> means that the decimal point is to the left of the start of the string. If the sign of <i>number</i> is negative, <i>*sign</i> is set to a nonzero value, otherwise it is set to 0. If <i>number</i> is zero, it is unspecified whether <i>*decpt</i> is 0 or 1.</p>
<p>The <b>fcvt</b>() function is identical to <b>ecvt</b>(), except that <i>ndigits</i> specifies the number of digits after the decimal point.</p> <h2>RETURN VALUE</h2>
<p>Both the <b>ecvt</b>() and <b>fcvt</b>() functions return a pointer to a static string containing the ASCII representation of <i>number</i>. The static string is overwritten by each call to <b>ecvt</b>() or <b>fcvt</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ecvt ()</td> <td>Thread safety</td> <td>MT-Unsafe race:ecvt</td> </tr> <tr> <td>fcvt ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fcvt</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr2; marked as LEGACY in POSIX.1-2001. POSIX.1-2008 removes the specifications of <b>ecvt</b>() and <b>fcvt</b>(), recommending the use of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) instead (though <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) may be preferable).</p> <h2>NOTES</h2>
<p>Not all locales use a point as the radix character (&quot;decimal point&quot;).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ecvt_r/">ecvt_r</a></b>(3), <b><a href="/docs/linux/man/3-gcvt/">gcvt</a></b>(3), <b><a href="/docs/linux/man/3-qecvt/">qecvt</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3)</p>
