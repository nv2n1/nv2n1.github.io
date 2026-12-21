---
title: "strcoll(3)"
name: "strcoll"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcoll/"
description: "strcoll – strings LC_COLLATE compare"
---

<p>strcoll – strings LC_COLLATE compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
int strcoll(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strcoll</b>() function compares the two strings <i>s1</i> and <i>s2</i>. It returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be less than, to match, or be greater than <i>s2</i>. The comparison is based on strings interpreted as appropriate for the program's current locale for category <b>LC_COLLATE</b>. (See <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3).)</p> <h2>RETURN VALUE</h2>
<p>The <b>strcoll</b>() function returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be less than, to match, or be greater than <i>s2</i>, when both are interpreted as appropriate for the current locale.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strcoll ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>In the <i>POSIX</i> or <i>C</i> locales <b>strcoll</b>() is equivalent to <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strxfrm/">strxfrm</a></b>(3)</p>
