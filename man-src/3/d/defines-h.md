---
title: "Defines.h(3)"
name: "defines-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-defines-h/"
description: "include/Zycore/Defines.h"
---

<p>include/Zycore/Defines.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYAN_MACRO_CONCAT(x, y)
#define ZYAN_MACRO_CONCAT_EXPAND(x, y)
#define ZYAN_UNKNOWN_COMPILER
#define ZYAN_UNKNOWN_PLATFORM
#define ZYAN_USER
#define ZYAN_RELEASE
#define ZYAN_DEPRECATED
#define ZYAN_DLLEXPORT
#define ZYAN_DLLIMPORT
#define ZYCORE_EXPORT ZYAN_DLLIMPORT
#define ZYCORE_NO_EXPORT
#define ZYAN_NO_SANITIZE(what)
#define ZYAN_INLINE static inline
#define ZYAN_NOINLINE
#define ZYAN_ASSERT(condition)
#define ZYAN_STATIC_ASSERT(x)
#define ZYAN_UNREACHABLE for(;;)
#define ZYAN_UNUSED(x)
#define ZYAN_FALLTHROUGH
#define ZYAN_BITFIELD(x)
#define ZYAN_REQUIRES_LIBC
#define ZYAN_PRINTF_ATTR(format_index, first_to_check)
#define ZYAN_WPRINTF_ATTR(format_index, first_to_check)
#define ZYAN_ARRAY_LENGTH(a)
#define ZYAN_MIN(a, b)
#define ZYAN_MAX(a, b)
#define ZYAN_ABS(a)
#define ZYAN_IS_POWER_OF_2(x)
#define ZYAN_IS_ALIGNED_TO(x, align)
#define ZYAN_ALIGN_UP(x, align)
#define ZYAN_ALIGN_DOWN(x, align)
#define ZYAN_DIV64(n, divisor)
#define ZYAN_NEEDS_BIT(n, b)
#define ZYAN_BITS_TO_REPRESENT(n)</code></pre><h2>Detailed Description</h2>
<p>General helper and platform detection macros.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_ABS( a)</h3>
<p><b>Value:</b></p>
<pre>(((a) &lt; 0) ? -(a) : (a))</pre>

<p>Returns the absolute value of a.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The value.</p>
<p><b>Returns</b></p>
<p>The absolute value of a.</p> <h3>#define ZYAN_ALIGN_DOWN( x, align)</h3>
<p><b>Value:</b></p>
<pre>(((x) - 1) &amp; ~((align) - 1))</pre>

<p>Aligns the value to the nearest given alignment boundary (by rounding it down).</p>

<p><b>Parameters</b></p>
<p><i>x</i> The value.
<br/>
<i>align</i> The desired alignment.</p>
<p><b>Returns</b></p>
<p>The aligned value.</p>
<p>Note that this macro only works for powers of 2.</p> <h3>#define ZYAN_ALIGN_UP( x, align)</h3>
<p><b>Value:</b></p>
<pre>(((x) + (align) - 1) &amp; ~((align) - 1))</pre>

<p>Aligns the value to the nearest given alignment boundary (by rounding it up).</p>

<p><b>Parameters</b></p>
<p><i>x</i> The value.
<br/>
<i>align</i> The desired alignment.</p>
<p><b>Returns</b></p>
<p>The aligned value.</p>
<p>Note that this macro only works for powers of 2.</p> <h3>#define ZYAN_ARRAY_LENGTH( a)</h3>
<p><b>Value:</b></p>
<pre>(sizeof(a) / sizeof((a)[0]))</pre>

<p>Returns the length (number of elements) of an array.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The name of the array.</p>
<p><b>Returns</b></p>
<p>The number of elements of the given array.</p> <h3>#define ZYAN_ASSERT( condition)</h3>
<p><b>Value:</b></p>
<pre>assert(condition)</pre>

<p>Runtime debug assertion.</p> <h3>#define ZYAN_BITFIELD( x)</h3>
<p><b>Value:</b></p>
<pre>: x</pre>

<p>Declares a bitfield.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The size (in bits) of the bitfield.</p> <h3>#define ZYAN_BITS_TO_REPRESENT( n)</h3>
<p><b>Value:</b></p>
<pre>    ( \
        ZYAN_NEEDS_BIT(n,  0) + ZYAN_NEEDS_BIT(n,  1) + \
        ZYAN_NEEDS_BIT(n,  2) + ZYAN_NEEDS_BIT(n,  3) + \
        ZYAN_NEEDS_BIT(n,  4) + ZYAN_NEEDS_BIT(n,  5) + \
        ZYAN_NEEDS_BIT(n,  6) + ZYAN_NEEDS_BIT(n,  7) + \
        ZYAN_NEEDS_BIT(n,  8) + ZYAN_NEEDS_BIT(n,  9) + \
        ZYAN_NEEDS_BIT(n, 10) + ZYAN_NEEDS_BIT(n, 11) + \
        ZYAN_NEEDS_BIT(n, 12) + ZYAN_NEEDS_BIT(n, 13) + \
        ZYAN_NEEDS_BIT(n, 14) + ZYAN_NEEDS_BIT(n, 15) + \
        ZYAN_NEEDS_BIT(n, 16) + ZYAN_NEEDS_BIT(n, 17) + \
        ZYAN_NEEDS_BIT(n, 18) + ZYAN_NEEDS_BIT(n, 19) + \
        ZYAN_NEEDS_BIT(n, 20) + ZYAN_NEEDS_BIT(n, 21) + \
        ZYAN_NEEDS_BIT(n, 22) + ZYAN_NEEDS_BIT(n, 23) + \
        ZYAN_NEEDS_BIT(n, 24) + ZYAN_NEEDS_BIT(n, 25) + \
        ZYAN_NEEDS_BIT(n, 26) + ZYAN_NEEDS_BIT(n, 27) + \
        ZYAN_NEEDS_BIT(n, 28) + ZYAN_NEEDS_BIT(n, 29) + \
        ZYAN_NEEDS_BIT(n, 30) + ZYAN_NEEDS_BIT(n, 31)   \
    )</pre>

 <h3>#define ZYAN_DIV64( n, divisor)</h3>
<p><b>Value:</b></p>
<pre>(n /= divisor)</pre>

<p>Divide the 64bit integer value by the given divisor.</p>

<p><b>Parameters</b></p>
<p><i>n</i> Variable containing the dividend that will be updated with the result of the division.
<br/>
<i>divisor</i> The divisor.</p> <h3>#define ZYAN_FALLTHROUGH</h3>
<p>Intentional fallthrough.</p> <h3>#define ZYAN_IS_ALIGNED_TO( x, align)</h3>
<p><b>Value:</b></p>
<pre>(((x) &amp; ((align) - 1)) == 0)</pre>

<p>Checks, if the given value is properly aligned.</p>

<p>Note that this macro only works for powers of 2.</p> <h3>#define ZYAN_IS_POWER_OF_2( x)</h3>
<p><b>Value:</b></p>
<pre>(((x) &amp; ((x) - 1)) == 0)</pre>

<p>Checks, if the given value is a power of 2.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The value.</p>
<p><b>Returns</b></p>
<p>ZYAN_TRUE, if the given value is a power of 2 or ZYAN_FALSE, if not.</p>
<p>Note that this macro always returns ZYAN_TRUE for x == 0.</p> <h3>#define ZYAN_MACRO_CONCAT( x, y)</h3>
<p><b>Value:</b></p>
<pre>x ## y</pre>

<p>Concatenates two values using the stringify operator (##).</p>

<p><b>Parameters</b></p>
<p><i>x</i> The first value.
<br/>
<i>y</i> The second value.</p>
<p><b>Returns</b></p>
<p>The combined string of the given values.</p> <h3>#define ZYAN_MACRO_CONCAT_EXPAND( x, y)</h3>
<p><b>Value:</b></p>
<pre>ZYAN_MACRO_CONCAT(x, y)</pre>

<p>Concatenates two values using the stringify operator (##) and expands the value to be used in another macro.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The first value.
<br/>
<i>y</i> The second value.</p>
<p><b>Returns</b></p>
<p>The combined string of the given values.</p> <h3>#define ZYAN_MAX( a, b)</h3>
<p><b>Value:</b></p>
<pre>(((a) &gt; (b)) ? (a) : (b))</pre>

<p>Returns the bigger value of a or b.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The first value.
<br/>
<i>b</i> The second value.</p>
<p><b>Returns</b></p>
<p>The bigger value of a or b.</p> <h3>#define ZYAN_MIN( a, b)</h3>
<p><b>Value:</b></p>
<pre>(((a) &lt; (b)) ? (a) : (b))</pre>

<p>Returns the smaller value of a or b.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The first value.
<br/>
<i>b</i> The second value.</p>
<p><b>Returns</b></p>
<p>The smaller value of a or b.</p> <h3>#define ZYAN_NEEDS_BIT( n, b)</h3>
<p><b>Value:</b></p>
<pre>(((unsigned long)(n) &gt;&gt; (b)) &gt; 0)</pre>

 <h3>#define ZYAN_PRINTF_ATTR( format_index, first_to_check)</h3>
<p>Decorator for printf-style functions.</p>

<p><b>Parameters</b></p>
<p><i>format_index</i> The 1-based index of the format string parameter.
<br/>
<i>first_to_check</i> The 1-based index of the format arguments parameter.</p> <h3>#define ZYAN_REQUIRES_LIBC</h3>
<p>Marks functions that require libc (cannot be used with ZYAN_NO_LIBC).</p> <h3>#define ZYAN_STATIC_ASSERT( x)</h3>
<p><b>Value:</b></p>
<pre>        typedef int ZYAN_MACRO_CONCAT_EXPAND(ZYAN_SASSERT_, __COUNTER__) [(x) ? 1 : -1]</pre>

<p>Compiler-time assertion.</p> <h3>#define ZYAN_UNREACHABLE for(;;)</h3>
<p>Marks the current code path as unreachable.</p> <h3>#define ZYAN_UNUSED( x)</h3>
<p><b>Value:</b></p>
<pre>(void)(x)</pre>

<p>Marks the specified parameter as unused.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The name of the unused parameter.</p> <h3>#define ZYAN_WPRINTF_ATTR( format_index, first_to_check)</h3>
<p>Decorator for wprintf-style functions.</p>

<p><b>Parameters</b></p>
<p><i>format_index</i> The 1-based index of the format string parameter.
<br/>
<i>first_to_check</i> The 1-based index of the format arguments parameter.</p> <h3>#define ZYCORE_EXPORT ZYAN_DLLIMPORT</h3>
<p>Symbol is exported in shared library builds.</p> <h3>#define ZYCORE_NO_EXPORT</h3>
<p>Symbol is not exported and for internal use only.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
