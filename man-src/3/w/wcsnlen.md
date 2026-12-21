---
title: "wcsnlen(3)"
name: "wcsnlen"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsnlen/"
description: "wcsnlen – determine the length of a fixed-size wide-character string"
---

<p>wcsnlen – determine the length of a fixed-size wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcsnlen(const wchar_t s[], size_t maxlen);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wcsnlen():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsnlen</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strnlen/">strnlen</a></b>(3) function. It returns the number of wide-characters in the string pointed to by <i>s</i>, not including the terminating null wide character (L'\0'), but at most <i>maxlen</i> wide characters (note: this parameter is not a byte count). In doing this, <b>wcsnlen</b>() looks at only the first <i>maxlen</i> wide characters at <i>s</i> and never beyond <i>s[maxlen-1]</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>wcsnlen</b>() function returns <i>wcslen(s)</i>, if that is less than <i>maxlen</i>, or <i>maxlen</i> if there is no null wide character among the first <i>maxlen</i> wide characters pointed to by <i>s</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsnlen ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strnlen/">strnlen</a></b>(3), <b><a href="/docs/linux/man/3-wcslen/">wcslen</a></b>(3)</p>
