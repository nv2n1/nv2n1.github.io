---
title: "strcasestr(3)"
name: "strcasestr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcasestr/"
description: "strcasestr – string case-insensitive search substring"
---

<p>strcasestr – string case-insensitive search substring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  // See feature_test_macros(7)
#include &lt;string.h&gt;
char *strcasestr(const char *haystack, const char *needle);</code></pre><h2>DESCRIPTION</h2>
<p><b>strcasestr</b>() is like <b>strstr</b>(), but ignores the case of both arguments.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strcasestr ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3)</p>
