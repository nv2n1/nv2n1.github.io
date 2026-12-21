---
title: "mb_len_max(3)"
name: "mb_len_max"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mb_len_max/"
description: "mb_len_max – maximum multibyte length of a character across all locales"
---

<p>MB_LEN_MAX – maximum multibyte length of a character across all locales</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;limits.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>MB_LEN_MAX</b> macro is the maximum number of bytes needed to represent a single wide character, in any of the supported locales.</p> <h2>RETURN VALUE</h2>
<p>A constant integer greater than zero.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The entities <b>MB_LEN_MAX</b> and <i>sizeof(wchar_t)</i> are totally unrelated. In glibc, <b>MB_LEN_MAX</b> is typically 16 (6 in glibc versions earlier than 2.2), while <i>sizeof(wchar_t)</i> is 4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mb_cur_max/">MB_CUR_MAX</a></b>(3)</p>
