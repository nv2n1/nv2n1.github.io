---
title: "wint_t(3)"
name: "wint_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wint_t/"
description: "wint_t, WEOF – integer type capable of storing any wchar_t or WEOF"
---

<p>wint_t, WEOF – integer type capable of storing any wchar_t or WEOF</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
typedef /* ... */  wint_t;
#define WEOF        /* ... */
#include &lt;stdint.h&gt;
#define WINT_WIDTH  /* ... */
#define WINT_MAX    /* ... */
#define WINT_MIN    /* ... */</code></pre><h2>DESCRIPTION</h2>
<p><i>wint_t</i> is a type used in functions that work with wide characters. It is capable of storing any valid <i><a href="/docs/linux/man/3-wchar_t/">wchar_t</a></i>(3type) or <b>WEOF</b>. It is an integer type.</p>
<p><b>WEOF</b> is used by wide-character functions to indicate the end of an input file or an error. It is of type <i>wint_t</i>.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><i>wint_t</i></dt> 
 
<dt><b>WEOF</b></dt> 
<dd>SUSv1, C99, POSIX.1-2001.</dd> 
<dt><b>WINT_MAX</b></dt> 
 
<dt><b>WINT_MIN</b></dt> 
<dd>C99, POSIX.1-2001.</dd>
</dl>
<p>The <b>WINT_WIDTH</b> macro was added in C23.</p> <h2>NOTES</h2>
<p>The following header also provides <i>wint_t</i> and <b>WEOF</b>: <i>&lt;wctype.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-wchar_t/">wchar_t</a></b>(3type), <b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3)</p>
