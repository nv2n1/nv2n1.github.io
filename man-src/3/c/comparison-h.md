---
title: "Comparison.h(3)"
name: "comparison-h"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comparison-h/"
description: "include/Zycore/Comparison.h"
---

<p>include/Zycore/Comparison.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Defines.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYAN_DECLARE_EQUALITY_COMPARISON(name, type)
#define ZYAN_DECLARE_EQUALITY_COMPARISON_FOR_FIELD(name, type, field_name)
#define ZYAN_DECLARE_COMPARISON(name, type)
#define ZYAN_DECLARE_COMPARISON_FOR_FIELD(name, type, field_name)</code></pre><h3>Typedefs</h3><pre><code>typedef ZyanBool(* ZyanEqualityComparison) (const void *left, const void *right)
typedef ZyanI32(* ZyanComparison) (const void *left, const void *right)</code></pre><h3>Functions</h3><p>ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsPointer, void *const) ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON(ZyanEqualsBool ZYAN_INLINE ZyanBool ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsNumeric8, ZyanU8) ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON(ZyanEqualsNumeric16 ZYAN_INLINE ZyanBool ZYAN_INLINE ZyanU16 ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsNumeric32, ZyanU32) ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON(ZyanEqualsNumeric64 ZYAN_INLINE ZyanBool ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanComparePointer, void *const) ZYAN_INLINE ZYAN_DECLARE_COMPARISON(ZyanCompareBool ZYAN_INLINE ZyanBool ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE ZyanBool ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanCompareNumeric8, ZyanU8) ZYAN_INLINE ZYAN_DECLARE_COMPARISON(ZyanCompareNumeric16 ZYAN_INLINE ZyanBool ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE ZyanBool ZYAN_INLINE ZyanU16 ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanCompareNumeric32, ZyanU32) ZYAN_INLINE ZYAN_DECLARE_COMPARISON(ZyanCompareNumeric64</p><h2>Detailed Description</h2>
<p>Defines prototypes of general-purpose comparison functions.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_DECLARE_COMPARISON( name, type)</h3>
<p><b>Value:</b></p>
<pre>    ZyanI32 name(const type* left, const type* right) \
    { \
        ZYAN_ASSERT(left); \
        ZYAN_ASSERT(right); \
        \
        if (*left &lt; *right) \
        { \
            return -1; \
        } \
        if (*left &gt; *right) \
        { \
            return  1; \
        } \
        return 0; \
    }</pre>

<p>Declares a generic comparison function for an integral data-type.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the function.
<br/>
<i>type</i> The name of the integral data-type.</p> <h3>#define ZYAN_DECLARE_COMPARISON_FOR_FIELD( name, type, field_name)</h3>
<p><b>Value:</b></p>
<pre>    ZyanI32 name(const type* left, const type* right) \
    { \
        ZYAN_ASSERT(left); \
        ZYAN_ASSERT(right); \
        \
        if (left-&gt;field_name &lt; right-&gt;field_name) \
        { \
            return -1; \
        } \
        if (left-&gt;field_name &gt; right-&gt;field_name) \
        { \
            return  1; \
        } \
        return 0; \
    }</pre>

<p>Declares a generic comparison function that compares a single integral data-type field of a struct.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the function.
<br/>
<i>type</i> The name of the integral data-type.
<br/>
<i>field_name</i> The name of the struct field.</p> <h3>#define ZYAN_DECLARE_EQUALITY_COMPARISON( name, type)</h3>
<p><b>Value:</b></p>
<pre>    ZyanBool name(const type* left, const type* right) \
    { \
        ZYAN_ASSERT(left); \
        ZYAN_ASSERT(right); \
        \
        return (*left == *right) ? ZYAN_TRUE : ZYAN_FALSE; \
    }</pre>

<p>Declares a generic equality comparison function for an integral data-type.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the function.
<br/>
<i>type</i> The name of the integral data-type.</p> <h3>#define ZYAN_DECLARE_EQUALITY_COMPARISON_FOR_FIELD( name, type, field_name)</h3>
<p><b>Value:</b></p>
<pre>    ZyanBool name(const type* left, const type* right) \
    { \
        ZYAN_ASSERT(left); \
        ZYAN_ASSERT(right); \
        \
        return (left-&gt;field_name == right-&gt;field_name) ? ZYAN_TRUE : ZYAN_FALSE; \
    }</pre>

<p>Declares a generic equality comparison function that compares a single integral data-type field of a struct.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the function.
<br/>
<i>type</i> The name of the integral data-type.
<br/>
<i>field_name</i> The name of the struct field.</p> <h2>Typedef Documentation</h2> <h3>typedef ZyanI32(* ZyanComparison) (const void *left, const void *right)</h3>
<p>Defines the <b>ZyanComparison</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first element.
<br/>
<i>right</i> A pointer to the second element.</p>
<p><b>Returns</b></p>
<p>This function should return values in the following range: left == right -&gt; result == 0 left &lt; right -&gt; result &lt; 0 left &gt; right -&gt; result &gt; 0</p> <h3>typedef <b>ZyanBool</b>(* ZyanEqualityComparison) (const void *left, const void *right)</h3>
<p>Defines the <b>ZyanEqualityComparison</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first element.
<br/>
<i>right</i> A pointer to the second element.</p>
<p><b>Returns</b></p>
<p>This function should return ZYAN_TRUE if the left element equals the right one or ZYAN_FALSE, if not.</p> <h2>Function Documentation</h2> <h3>ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZyanU16 ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanCompareNumeric32 , ZyanU32 )</h3>
<p>Defines a default comparison function for 32-bit numeric values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one. Defines a default comparison function for 64-bit numeric values.</p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one.</p> <h3>ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanCompareNumeric8 , ZyanU8 )</h3>
<p>Defines a default comparison function for 8-bit numeric values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one. Defines a default comparison function for 16-bit numeric values.</p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one.</p> <h3>ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZyanU16 ZYAN_INLINE ZyanU64 ZYAN_INLINE ZYAN_DECLARE_COMPARISON (ZyanComparePointer , void * const )</h3>
<p>Defines a default comparison function for pointer values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one. Defines a default comparison function for <b>ZyanBool</b><b> values.</b></p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns 0 if the left value equals the right one, -1 if the left value is less than the right one, or 1 if the left value is greater than the right one.</p> <h3>ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZyanU16 ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsNumeric32 , ZyanU32 )</h3>
<p>Defines a default equality comparison function for 32-bit numeric values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not. Defines a default equality comparison function for 64-bit numeric values.</p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not.</p> <h3>ZYAN_INLINE <b>ZyanBool</b> ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsNumeric8 , ZyanU8 )</h3>
<p>Defines a default equality comparison function for 8-bit numeric values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not. Defines a default equality comparison function for 16-bit numeric values.</p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not.</p> <h3>ZYAN_INLINE ZYAN_DECLARE_EQUALITY_COMPARISON (ZyanEqualsPointer , void * const )</h3>
<p>Defines a default equality comparison function for pointer values.</p>

<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not. Defines a default equality comparison function for <b>ZyanBool</b><b> values.</b></p>
<p><b>Parameters</b></p>
<p><i>left</i> A pointer to the first value.
<br/>
<i>right</i> A pointer to the second value.</p>
<p><b>Returns</b></p>
<p>Returns ZYAN_TRUE if the left value equals the right one or ZYAN_FALSE, if not.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
