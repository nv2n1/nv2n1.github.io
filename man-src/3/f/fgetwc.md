---

title: "fgetwc(3)"
name: "fgetwc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetwc/"
description: "fgetwc, getwc – read a wide character from a FILE stream"
---

<p>fgetwc, getwc – read a wide character from a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;wchar.h&gt;
wint_t fgetwc(FILE *stream);
wint_t getwc(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fgetwc</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3) function. It reads a wide character from <i>stream</i> and returns it. If the end of stream is reached, or if <i>ferror(stream)</i> becomes true, it returns <b>WEOF</b>. If a wide-character conversion error occurs, it sets <i>errno</i> to <b>EILSEQ</b> and returns <b>WEOF</b>.</p>
<p>The <b>getwc</b>() function or macro functions identically to <b>fgetwc</b>(). It may be implemented as a macro, and may evaluate its argument more than once. There is no reason ever to use it.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fgetwc</b>() returns the next wide-character from the stream. Otherwise, <b>WEOF</b> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Apart from the usual ones, there is</p>
<dl> 
<dt><b>EILSEQ</b></dt> 
<dd>The data obtained from the input stream does not form a valid character.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgetwc (), getwc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>fgetwc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>In the absence of additional information passed to the <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) call, it is reasonable to expect that <b>fgetwc</b>() will actually read a multibyte sequence from the stream and then convert it to a wide character.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetws/">fgetws</a></b>(3), <b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3), <b><a href="/docs/linux/man/3-ungetwc/">ungetwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
