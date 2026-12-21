---
title: "wmemcpy(3)"
name: "wmemcpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmemcpy/"
description: "wmemcpy – copy an array of wide-characters"
---

<p>wmemcpy – copy an array of wide-characters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wmemcpy(size_t n;
                 wchar_t dest[restrict n],
                 const wchar_t src[restrict n],
                 size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wmemcpy</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) function. It copies <i>n</i> wide characters from the array starting at <i>src</i> to the array starting at <i>dest</i>.</p>
<p>The arrays may not overlap; use <b><a href="/docs/linux/man/3-wmemmove/">wmemmove</a></b>(3) to copy between overlapping arrays.</p>
<p>The programmer must ensure that there is room for at least <i>n</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wmemcpy</b>() returns <i>dest</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wmemcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-wcscpy/">wcscpy</a></b>(3), <b><a href="/docs/linux/man/3-wmemmove/">wmemmove</a></b>(3), <b><a href="/docs/linux/man/3-wmempcpy/">wmempcpy</a></b>(3)</p>
