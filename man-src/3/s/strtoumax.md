---
title: "strtoumax(3)"
name: "strtoumax"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtoumax/"
description: "strtoimax, strtoumax – string to [u]intmax_t"
---

<p>strtoimax, strtoumax – string to [u]intmax_t</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;inttypes.h&gt;
intmax_t strtoimax(const char *restrict nptr, char **restrict endptr,
                   int base);
uintmax_t strtoumax(const char *restrict nptr, char **restrict endptr,
                   int base);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are just like <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) and <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3), except that they return a value of type <i>intmax_t</i> and <i>uintmax_t</i>, respectively.</p> <h2>RETURN VALUE</h2>
<p>On success, the converted value is returned. If nothing was found to convert, zero is returned. On overflow or underflow <b>INTMAX_MAX</b> or <b>INTMAX_MIN</b> or <b>UINTMAX_MAX</b> is returned, and <i>errno</i> is set to <b>ERANGE</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtoimax (), strtoumax ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-imaxabs/">imaxabs</a></b>(3), <b><a href="/docs/linux/man/3-imaxdiv/">imaxdiv</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3), <b><a href="/docs/linux/man/3-wcstoimax/">wcstoimax</a></b>(3)</p>
