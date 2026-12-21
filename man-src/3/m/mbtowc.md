---

title: "mbtowc(3)"
name: "mbtowc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbtowc/"
description: "mbtowc – convert a multibyte sequence to a wide character"
---

<p>mbtowc – convert a multibyte sequence to a wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int mbtowc(size_t size;
           wchar_t *restrict pwc, const char s[restrict size],
           size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The main case for this function is when <i>s</i> is not NULL and <i>pwc</i> is not NULL. In this case, the <b>mbtowc</b>() function inspects at most <i>size</i> bytes of the multibyte string starting at <i>s</i>, extracts the next complete multibyte character, converts it to a wide character and stores it at <i>*pwc</i>. It updates an internal shift state known only to the <b>mbtowc</b>() function. If <i>s</i> does not point to a null byte ('\0'), it returns the number of bytes that were consumed from <i>s</i>, otherwise it returns 0.</p>
<p>If the <i>size</i> bytes starting at <i>s</i> do not contain a complete multibyte character, or if they contain an invalid multibyte sequence, <b>mbtowc</b>() returns -1. This can happen even if <i>size</i> &gt;= <i>MB_CUR_MAX</i>, if the multibyte string contains redundant shift sequences.</p>
<p>A different case is when <i>s</i> is not NULL but <i>pwc</i> is NULL. In this case, the <b>mbtowc</b>() function behaves as above, except that it does not store the converted wide character in memory.</p>
<p>A third case is when <i>s</i> is NULL. In this case, <i>pwc</i> and <i>size</i> are ignored. The <b>mbtowc</b>() function resets the shift state, only known to this function, to the initial state, and returns nonzero if the encoding has nontrivial shift state, or zero if the encoding is stateless.</p> <h2>RETURN VALUE</h2>
<p>If <i>s</i> is not NULL, the <b>mbtowc</b>() function returns the number of consumed bytes starting at <i>s</i>, or 0 if <i>s</i> points to a null byte, or -1 upon failure.</p>
<p>If <i>s</i> is NULL, the <b>mbtowc</b>() function returns nonzero if the encoding has nontrivial shift state, or zero if the encoding is stateless.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbtowc ()</td> <td>Thread safety</td> <td>MT-Unsafe race</td> </tr>
</table> <h2>VERSIONS</h2>
<p>This function is not multithread safe. The function <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3) provides a better interface to the same functionality.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbtowc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mb_cur_max/">MB_CUR_MAX</a></b>(3), <b><a href="/docs/linux/man/3-mblen/">mblen</a></b>(3), <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3), <b><a href="/docs/linux/man/3-wcstombs/">wcstombs</a></b>(3), <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3)</p>
