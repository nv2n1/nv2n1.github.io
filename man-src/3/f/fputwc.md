---

title: "fputwc(3)"
name: "fputwc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fputwc/"
description: "fputwc, putwc – write a wide character to a FILE stream"
---

<p>fputwc, putwc – write a wide character to a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;wchar.h&gt;
wint_t fputwc(wchar_t wc, FILE *stream);
wint_t putwc(wchar_t wc, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fputwc</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-fputc/">fputc</a></b>(3) function. It writes the wide character <i>wc</i> to <i>stream</i>. If <i>ferror(stream)</i> becomes true, it returns <b>WEOF</b>. If a wide-character conversion error occurs, it sets <i>errno</i> to <b>EILSEQ</b> and returns <b>WEOF</b>. Otherwise, it returns <i>wc</i>.</p>
<p>The <b>putwc</b>() function or macro functions identically to <b>fputwc</b>(). It may be implemented as a macro, and may evaluate its argument more than once. There is no reason ever to use it.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fputwc</b>() function returns <i>wc</i>. Otherwise, <b>WEOF</b> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Apart from the usual ones, there is</p>
<dl> 
<dt><b>EILSEQ</b></dt> 
<dd>Conversion of <i>wc</i> to the stream's encoding fails.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fputwc (), putwc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The behavior of <b>fputwc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>In the absence of additional information passed to the <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) call, it is reasonable to expect that <b>fputwc</b>() will actually write the multibyte sequence corresponding to the wide character <i>wc</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3), <b><a href="/docs/linux/man/3-fputws/">fputws</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
