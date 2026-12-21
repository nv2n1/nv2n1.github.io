---
title: "ungetwc(3)"
name: "ungetwc"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ungetwc/"
description: "ungetwc – push back a wide character onto a FILE stream"
---

<p>ungetwc – push back a wide character onto a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wint_t ungetwc(wint_t wc, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ungetwc</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-ungetc/">ungetc</a></b>(3) function. It pushes back a wide character onto <i>stream</i> and returns it.</p>
<p>If <i>wc</i> is <b>WEOF</b>, it returns <b>WEOF</b>. If <i>wc</i> is an invalid wide character, it sets <i>errno</i> to <b>EILSEQ</b> and returns <b>WEOF</b>.</p>
<p>If <i>wc</i> is a valid wide character, it is pushed back onto the stream and thus becomes available for future wide-character read operations. The file-position indicator is decremented by one or more. The end-of-file indicator is cleared. The backing storage of the file is not affected.</p>
<p>Note: <i>wc</i> need not be the last wide-character read from the stream; it can be any other valid wide character.</p>
<p>If the implementation supports multiple push-back operations in a row, the pushed-back wide characters will be read in reverse order; however, only one level of push-back is guaranteed.</p> <h2>RETURN VALUE</h2>
<p>The <b>ungetwc</b>() function returns <i>wc</i> when successful, or <b>WEOF</b> upon failure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ungetwc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>ungetwc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3)</p>
