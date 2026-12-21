---
title: "wcstoimax(3)"
name: "wcstoimax"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcstoimax/"
description: "wcstoimax, wcstoumax – convert wide-character string to integer"
---

<p>wcstoimax, wcstoumax – convert wide-character string to integer</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;inttypes.h&gt;
intmax_t wcstoimax(const wchar_t *restrict nptr,
                   wchar_t **restrict endptr, int base);
uintmax_t wcstoumax(const wchar_t *restrict nptr,
                   wchar_t **restrict endptr, int base);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are just like <b>wcstol</b>(3) and <b>wcstoul</b>(3), except that they return a value of type <i>intmax_t</i> and <i>uintmax_t</i>, respectively.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcstoimax (), wcstoumax ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-imaxabs/">imaxabs</a></b>(3), <b><a href="/docs/linux/man/3-imaxdiv/">imaxdiv</a></b>(3), <b><a href="/docs/linux/man/3-strtoimax/">strtoimax</a></b>(3), <b><a href="/docs/linux/man/3-strtoumax/">strtoumax</a></b>(3), <b>wcstol</b>(3), <b>wcstoul</b>(3)</p>
