---
title: "uint64_t(3)"
name: "uint64_t"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uint64_t/"
description: "intN_t, int8_t, int16_t, int32_t, int64_t, uintN_t, uint8_t, uint16_t, uint32_t, uint64_t – fixed-width basic integer types"
---

<p>intN_t, int8_t, int16_t, int32_t, int64_t, uintN_t, uint8_t, uint16_t, uint32_t, uint64_t – fixed-width basic integer types</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
typedef /* ... */ int8_t;
typedef /* ... */ int16_t;
typedef /* ... */ int32_t;
typedef /* ... */ int64_t;
typedef /* ... */ uint8_t;
typedef /* ... */ uint16_t;
typedef /* ... */ uint32_t;
typedef /* ... */ uint64_t;
#define INT8_WIDTH   8
#define INT16_WIDTH  16
#define INT32_WIDTH  32
#define INT64_WIDTH  64
#define UINT8_WIDTH  8
#define UINT16_WIDTH 16
#define UINT32_WIDTH 32
#define UINT64_WIDTH 64
#define INT8_MAX     /*  2**(INT8_WIDTH - 1) - 1   */
#define INT16_MAX    /*  2**(INT16_WIDTH - 1) - 1  */
#define INT32_MAX    /*  2**(INT32_WIDTH - 1) - 1  */
#define INT64_MAX    /*  2**(INT64_WIDTH - 1) - 1  */
#define INT8_MIN     /*  - 2**(INT8_WIDTH - 1)     */
#define INT16_MIN    /*  - 2**(INT16_WIDTH - 1)    */
#define INT32_MIN    /*  - 2**(INT32_WIDTH - 1)    */
#define INT64_MIN    /*  - 2**(INT64_WIDTH - 1)    */
#define UINT8_MAX    /*  2**INT8_WIDTH - 1         */
#define UINT16_MAX   /*  2**INT16_WIDTH - 1        */
#define UINT32_MAX   /*  2**INT32_WIDTH - 1        */
#define UINT64_MAX   /*  2**INT64_WIDTH - 1        */
#define INT8_C(c)    c ## /* ... */
#define INT16_C(c)   c ## /* ... */
#define INT32_C(c)   c ## /* ... */
#define INT64_C(c)   c ## /* ... */
#define UINT8_C(c)   c ## /* ... */
#define UINT16_C(c)  c ## /* ... */
#define UINT32_C(c)  c ## /* ... */
#define UINT64_C(c)  c ## /* ... */</code></pre><h2>DESCRIPTION</h2>
<p><i>int</i>N<i>_t</i> are signed integer types of a fixed width of exactly N bits, <i>N</i> being the value specified in its type name. They are be capable of storing values in the range [<b>INT</b><i>N</i><b>_MIN</b>, <b>INT</b><i>N</i><b>_MAX</b>], substituting <i>N</i> by the appropriate number.</p>
<p><i>uint</i>N<i>_t</i> are unsigned integer types of a fixed width of exactly N bits, N being the value specified in its type name. They are capable of storing values in the range [<b>0</b>, <b>UINT</b><i>N</i><b>_MAX</b>], substituting <i>N</i> by the appropriate number.</p>
<p>According to POSIX, [<i>u</i>]<i>int8_t</i>, [<i>u</i>]<i>int16_t</i>, and [<i>u</i>]<i>int32_t</i> are required; [<i>u</i>]<i>int64_t</i> are only required in implementations that provide integer types with width 64; and all other types of this form are optional.</p>
<p>The macros [<b>U</b>]<b>INT</b><i>N</i><b>_WIDTH</b> expand to the width in bits of these types (<i>N</i>).</p>
<p>The macros [<b>U</b>]<b>INT</b><i>N</i><b>_MAX</b> expand to the maximum value that these types can hold.</p>
<p>The macros <b>INT</b><i>N</i><b>_MIN</b> expand to the minimum value that these types can hold.</p>
<p>The macros [<b>U</b>]<b>INT</b><i>N</i><b>_C</b>() expand their argument to an integer constant of type [<i>u</i>]<i>int</i>N<i>_t</i>.</p>
<p>The length modifiers for the [<i>u</i>]<i>int</i>N<i>_t</i> types for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions are <b>w</b><i>N</i>, resulting for example in <b>%w64d</b> or <b>%w64i</b> for printing or scanning <i>int64_t</i> values.</p> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt>[<i>u</i>]<i>int</i>N<i>_t</i></dt> 
<dd>C99, SUSv2, POSIX.1-2001.</dd> 
<dt>[<b>U</b>]<b>INT</b><i>N</i><b>_MAX</b></dt> 
 
<dt><b>INT</b><i>N</i><b>_MIN</b></dt> 
 
<dt>[<b>U</b>]<b>INT</b><i>N</i><b>_C</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd> 
<dt>[<b>U</b>]<b>INT</b><i>N</i><b>_WIDTH</b></dt> 
<dd>C23.</dd>
</dl>
<p>Initially, SUSv2 did not include <i>&lt;stdint.h&gt;</i> as a standard header. The [<i>u</i>]<i>int</i>N<i>_t</i> types were instead defined in <i>&lt;inttypes.h&gt;</i>. This was remedied in POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The following header also provides these types: <i>&lt;inttypes.h&gt;</i>. <i>&lt;arpa/inet.h&gt;</i> also provides <i>uint16_t</i> and <i>uint32_t</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-intmax_t/">intmax_t</a></b>(3type), <b><a href="/docs/linux/man/3-intptr_t/">intptr_t</a></b>(3type), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
