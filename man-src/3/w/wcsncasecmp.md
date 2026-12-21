---
title: "wcsncasecmp(3)"
name: "wcsncasecmp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsncasecmp/"
description: "wcscasecmp, wcsncasecmp – compare two wide-character strings, ignoring case"
---

<p>wcscasecmp, wcsncasecmp – compare two wide-character strings, ignoring case</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int wcscasecmp(const wchar_t *s1, const wchar_t *s2);
int wcsncasecmp(const wchar_t s1[], const wchar_t s2[], size_t n);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wcscasecmp(), wcsncasecmp():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcscasecmp</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a></b>(3) function. It compares the wide-character string pointed to by <i>s1</i> and the wide-character string pointed to by <i>s2</i>, ignoring case differences (<b><a href="/docs/linux/man/3-towupper/">towupper</a></b>(3), <b><a href="/docs/linux/man/3-towlower/">towlower</a></b>(3)).</p>
<p>The <b>wcsncasecmp</b>() function is similar (the wide-character equivalent of <b><a href="/docs/linux/man/3-strncasecmp/">strncasecmp</a></b>(3)), except that it compares no more than <i>n</i> wide characters of <i>s1</i> and <i>s2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcscasecmp</b>() and <b>wcsncasecmp</b>() functions return an integer less than, equal to, or greater than zero if <i>s1</i> is, after ignoring case, found to be less than, to match, or be greater than <i>s2</i>, respectively.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcscasecmp (), wcsncasecmp ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>NOTES</h2>
<p>The behavior of <b>wcscasecmp</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a></b>(3), <b><a href="/docs/linux/man/3-wcscmp/">wcscmp</a></b>(3)</p>
