---
title: "mb_cur_max(3)"
name: "mb_cur_max"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mb_cur_max/"
description: "mb_cur_max – maximum length of a multibyte character in the current locale"
---

<p>MB_CUR_MAX – maximum length of a multibyte character in the current locale</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>MB_CUR_MAX</b> macro defines an integer expression giving the maximum number of bytes needed to represent a single wide character in the current locale. This value is locale dependent and therefore not a compile-time constant.</p> <h2>RETURN VALUE</h2>
<p>An integer in the range [1, <b>MB_LEN_MAX</b>]. The value 1 denotes traditional 8-bit encoded characters.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mb_len_max/">MB_LEN_MAX</a></b>(3), <b><a href="/docs/linux/man/3-mblen/">mblen</a></b>(3), <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3), <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3), <b><a href="/docs/linux/man/3-wcstombs/">wcstombs</a></b>(3), <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3)</p>
