---
title: "towctrans(3)"
name: "towctrans"
section: "3"
letter: "t"
url: "/docs/linux/man/3-towctrans/"
description: "towctrans – wide-character transliteration"
---

<p>towctrans – wide-character transliteration</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
wint_t towctrans(wint_t wc, wctrans_t desc);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>wc</i> is a wide character, then the <b>towctrans</b>() function translates it according to the transliteration descriptor <i>desc</i>. If <i>wc</i> is <b>WEOF</b>, <b>WEOF</b> is returned.</p>
<p><i>desc</i> must be a transliteration descriptor returned by the <b><a href="/docs/linux/man/3-wctrans/">wctrans</a></b>(3) function.</p> <h2>RETURN VALUE</h2>
<p>The <b>towctrans</b>() function returns the translated wide character, or <b>WEOF</b> if <i>wc</i> is <b>WEOF</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>towctrans ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>towctrans</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-towlower/">towlower</a></b>(3), <b><a href="/docs/linux/man/3-towupper/">towupper</a></b>(3), <b><a href="/docs/linux/man/3-wctrans/">wctrans</a></b>(3)</p>
