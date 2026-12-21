---
title: "strcasecmp(3)"
name: "strcasecmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcasecmp/"
description: "strcasecmp – strings case-insensitive compare"
---

<p>strcasecmp – strings case-insensitive compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;
int strcasecmp(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strcasecmp</b>() function performs a byte-by-byte comparison of the strings <i>s1</i> and <i>s2</i>, ignoring the case of the characters. It returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be less than, to match, or be greater than <i>s2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>strcasecmp</b>() function returns an integer less than, equal to, or greater than zero if <i>s1</i> is, after ignoring case, found to be less than, to match, or be greater than <i>s2</i>, respectively.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strcasecmp ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>4.4BSD, POSIX.1-2001.</p>
<p><b>strcasecmp</b>() first appeared in 4.4BSD, where it was declared in <i>&lt;string.h&gt;</i>. Thus, for reasons of historical compatibility, the glibc <i>&lt;string.h&gt;</i> header file also declares this function, if the <b>_DEFAULT_SOURCE</b> (or, in glibc 2.19 and earlier, <b>_BSD_SOURCE</b>) feature test macro is defined.</p>
<p>The POSIX.1-2008 standard says of this function:</p>

<p>When the <b>LC_CTYPE</b> category of the locale being used is from the POSIX locale, these functions shall behave as if the strings had been converted to lowercase and then a byte comparison performed. Otherwise, the results are unspecified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-wcscasecmp/">wcscasecmp</a></b>(3)</p>
