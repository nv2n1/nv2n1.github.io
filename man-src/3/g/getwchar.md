---

title: "getwchar(3)"
name: "getwchar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getwchar/"
description: "getwchar – read a wide character from standard input"
---

<p>getwchar – read a wide character from standard input</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wint_t getwchar(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getwchar</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-getchar/">getchar</a></b>(3) function. It reads a wide character from <i>stdin</i> and returns it. If the end of stream is reached, or if <i>ferror(stdin)</i> becomes true, it returns <b>WEOF</b>. If a wide-character conversion error occurs, it sets <i>errno</i> to <b>EILSEQ</b> and returns <b>WEOF</b>.</p>
<p>For a nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>getwchar</b>() function returns the next wide-character from standard input, or <b>WEOF</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getwchar ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The behavior of <b>getwchar</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>It is reasonable to expect that <b>getwchar</b>() will actually read a multibyte sequence from standard input and then convert it to a wide character.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
