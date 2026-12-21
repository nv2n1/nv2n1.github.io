---
title: "uintptr_t(3)"
name: "uintptr_t"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uintptr_t/"
description: "intptr_t, uintptr_t – integer types wide enough to hold pointers"
---

<p>intptr_t, uintptr_t – integer types wide enough to hold pointers</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
typedef /* ... */ intptr_t;
typedef /* ... */ uintptr_t;
#define INTPTR_WIDTH  /* ... */
#define UINTPTR_WIDTH INTPTR_WIDTH
#define INTPTR_MAX    /*  2**(INTPTR_WIDTH - 1) - 1  */
#define INTPTR_MIN    /*  - 2**(INTPTR_WIDTH - 1)    */
#define UINTPTR_MAX   /*  2**UINTPTR_WIDTH - 1       */</code></pre><h2>DESCRIPTION</h2>
<p><i>intptr_t</i> is a signed integer type such that any valid (<i>void *</i>) value can be converted to this type and then converted back. It is capable of storing values in the range [<b>INTPTR_MIN</b>, <b>INTPTR_MAX</b>].</p>
<p><i>uintptr_t</i> is an unsigned integer type such that any valid (<i>void *</i>) value can be converted to this type and then converted back. It is capable of storing values in the range [<b>0</b>, <b>UINTPTR_MAX</b>].</p>
<p>The macros [<b>U</b>]<b>INTPTR_WIDTH</b> expand to the width in bits of these types.</p>
<p>The macros [<b>U</b>]<b>INTPTR_MAX</b> expand to the maximum value that these types can hold.</p>
<p>The macro <b>INTPTR_MIN</b> expands to the minimum value that <i>intptr_t</i> can hold.</p>
<p>The length modifiers for the [<i>u</i>]<i>intptr_t</i> types for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions are expanded by the macros <b>PRIdPTR</b>, <b>PRIiPTR</b>, and <b>PRIuPTR</b> (defined in <i>&lt;inttypes.h&gt;</i>); resulting commonly in <b>%&quot;PRIdPTR&quot;</b> or <b>%&quot;PRIiPTR&quot;</b> for printing <i>intptr_t</i> values. The length modifiers for the [<i>u</i>]<i>intptr_t</i> types for the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) family of functions are expanded by the macros <b>SCNdPTR</b>, <b>SCNiPTR</b>, and <b>SCNuPTR</b> (defined in <i>&lt;inttypes.h&gt;</i>); resulting commonly in <b>%&quot;SCNuPTR&quot;</b> for scanning <i>uintptr_t</i> values.</p> <h2>STANDARDS</h2>
<dl> 
<dt>[<i>u</i>]<i>intptr_t</i></dt> 
 
<dt>[<b>U</b>]<b>INTPTR_MAX</b></dt> 
 
<dt><b>INTPTR_MIN</b></dt> 
<dd>C23, POSIX.1-2024.</dd> 
<dt>[<b>U</b>]<b>INTPTR_WIDTH</b></dt> 
<dd>C23.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt>[<i>u</i>]<i>intptr_t</i></dt> 
<dd>SUSv2, C99, POSIX.1-2001 XSI.</dd> 
<dt>[<b>U</b>]<b>INTPTR_MAX</b></dt> 
 
<dt><b>INTPTR_MIN</b></dt> 
<dd>C99, POSIX.1-2001 XSI.</dd> 
<dt>[<b>U</b>]<b>INTPTR_WIDTH</b></dt> 
<dd>C23.</dd>
</dl> <h2>NOTES</h2>
<p>The following header also provides these types: <i>&lt;inttypes.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-intmax_t/">intmax_t</a></b>(3type), <b><a href="/docs/linux/man/3-void/">void</a></b>(3)</p>
