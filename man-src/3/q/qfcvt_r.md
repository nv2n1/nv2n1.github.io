---
title: "qfcvt_r(3)"
name: "qfcvt_r"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qfcvt_r/"
description: "ecvt_r, fcvt_r, qecvt_r, qfcvt_r – convert a floating-point number to a string"
---

<p>ecvt_r, fcvt_r, qecvt_r, qfcvt_r – convert a floating-point number to a string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[deprecated]] int ecvt_r(double number, int ndigits,
                          int *restrict decpt, int *restrict sign,
                          char *restrict buf, size_t size);
[[deprecated]] int fcvt_r(double number, int ndigits,
                          int *restrict decpt, int *restrict sign,
                          char *restrict buf, size_t size);
[[deprecated]] int qecvt_r(long double number, int ndigits,
                          int *restrict decpt, int *restrict sign,
                          char *restrict buf, size_t size);
[[deprecated]] int qfcvt_r(long double number, int ndigits,
                          int *restrict decpt, int *restrict sign,
                          char *restrict buf, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ecvt_r(), fcvt_r(), qecvt_r(), qfcvt_r():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>ecvt_r</b>(), <b>fcvt_r</b>(), <b>qecvt_r</b>(), and <b>qfcvt_r</b>() are identical to <b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3), <b><a href="/docs/linux/man/3-fcvt/">fcvt</a></b>(3), <b><a href="/docs/linux/man/3-qecvt/">qecvt</a></b>(3), and <b><a href="/docs/linux/man/3-qfcvt/">qfcvt</a></b>(3), respectively, except that they do not return their result in a static buffer, but instead use the supplied <i>buf</i> of size <i>size</i>. See <b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3) and <b><a href="/docs/linux/man/3-qecvt/">qecvt</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>These functions return 0 on success, and -1 otherwise.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ecvt_r (), fcvt_r (), qecvt_r (), qfcvt_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>NOTES</h2>
<p>These functions are obsolete. Instead, <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) is recommended.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ecvt/">ecvt</a></b>(3), <b><a href="/docs/linux/man/3-qecvt/">qecvt</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3)</p>
