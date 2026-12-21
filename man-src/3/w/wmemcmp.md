---
title: "wmemcmp(3)"
name: "wmemcmp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wmemcmp/"
description: "wmemcmp – compare two arrays of wide-characters"
---

<p>wmemcmp – compare two arrays of wide-characters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int wmemcmp(size_t n;
            const wchar_t s1[n], const wchar_t s2[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wmemcmp</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3) function. It compares the <i>n</i> wide-characters starting at <i>s1</i> and the <i>n</i> wide-characters starting at <i>s2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wmemcmp</b>() function returns zero if the wide-character arrays of size <i>n</i> at <i>s1</i> and <i>s2</i> are equal. It returns an integer greater than zero if at the first differing position <i>i</i> (<i>i</i> &lt; <i>n</i>), the corresponding wide-character <i>s1[i]</i> is greater than <i>s2[i]</i>. It returns an integer less than zero if at the first differing position <i>i</i> (<i>i</i> &lt; <i>n</i>), the corresponding wide-character <i>s1[i]</i> is less than <i>s2[i]</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wmemcmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-wcscmp/">wcscmp</a></b>(3)</p>
