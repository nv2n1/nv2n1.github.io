---

title: "fputws(3)"
name: "fputws"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fputws/"
description: "fputws – write a wide-character string to a FILE stream"
---

<p>fputws – write a wide-character string to a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int fputws(const wchar_t *restrict ws, FILE *restrict stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fputws</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-fputs/">fputs</a></b>(3) function. It writes the wide-character string starting at <i>ws</i>, up to but not including the terminating null wide character (L'\0'), to <i>stream</i>.</p>
<p>For a nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>fputws</b>() function returns a nonnegative integer if the operation was successful, or -1 to indicate an error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fputws ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>fputws</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>In the absence of additional information passed to the <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) call, it is reasonable to expect that <b>fputws</b>() will actually write the multibyte string corresponding to the wide-character string <i>ws</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
