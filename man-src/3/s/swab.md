---
title: "swab(3)"
name: "swab"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swab/"
description: "swab – swap adjacent bytes"
---

<p>swab – swap adjacent bytes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE       /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
void swab(ssize_t n;
          const void from[restrict n], void to[restrict n],
          ssize_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>swab</b>() function copies <i>n</i> bytes from the array pointed to by <i>from</i> to the array pointed to by <i>to</i>, exchanging adjacent even and odd bytes. This function is used to exchange data between machines that have different low/high byte ordering.</p>
<p>This function does nothing when <i>n</i> is negative. When <i>n</i> is positive and odd, it handles <i>n-1</i> bytes as above, and does something unspecified with the last byte. (In other words, <i>n</i> should be even.)</p> <h2>RETURN VALUE</h2>
<p>The <b>swab</b>() function returns no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>swab ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bstring/">bstring</a></b>(3)</p>
