---

title: "mbsrtowcs(3)"
name: "mbsrtowcs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbsrtowcs/"
description: "mbsrtowcs – convert a multibyte string to a wide-character string (restartable)"
---

<p>mbsrtowcs – convert a multibyte string to a wide-character string (restartable)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t mbsrtowcs(size_t dsize;
                 wchar_t dest[restrict dsize],
                 const char **restrict src,
                 size_t dsize, mbstate_t *restrict ps);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>dest</i> is not NULL, convert the multibyte string <i>*src</i> to a wide-character string starting at <i>dest</i>. At most <i>dsize</i> wide characters are written to <i>dest</i>. The shift state <i>*ps</i> is updated. The conversion is effectively performed by repeatedly calling <i>mbrtowc(dest, *src, n, ps)</i> where <i>n</i> is some positive number, as long as this call succeeds, and then incrementing <i>dest</i> by one and <i>*src</i> by the number of bytes consumed. The conversion can stop for three reasons:</p>
<dl> 
<dt>•</dt> 
<dd>An invalid multibyte sequence has been encountered. In this case, <i>*src</i> is left pointing to the invalid multibyte sequence, <i>(size_t) -1</i> is returned, and <i>errno</i> is set to <b>EILSEQ</b>.</dd> 
<dt>•</dt> 
<dd><i>dsize</i> non-L'\0' wide characters have been stored at <i>dest</i>. In this case, <i>*src</i> is left pointing to the next multibyte sequence to be converted, and the number of wide characters written to <i>dest</i> is returned.</dd> 
<dt>•</dt> 
<dd>The multibyte string has been completely converted, including the terminating null wide character ('\0'), which has the side effect of bringing back <i>*ps</i> to the initial state. In this case, <i>*src</i> is set to NULL, and the number of wide characters written to <i>dest</i>, excluding the terminating null wide character, is returned.</dd>
</dl>
<p>If <i>dest</i> is NULL, <i>dsize</i> is ignored, and the conversion proceeds as above, except that the converted wide characters are not written out to memory, and that no length limit exists.</p>
<p>In both of the above cases, if <i>ps</i> is NULL, a static anonymous state known only to the <b>mbsrtowcs</b>() function is used instead.</p>
<p>In order to avoid the case 2 above, the programmer should make sure <i>dsize</i> is greater than or equal to <i>mbsrtowcs(NULL,src,0,ps)+1</i>.</p>
<p>The programmer must ensure that there is room for at least <i>dsize</i> wide characters at <i>dest</i>.</p>
<p>This function is a restartable version of <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The number of wide characters that make up the converted part of the wide-character string, not including the terminating null wide character. If an invalid multibyte sequence was encountered, <i>(size_t) -1</i> is returned, and <i>errno</i> set to <b>EILSEQ</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbsrtowcs ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mbsrtowcs/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbsrtowcs</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>Passing NULL as <i>ps</i> is not multithread safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-mbsnrtowcs/">mbsnrtowcs</a></b>(3), <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3)</p>
