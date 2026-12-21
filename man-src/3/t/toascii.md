---
title: "toascii(3)"
name: "toascii"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toascii/"
description: "toascii – convert character to ASCII"
---

<p>toascii – convert character to ASCII</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
[[deprecated]] int toascii(int c);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>toascii():</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>toascii</b>() converts <i>c</i> to a 7-bit <i>unsigned char</i> value that fits into the ASCII character set, by clearing the high-order bits.</p> <h2>RETURN VALUE</h2>
<p>The value returned is that of the converted character.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>toascii ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SVr4, BSD, POSIX.1-2001. Obsolete in POSIX.1-2008, noting that it cannot be used portably in a localized application.</p> <h2>BUGS</h2>
<p>Many people will be unhappy if you use this function. This function will convert accented letters into random characters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isascii/">isascii</a></b>(3), <b><a href="/docs/linux/man/3-tolower/">tolower</a></b>(3), <b><a href="/docs/linux/man/3-toupper/">toupper</a></b>(3)</p>
