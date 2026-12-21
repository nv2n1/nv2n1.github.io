---
title: "wmemset(3)"
name: "wmemset"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmemset/"
description: "wmemset – fill an array of wide-characters with a constant wide character"
---

<p>wmemset – fill an array of wide-characters with a constant wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wmemset(size_t n;
                 wchar_t wcs[n], wchar_t wc, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wmemset</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) function. It fills the array of <i>n</i> wide-characters starting at <i>wcs</i> with <i>n</i> copies of the wide character <i>wc</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wmemset</b>() returns <i>wcs</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wmemset ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memset/">memset</a></b>(3)</p>
