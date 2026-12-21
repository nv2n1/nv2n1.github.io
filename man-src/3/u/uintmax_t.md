---
title: "uintmax_t(3)"
name: "uintmax_t"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uintmax_t/"
description: "intmax_t, uintmax_t – greatest-width basic integer types"
---

<p>intmax_t, uintmax_t – greatest-width basic integer types</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
typedef /* ... */ intmax_t;
typedef /* ... */ uintmax_t;
#define INTMAX_WIDTH  /* ... */
#define UINTMAX_WIDTH INTMAX_WIDTH
#define INTMAX_MAX    /*  2**(INTMAX_WIDTH - 1) - 1  */
#define INTMAX_MIN    /*  - 2**(INTMAX_WIDTH - 1)    */
#define UINTMAX_MAX   /*  2**UINTMAX_WIDTH - 1       */
#define INTMAX_C(c)   c ## /* ... */
#define UINTMAX_C(c)  c ## /* ... */</code></pre><h2>DESCRIPTION</h2>
<p><i>intmax_t</i> is a signed integer type capable of representing any value of any basic signed integer type supported by the implementation. It is capable of storing values in the range [<b>INTMAX_MIN</b>, <b>INTMAX_MAX</b>].</p>
<p><i>uintmax_t</i> is an unsigned integer type capable of representing any value of any basic unsigned integer type supported by the implementation. It is capable of storing values in the range [<b>0</b>, <b>UINTMAX_MAX</b>].</p>
<p>The macros [<b>U</b>]<b>INTMAX_WIDTH</b> expand to the width in bits of these types.</p>
<p>The macros [<b>U</b>]<b>INTMAX_MAX</b> expand to the maximum value that these types can hold.</p>
<p>The macro <b>INTMAX_MIN</b> expands to the minimum value that <i>intmax_t</i> can hold.</p>
<p>The macros [<b>U</b>]<b>INTMAX_C</b>() expand their argument to an integer constant of type [<i>u</i>]<i>intmax_t</i>.</p>
<p>The length modifier for [<i>u</i>]<i>intmax_t</i> for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions is <b>j</b>; resulting commonly in <b>%jd</b>, <b>%ji</b>, <b>%ju</b>, or <b>%jx</b> for printing [<i>u</i>]<i>intmax_t</i> values.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The following header also provides these types: <i>&lt;inttypes.h&gt;</i>.</p> <h2>BUGS</h2>
<p>These types may not be as large as extended integer types, such as <i>__int128</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-int64_t/">int64_t</a></b>(3type), <b><a href="/docs/linux/man/3-intptr_t/">intptr_t</a></b>(3type), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-strtoimax/">strtoimax</a></b>(3)</p>
