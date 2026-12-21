---
title: "qecvt(3)"
name: "qecvt"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qecvt/"
description: "qecvt, qfcvt, qgcvt – convert a floating-point number to a string"
---

<p>qecvt, qfcvt, qgcvt – convert a floating-point number to a string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[deprecated]] char *qecvt(long double number, int ndigits,
                           int *restrict decpt, int *restrict sign);
[[deprecated]] char *qfcvt(long double number, int ndigits,
                           int *restrict decpt, int *restrict sign);
[[deprecated]] char *qgcvt(long double number, int ndigit, char *buf);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>qecvt(), qfcvt(), qgcvt():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    In glibc up to and including 2.19:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>qecvt</b>(), <b>qfcvt</b>(), and <b>qgcvt</b>() are identical to <b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3), <b><a href="/docs/linux/man/3-fcvt/">fcvt</a></b>(3), and <b><a href="/docs/linux/man/3-gcvt/">gcvt</a></b>(3) respectively, except that they use a <i>long double</i> argument <i>number</i>. See <b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3) and <b><a href="/docs/linux/man/3-gcvt/">gcvt</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>qecvt ()</td> <td>Thread safety</td> <td>MT-Unsafe race:qecvt</td> </tr> <tr> <td>qfcvt ()</td> <td>Thread safety</td> <td>MT-Unsafe race:qfcvt</td> </tr> <tr> <td>qgcvt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, SunOS, GNU.</p>
<p>These functions are obsolete. Instead, <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) is recommended.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3), <b><a href="/docs/linux/man/3-ecvt_r/">ecvt_r</a></b>(3), <b><a href="/docs/linux/man/3-gcvt/">gcvt</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3)</p>
