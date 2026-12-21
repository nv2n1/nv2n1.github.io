---
title: "wctob(3)"
name: "wctob"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wctob/"
description: "wctob – try to represent a wide character as a single byte"
---

<p>wctob – try to represent a wide character as a single byte</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int wctob(wint_t c);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wctob</b>() function tests whether the multibyte representation of the wide character <i>c</i>, starting in the initial state, consists of a single byte. If so, it is returned as an <i>unsigned char</i>.</p>
<p>Never use this function. It cannot help you in writing internationalized programs. Internationalized programs must never distinguish single-byte and multibyte characters.</p> <h2>RETURN VALUE</h2>
<p>The <b>wctob</b>() function returns the single-byte representation of <i>c</i>, if it exists, or <b>EOF</b> otherwise.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wctob ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wctob</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>This function should never be used. Internationalized programs must never distinguish single-byte and multibyte characters. Use either <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3) or the thread-safe <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-btowc/">btowc</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3)</p>
