---

title: "iswctype(3)"
name: "iswctype"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iswctype/"
description: "iswctype – wide-character classification"
---

<p>iswctype – wide-character classification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
int iswctype(wint_t wc, wctype_t desc);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>wc</i> is a wide character having the character property designated by <i>desc</i> (or in other words: belongs to the character class designated by <i>desc</i>), then the <b>iswctype</b>() function returns nonzero. Otherwise, it returns zero. If <i>wc</i> is <b>WEOF</b>, zero is returned.</p>
<p><i>desc</i> must be a character property descriptor returned by the <b><a href="/docs/linux/man/3-wctype/">wctype</a></b>(3) function.</p> <h2>RETURN VALUE</h2>
<p>The <b>iswctype</b>() function returns nonzero if the <i>wc</i> has the designated property. Otherwise, it returns 0.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iswctype ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>iswctype</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswalnum/">iswalnum</a></b>(3), <b><a href="/docs/linux/man/3-iswalpha/">iswalpha</a></b>(3), <b><a href="/docs/linux/man/3-iswblank/">iswblank</a></b>(3), <b><a href="/docs/linux/man/3-iswcntrl/">iswcntrl</a></b>(3), <b><a href="/docs/linux/man/3-iswdigit/">iswdigit</a></b>(3), <b><a href="/docs/linux/man/3-iswgraph/">iswgraph</a></b>(3), <b><a href="/docs/linux/man/3-iswlower/">iswlower</a></b>(3), <b><a href="/docs/linux/man/3-iswprint/">iswprint</a></b>(3), <b><a href="/docs/linux/man/3-iswpunct/">iswpunct</a></b>(3), <b><a href="/docs/linux/man/3-iswspace/">iswspace</a></b>(3), <b><a href="/docs/linux/man/3-iswupper/">iswupper</a></b>(3), <b><a href="/docs/linux/man/3-iswxdigit/">iswxdigit</a></b>(3), <b><a href="/docs/linux/man/3-wctype/">wctype</a></b>(3)</p>
