---

title: "fgetws(3)"
name: "fgetws"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetws/"
description: "fgetws – read a wide-character string from a FILE stream"
---

<p>fgetws – read a wide-character string from a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *fgetws(int n;
         wchar_t ws[restrict n], int n, FILE *restrict stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fgetws</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3) function. It reads a string of at most <i>n-1</i> wide characters into the wide-character array pointed to by <i>ws</i>, and adds a terminating null wide character (L'\0'). It stops reading wide characters after it has encountered and stored a newline wide character. It also stops when end of stream is reached.</p>
<p>The programmer must ensure that there is room for at least <i>n</i> wide characters at <i>ws</i>.</p>
<p>For a nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>fgetws</b>() function, if successful, returns <i>ws</i>. If end of stream was already reached or if an error occurred, it returns NULL.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgetws ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>fgetws</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>In the absence of additional information passed to the <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) call, it is reasonable to expect that <b>fgetws</b>() will actually read a multibyte string from the stream and then convert it to a wide-character string.</p>
<p>This function is unreliable, because it does not permit to deal properly with null wide characters that may be present in the input.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
