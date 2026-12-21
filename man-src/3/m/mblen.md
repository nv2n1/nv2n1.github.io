---

title: "mblen(3)"
name: "mblen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mblen/"
description: "mblen – determine number of bytes in next multibyte character"
---

<p>mblen – determine number of bytes in next multibyte character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int mblen(size_t n;
          const char s[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>s</i> is not NULL, the <b>mblen</b>() function inspects at most <i>n</i> bytes of the multibyte string starting at <i>s</i> and extracts the next complete multibyte character. It uses a static anonymous shift state known only to the <b>mblen</b>() function. If the multibyte character is not the null wide character, it returns the number of bytes that were consumed from <i>s</i>. If the multibyte character is the null wide character, it returns 0.</p>
<p>If the <i>n</i> bytes starting at <i>s</i> do not contain a complete multibyte character, <b>mblen</b>() returns -1. This can happen even if <i>n</i> is greater than or equal to <i>MB_CUR_MAX</i>, if the multibyte string contains redundant shift sequences.</p>
<p>If the multibyte string starting at <i>s</i> contains an invalid multibyte sequence before the next complete character, <b>mblen</b>() also returns -1.</p>
<p>If <i>s</i> is NULL, the <b>mblen</b>() function resets the shift state, known to only this function, to the initial state, and returns nonzero if the encoding has nontrivial shift state, or zero if the encoding is stateless.</p> <h2>RETURN VALUE</h2>
<p>The <b>mblen</b>() function returns the number of bytes parsed from the multibyte sequence starting at <i>s</i>, if a non-null wide character was recognized. It returns 0, if a null wide character was recognized. It returns -1, if an invalid multibyte sequence was encountered or if it couldn't parse a complete multibyte character.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mblen ()</td> <td>Thread safety</td> <td>MT-Unsafe race</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The function <b><a href="/docs/linux/man/3-mbrlen/">mbrlen</a></b>(3) provides a better interface to the same functionality.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mblen</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbrlen/">mbrlen</a></b>(3)</p>
