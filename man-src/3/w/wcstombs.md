---

title: "wcstombs(3)"
name: "wcstombs"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcstombs/"
description: "wcstombs – convert a wide-character string to a multibyte string"
---

<p>wcstombs – convert a wide-character string to a multibyte string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
size_t wcstombs(size_t dsize;
                char dest[restrict dsize], const wchar_t *restrict src,
                size_t dsize);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>dest</i> is not NULL, the <b>wcstombs</b>() function converts the wide-character string <i>src</i> to a multibyte string starting at <i>dest</i>. At most <i>dsize</i> bytes are written to <i>dest</i>. The sequence of characters placed in <i>dest</i> begins in the initial shift state. The conversion can stop for three reasons:</p>
<dl> 
<dt>•</dt> 
<dd>A wide character has been encountered that can not be represented as a multibyte sequence (according to the current locale). In this case, <i>(size_t) -1</i> is returned.</dd> 
<dt>•</dt> 
<dd>The length limit forces a stop. In this case, the number of bytes written to <i>dest</i> is returned, but the shift state at this point is lost.</dd> 
<dt>•</dt> 
<dd>The wide-character string has been completely converted, including the terminating null wide character (L'\0'). In this case, the conversion ends in the initial shift state. The number of bytes written to <i>dest</i>, excluding the terminating null byte ('\0'), is returned.</dd>
</dl>
<p>The programmer must ensure that there is room for at least <i>dsize</i> bytes at <i>dest</i>.</p>
<p>If <i>dest</i> is NULL, <i>dsize</i> is ignored, and the conversion proceeds as above, except that the converted bytes are not written out to memory, and no length limit exists.</p>
<p>In order to avoid the case 2 above, the programmer should make sure <i>dsize</i> is greater than or equal to <i>wcstombs(NULL,src,0)+1</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcstombs</b>() function returns the number of bytes that make up the converted part of a multibyte sequence, not including the terminating null byte. If a wide character was encountered which could not be converted, <i>(size_t) -1</i> is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcstombs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The function <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3) provides a better interface to the same functionality.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wcstombs</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mblen/">mblen</a></b>(3), <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3), <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3), <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3), <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3)</p>
