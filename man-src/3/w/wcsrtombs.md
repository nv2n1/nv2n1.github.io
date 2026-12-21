---

title: "wcsrtombs(3)"
name: "wcsrtombs"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsrtombs/"
description: "wcsrtombs – convert a wide-character string to a multibyte string"
---

<p>wcsrtombs – convert a wide-character string to a multibyte string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcsrtombs(size_t dsize;
                 char dest[restrict dsize],
                 const wchar_t **restrict src,
                 size_t dsize, mbstate_t *restrict ps);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>dest</i> is not NULL, the <b>wcsrtombs</b>() function converts the wide-character string <i>*src</i> to a multibyte string starting at <i>dest</i>. At most <i>dsize</i> bytes are written to <i>dest</i>. The shift state <i>*ps</i> is updated. The conversion is effectively performed by repeatedly calling <i>wcrtomb(dest, *src, ps)</i>, as long as this call succeeds, and then incrementing <i>dest</i> by the number of bytes written and <i>*src</i> by one. The conversion can stop for three reasons:</p>
<dl> 
<dt>•</dt> 
<dd>A wide character has been encountered that can not be represented as a multibyte sequence (according to the current locale). In this case, <i>*src</i> is left pointing to the invalid wide character, <i>(size_t) -1</i> is returned, and <i>errno</i> is set to <b>EILSEQ</b>.</dd> 
<dt>•</dt> 
<dd>The size limit forces a stop. In this case, <i>*src</i> is left pointing to the next wide character to be converted, and the number of bytes written to <i>dest</i> is returned.</dd> 
<dt>•</dt> 
<dd>The wide-character string has been completely converted, including the terminating null wide character (L'\0'), which has the side effect of bringing back <i>*ps</i> to the initial state. In this case, <i>*src</i> is set to NULL, and the number of bytes written to <i>dest</i>, excluding the terminating null byte ('\0'), is returned.</dd>
</dl>
<p>If <i>dest</i> is NULL, <i>dsize</i> is ignored, and the conversion proceeds as above, except that the converted bytes are not written out to memory, and that no size limit exists.</p>
<p>In both of the above cases, if <i>ps</i> is NULL, a static anonymous state known only to the <b>wcsrtombs</b>() function is used instead.</p>
<p>The programmer must ensure that there is room for at least <i>dsize</i> bytes at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcsrtombs</b>() function returns the number of bytes that make up the converted part of multibyte sequence, not including the terminating null byte. If a wide character was encountered which could not be converted, <i>(size_t) -1</i> is returned, and <i>errno</i> set to <b>EILSEQ</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsrtombs ()</td> <td>Thread safety</td> <td>MT-Unsafe race:wcsrtombs/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wcsrtombs</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>Passing NULL as <i>ps</i> is not multithread safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wcsnrtombs/">wcsnrtombs</a></b>(3), <b><a href="/docs/linux/man/3-wcstombs/">wcstombs</a></b>(3)</p>
