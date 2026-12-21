---

title: "mbsnrtowcs(3)"
name: "mbsnrtowcs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbsnrtowcs/"
description: "mbsnrtowcs – convert a multibyte string to a wide-character string"
---

<p>mbsnrtowcs – convert a multibyte string to a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t mbsnrtowcs(size_t size;
                  wchar_t dest[restrict size], const char **restrict src,
                  size_t nms, size_t size, mbstate_t *restrict ps);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mbsnrtowcs():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mbsnrtowcs</b>() function is like the <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3) function, except that the number of bytes to be converted, starting at <i>*src</i>, is limited to at most <i>nms</i> bytes.</p>
<p>If <i>dest</i> is not NULL, the <b>mbsnrtowcs</b>() function converts at most <i>nms</i> bytes from the multibyte string <i>*src</i> to a wide-character string starting at <i>dest</i>. At most <i>size</i> wide characters are written to <i>dest</i>. The shift state <i>*ps</i> is updated. The conversion is effectively performed by repeatedly calling <i>mbrtowc(dest, *src, n, ps)</i> where <i>n</i> is some positive number, as long as this call succeeds, and then incrementing <i>dest</i> by one and <i>*src</i> by the number of bytes consumed. The conversion can stop for three reasons:</p>
<dl> 
<dt>•</dt> 
<dd>An invalid multibyte sequence has been encountered. In this case, <i>*src</i> is left pointing to the invalid multibyte sequence, <i>(size_t) -1</i> is returned, and <i>errno</i> is set to <b>EILSEQ</b>.</dd> 
<dt>•</dt> 
<dd>The <i>nms</i> limit forces a stop, or <i>size</i> non-L'\0' wide characters have been stored at <i>dest</i>. In this case, <i>*src</i> is left pointing to the next multibyte sequence to be converted, and the number of wide characters written to <i>dest</i> is returned.</dd> 
<dt>•</dt> 
<dd>The multibyte string has been completely converted, including the terminating null wide character ('\0') (which has the side effect of bringing back <i>*ps</i> to the initial state). In this case, <i>*src</i> is set to NULL, and the number of wide characters written to <i>dest</i>, excluding the terminating null wide character, is returned.</dd>
</dl>
<p>According to POSIX.1, if the input buffer ends with an incomplete character, it is unspecified whether conversion stops at the end of the previous character (if any), or at the end of the input buffer. The glibc implementation adopts the former behavior.</p>
<p>If <i>dest</i> is NULL, <i>size</i> is ignored, and the conversion proceeds as above, except that the converted wide characters are not written out to memory, and that no destination size limit exists.</p>
<p>In both of the above cases, if <i>ps</i> is NULL, a static anonymous state known only to the <b>mbsnrtowcs</b>() function is used instead.</p>
<p>The programmer must ensure that there is room for at least <i>size</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>mbsnrtowcs</b>() function returns the number of wide characters that make up the converted part of the wide-character string, not including the terminating null wide character. If an invalid multibyte sequence was encountered, <i>(size_t) -1</i> is returned, and <i>errno</i> set to <b>EILSEQ</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbsnrtowcs ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mbsnrtowcs/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbsnrtowcs</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>Passing NULL as <i>ps</i> is not multithread safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3)</p>
