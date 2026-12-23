---
title: "wchar_t(3)"
name: "wchar_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wchar_t/"
description: "wchar_t – wide-character type"
---

<p>wchar_t – wide-character type</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
typedef /* ... */  wchar_t;
#include &lt;stdint.h&gt;
#define WCHAR_WIDTH  /* ... */
#define WCHAR_MAX    /* ... */
#define WCHAR_MIN    /* ... */</code></pre><h2>DESCRIPTION</h2>
<p><i>wchar_t</i> is a type used for storing a wide character. It is an integer type.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><i>wchar_t</i></dt> 
<dd>SUSv1, C99, POSIX.1-2001.</dd> 
<dt><b>WCHAR_MAX</b></dt> 
 
<dt><b>WCHAR_MIN</b></dt> 
<dd>SUSv2, C99, POSIX.1-2001.</dd>
</dl>
<p>The <b>WCHAR_WIDTH</b> macro was added in C23.</p> <h2>NOTES</h2>
<p>The following headers also provide this type: <i>&lt;inttypes.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, <i>&lt;wchar.h&gt;</i>, <i>&lt;wctype.h&gt;</i>.</p>
<p>The following header also provides these macros: <i>&lt;wchar.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>wint_t</b>(3type), <b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3)</p>
