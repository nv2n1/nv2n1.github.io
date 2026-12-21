---
title: "wcrtomb(3)"
name: "wcrtomb"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcrtomb/"
description: "wcrtomb – convert a wide character to a multibyte sequence"
---

<p>wcrtomb – convert a wide character to a multibyte sequence</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcrtomb(char *restrict s, wchar_t wc, mbstate_t *restrict ps);</code></pre><h2>DESCRIPTION</h2>
<p>The main case for this function is when <i>s</i> is not NULL and <i>wc</i> is not a null wide character (L'\0'). In this case, the <b>wcrtomb</b>() function converts the wide character <i>wc</i> to its multibyte representation and stores it at the beginning of the character array pointed to by <i>s</i>. It updates the shift state <i>*ps</i>, and returns the length of said multibyte representation, that is, the number of bytes written at <i>s</i>.</p>
<p>A different case is when <i>s</i> is not NULL, but <i>wc</i> is a null wide character (L'\0'). In this case, the <b>wcrtomb</b>() function stores at the character array pointed to by <i>s</i> the shift sequence needed to bring <i>*ps</i> back to the initial state, followed by a '\0' byte. It updates the shift state <i>*ps</i> (i.e., brings it into the initial state), and returns the length of the shift sequence plus one, that is, the number of bytes written at <i>s</i>.</p>
<p>A third case is when <i>s</i> is NULL. In this case, <i>wc</i> is ignored, and the function effectively returns</p>

<pre>wcrtomb(buf, L'\0', ps)
</pre><p>where <i>buf</i> is an internal anonymous buffer.</p>
<p>In all of the above cases, if <i>ps</i> is NULL, a static anonymous state known only to the <b>wcrtomb</b>() function is used instead.</p>
<p>At most <b>MB_CUR_MAX</b> bytes will be written at <i>s</i>. The programmer must ensure that there is enough room to store the multibyte sequence at <i>s</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcrtomb</b>() function returns the number of bytes that have been or would have been written to the byte array at <i>s</i>. If <i>wc</i> can not be represented as a multibyte sequence (according to the current locale), <i>(size_t) -1</i> is returned, and <i>errno</i> set to <b>EILSEQ</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcrtomb ()</td> <td>Thread safety</td> <td>MT-Unsafe race:wcrtomb/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wcrtomb</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>Passing NULL as <i>ps</i> is not multithread safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3)</p>
