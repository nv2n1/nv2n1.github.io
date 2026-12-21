---
title: "wmempcpy(3)"
name: "wmempcpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmempcpy/"
description: "wmempcpy – wide-character memory return-offset-pointer copy"
---

<p>wmempcpy – wide-character memory return-offset-pointer copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;wchar.h&gt;
wchar_t *wmempcpy(size_t n;
              wchar_t dest[restrict n], const wchar_t src[restrict n],
              size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wmempcpy</b>() is the wide-character equivalent of <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3).</p>
<p>It is equivalent to</p>

<pre>wmemcpy(dest, src, n) + n
</pre><h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wmempcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</p>
