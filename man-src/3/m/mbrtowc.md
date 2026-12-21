---

title: "mbrtowc(3)"
name: "mbrtowc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbrtowc/"
description: "mbrtowc – convert a multibyte sequence to a wide character"
---

<p>mbrtowc – convert a multibyte sequence to a wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t mbrtowc(size_t n;
               wchar_t *restrict pwc, const char s[restrict n],
               size_t n, mbstate_t *restrict ps);</code></pre><h2>DESCRIPTION</h2>
<p>The main case for this function is when <i>s</i> is not NULL and <i>pwc</i> is not NULL. In this case, the <b>mbrtowc</b>() function inspects at most <i>n</i> bytes of the multibyte string starting at <i>s</i>, extracts the next complete multibyte character, converts it to a wide character and stores it at <i>*pwc</i>. It updates the shift state <i>*ps</i>. If the converted wide character is not L'\0' (the null wide character), it returns the number of bytes that were consumed from <i>s</i>. If the converted wide character is L'\0', it resets the shift state <i>*ps</i> to the initial state and returns 0.</p>
<p>If the <i>n</i> bytes starting at <i>s</i> do not contain a complete multibyte character, <b>mbrtowc</b>() returns <i>(size_t) -2</i>. This can happen even if <i>n</i> &gt;= <i>MB_CUR_MAX</i>, if the multibyte string contains redundant shift sequences.</p>
<p>If the multibyte string starting at <i>s</i> contains an invalid multibyte sequence before the next complete character, <b>mbrtowc</b>() returns <i>(size_t) -1</i> and sets <i>errno</i> to <b>EILSEQ</b>. In this case, the effects on <i>*ps</i> are undefined.</p>
<p>A different case is when <i>s</i> is not NULL but <i>pwc</i> is NULL. In this case, the <b>mbrtowc</b>() function behaves as above, except that it does not store the converted wide character in memory.</p>
<p>A third case is when <i>s</i> is NULL. In this case, <i>pwc</i> and <i>n</i> are ignored. If the conversion state represented by <i>*ps</i> denotes an incomplete multibyte character conversion, the <b>mbrtowc</b>() function returns <i>(size_t) -1</i>, sets <i>errno</i> to <b>EILSEQ</b>, and leaves <i>*ps</i> in an undefined state. Otherwise, the <b>mbrtowc</b>() function puts <i>*ps</i> in the initial state and returns 0.</p>
<p>In all of the above cases, if <i>ps</i> is NULL, a static anonymous state known only to the <b>mbrtowc</b>() function is used instead. Otherwise, <i>*ps</i> must be a valid <i>mbstate_t</i> object. An <i>mbstate_t</i> object <i>a</i> can be initialized to the initial state by zeroing it, for example using</p>

<pre>memset(&amp;a, 0, sizeof(a));
</pre><h2>RETURN VALUE</h2>
<p>The <b>mbrtowc</b>() function returns the number of bytes parsed from the multibyte sequence starting at <i>s</i>, if a non-L'\0' wide character was recognized. It returns 0, if a L'\0' wide character was recognized. It returns <i>(size_t) -1</i> and sets <i>errno</i> to <b>EILSEQ</b>, if an invalid multibyte sequence was encountered. It returns <i>(size_t) -2</i> if the consumed <i>n</i> bytes form a valid partial character sequence; more subsequent data needs to be fed in.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbrtowc ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mbrtowc/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbrtowc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbsinit/">mbsinit</a></b>(3), <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3)</p>
