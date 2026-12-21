---
title: "wcwidth(3)"
name: "wcwidth"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcwidth/"
description: "wcwidth – determine columns needed for a wide character"
---

<p>wcwidth – determine columns needed for a wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE       /* See feature_test_macros(7) */
#include &lt;wchar.h&gt;
int wcwidth(wchar_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcwidth</b>() function returns the number of columns needed to represent the wide character <i>wc</i>. If <i>wc</i> is a printable wide character, the value is at least 0. If <i>wc</i> is null wide character (L'\0'), the value is 0. Otherwise, -1 is returned.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcwidth</b>() function returns the number of column positions for <i>wc</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcwidth ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Note that before glibc 2.2.5, glibc used the prototype</p>

<pre><b>int wcwidth(wint_t </b><i>wc</i><b>);</b></pre> <h2>NOTES</h2>
<p>The behavior of <b>wcwidth</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswprint/">iswprint</a></b>(3), <b><a href="/docs/linux/man/3-wcswidth/">wcswidth</a></b>(3)</p>
