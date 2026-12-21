---

title: "mbrlen(3)"
name: "mbrlen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbrlen/"
description: "mbrlen – determine number of bytes in next multibyte character"
---

<p>mbrlen – determine number of bytes in next multibyte character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t mbrlen(size_t n;
              const char s[restrict n], size_t n,
              mbstate_t *restrict ps);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mbrlen</b>() function inspects at most <i>n</i> bytes of the multibyte string starting at <i>s</i> and extracts the next complete multibyte character. It updates the shift state <i>*ps</i>. If the multibyte character is not the null wide character, it returns the number of bytes that were consumed from <i>s</i>. If the multibyte character is the null wide character, it resets the shift state <i>*ps</i> to the initial state and returns 0.</p>
<p>If the <i>n</i> bytes starting at <i>s</i> do not contain a complete multibyte character, <b>mbrlen</b>() returns <i>(size_t) -2</i>. This can happen even if <i>n</i> &gt;= <i>MB_CUR_MAX</i>, if the multibyte string contains redundant shift sequences.</p>
<p>If the multibyte string starting at <i>s</i> contains an invalid multibyte sequence before the next complete character, <b>mbrlen</b>() returns <i>(size_t) -1</i> and sets <i>errno</i> to <b>EILSEQ</b>. In this case, the effects on <i>*ps</i> are undefined.</p>
<p>If <i>ps</i> is NULL, a static anonymous state known only to the <b>mbrlen</b>() function is used instead.</p> <h2>RETURN VALUE</h2>
<p>The <b>mbrlen</b>() function returns the number of bytes parsed from the multibyte sequence starting at <i>s</i>, if a non-null wide character was recognized. It returns 0, if a null wide character was recognized. It returns <i>(size_t) -1</i> and sets <i>errno</i> to <b>EILSEQ</b>, if an invalid multibyte sequence was encountered. It returns <i>(size_t) -2</i> if it couldn't parse a complete multibyte character, meaning that <i>n</i> should be increased.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbrlen ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mbrlen/!ps</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbrlen</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3)</p>
