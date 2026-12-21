---
title: "wcsncmp(3)"
name: "wcsncmp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsncmp/"
description: "wcsncmp – compare two fixed-size wide-character strings"
---

<p>wcsncmp – compare two fixed-size wide-character strings</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int wcsncmp(const wchar_t s1[], const wchar_t s2[], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsncmp</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strncmp/">strncmp</a></b>(3) function. It compares the wide-character string pointed to by <i>s1</i> and the wide-character string pointed to by <i>s2</i>, but at most <i>n</i> wide characters from each string. In each string, the comparison extends only up to the first occurrence of a null wide character (L'\0'), if any.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcsncmp</b>() function returns zero if the wide-character strings at <i>s1</i> and <i>s2</i>, truncated to at most length <i>n</i>, are equal. It returns an integer greater than zero if at the first differing position <i>i</i> (<i>i</i> &lt; <i>n</i>), the corresponding wide-character <i>s1[i]</i> is greater than <i>s2[i]</i>. It returns an integer less than zero if at the first differing position <i>i</i> (<i>i</i> &lt; <i>n</i>), the corresponding wide-character <i>s1[i]</i> is less than <i>s2[i]</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsncmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strncmp/">strncmp</a></b>(3), <b><a href="/docs/linux/man/3-wcsncasecmp/">wcsncasecmp</a></b>(3)</p>
