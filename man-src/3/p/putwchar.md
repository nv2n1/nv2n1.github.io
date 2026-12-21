---
title: "putwchar(3)"
name: "putwchar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putwchar/"
description: "putwchar – write a wide character to standard output"
---

<p>putwchar – write a wide character to standard output</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wint_t putwchar(wchar_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>putwchar</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-putchar/">putchar</a></b>(3) function. It writes the wide character <i>wc</i> to <i>stdout</i>. If <i>ferror(stdout)</i> becomes true, it returns <b>WEOF</b>. If a wide character conversion error occurs, it sets <i>errno</i> to <b>EILSEQ</b> and returns <b>WEOF</b>. Otherwise, it returns <i>wc</i>.</p>
<p>For a nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>putwchar</b>() function returns <i>wc</i> if no error occurred, or <b>WEOF</b> to indicate an error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>putwchar ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>putwchar</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>It is reasonable to expect that <b>putwchar</b>() will actually write the multibyte sequence corresponding to the wide character <i>wc</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
