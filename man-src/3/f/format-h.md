---
title: "Format.h(3)"
name: "format-h"
section: "3"
letter: "f"
url: "/docs/linux/man/3-format-h/"
description: "include/Zycore/Format.h"
---

<p>include/Zycore/Format.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/String.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Functions</h3><pre><code>ZYAN_INLINE ZyanU64 ZyanAbsI64 (ZyanI64 x)
ZYCORE_EXPORT ZyanStatus ZyanStringInsertFormat (ZyanString *string, ZyanUSize index, const char *format,...)
ZYCORE_EXPORT ZyanStatus ZyanStringInsertDecU (ZyanString *string, ZyanUSize index, ZyanU64 value, ZyanU8 padding_length)
ZYCORE_EXPORT ZyanStatus ZyanStringInsertDecS (ZyanString *string, ZyanUSize index, ZyanI64 value, ZyanU8 padding_length, ZyanBool force_sign, const ZyanString *prefix)
ZYCORE_EXPORT ZyanStatus ZyanStringInsertHexU (ZyanString *string, ZyanUSize index, ZyanU64 value, ZyanU8 padding_length, ZyanBool uppercase)
ZYCORE_EXPORT ZyanStatus ZyanStringInsertHexS (ZyanString *string, ZyanUSize index, ZyanI64 value, ZyanU8 padding_length, ZyanBool uppercase, ZyanBool force_sign, const ZyanString *prefix)
ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanStringAppendFormat (ZyanString *string, const char *format,...)
ZYCORE_EXPORT ZyanStatus ZyanStringAppendDecU (ZyanString *string, ZyanU64 value, ZyanU8 padding_length)
ZYCORE_EXPORT ZyanStatus ZyanStringAppendDecS (ZyanString *string, ZyanI64 value, ZyanU8 padding_length, ZyanBool force_sign, const ZyanStringView *prefix)
ZYCORE_EXPORT ZyanStatus ZyanStringAppendHexU (ZyanString *string, ZyanU64 value, ZyanU8 padding_length, ZyanBool uppercase)
ZYCORE_EXPORT ZyanStatus ZyanStringAppendHexS (ZyanString *string, ZyanI64 value, ZyanU8 padding_length, ZyanBool uppercase, ZyanBool force_sign, const ZyanStringView *prefix)</code></pre><h2>Detailed Description</h2>
<p>Provides helper functions for performant number to string conversion.</p> <h2>Function Documentation</h2> <h3>ZYAN_INLINE ZyanU64 ZyanAbsI64 (ZyanI64 x)</h3>
<p>Get the absolute value of a 64 bit int.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The value to process.</p>
<p><b>Returns</b></p>
<p>The absolute, unsigned value.</p>
<p>This gracefully deals with the special case of x being INT_MAX.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringAppendDecS (<b>ZyanString</b> * string, ZyanI64 value, ZyanU8 padding_length, <b>ZyanBool</b> force_sign, const <b>ZyanStringView</b> * prefix)</h3>
<p>Formats the given signed ordinal value to its decimal text-representation and appends it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>force_sign</i> Set ZYAN_TRUE, to force printing of the + sign for positive numbers.
<br/>
<i>prefix</i> The string to use as prefix or ZYAN_NULL, if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringAppendDecU (<b>ZyanString</b> * string, ZyanU64 value, ZyanU8 padding_length)</h3>
<p>Formats the given unsigned ordinal value to its decimal text-representation and appends it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanStringAppendFormat (<b>ZyanString</b> * string, const char * format, ...)</h3>
<p>Appends formatted text to the destination string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> The destination string.
<br/>
<i>format</i> The format string.
<br/>
<i>...</i> The format arguments.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringAppendHexS (<b>ZyanString</b> * string, ZyanI64 value, ZyanU8 padding_length, <b>ZyanBool</b> uppercase, <b>ZyanBool</b> force_sign, const <b>ZyanStringView</b> * prefix)</h3>
<p>Formats the given signed ordinal value to its hexadecimal text-representation and appends it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>uppercase</i> Set ZYAN_TRUE to use uppercase letters ('A'-'F') instead of lowercase ones ('a'-'f').
<br/>
<i>force_sign</i> Set ZYAN_TRUE, to force printing of the + sign for positive numbers.
<br/>
<i>prefix</i> The string to use as prefix or ZYAN_NULL, if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringAppendHexU (<b>ZyanString</b> * string, ZyanU64 value, ZyanU8 padding_length, <b>ZyanBool</b> uppercase)</h3>
<p>Formats the given unsigned ordinal value to its hexadecimal text-representation and appends it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>uppercase</i> Set ZYAN_TRUE to use uppercase letters ('A'-'F') instead of lowercase ones ('a'-'f').</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringInsertDecS (<b>ZyanString</b> * string, ZyanUSize index, ZyanI64 value, ZyanU8 padding_length, <b>ZyanBool</b> force_sign, const <b>ZyanString</b> * prefix)</h3>
<p>Formats the given signed ordinal value to its decimal text-representation and inserts it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>force_sign</i> Set ZYAN_TRUE, to force printing of the + sign for positive numbers.
<br/>
<i>prefix</i> The string to use as prefix or ZYAN_NULL, if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringInsertDecU (<b>ZyanString</b> * string, ZyanUSize index, ZyanU64 value, ZyanU8 padding_length)</h3>
<p>Formats the given unsigned ordinal value to its decimal text-representation and inserts it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringInsertFormat (<b>ZyanString</b> * string, ZyanUSize index, const char * format, ...)</h3>
<p>Inserts formatted text in the destination string at the given index.</p>

<p><b>Parameters</b></p>
<p><i>string</i> The destination string.
<br/>
<i>index</i> The insert index.
<br/>
<i>format</i> The format string.
<br/>
<i>...</i> The format arguments.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringInsertHexS (<b>ZyanString</b> * string, ZyanUSize index, ZyanI64 value, ZyanU8 padding_length, <b>ZyanBool</b> uppercase, <b>ZyanBool</b> force_sign, const <b>ZyanString</b> * prefix)</h3>
<p>Formats the given signed ordinal value to its hexadecimal text-representation and inserts it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>uppercase</i> Set ZYAN_TRUE to use uppercase letters ('A'-'F') instead of lowercase ones ('a'-'f').
<br/>
<i>force_sign</i> Set ZYAN_TRUE, to force printing of the + sign for positive numbers.
<br/>
<i>prefix</i> The string to use as prefix or ZYAN_NULL, if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanStringInsertHexU (<b>ZyanString</b> * string, ZyanUSize index, ZyanU64 value, ZyanU8 padding_length, <b>ZyanBool</b> uppercase)</h3>
<p>Formats the given unsigned ordinal value to its hexadecimal text-representation and inserts it to the string.</p>

<p><b>Parameters</b></p>
<p><i>string</i> A pointer to the <b>ZyanString</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>value</i> The value.
<br/>
<i>padding_length</i> Padds the converted value with leading zeros, if the number of chars is less than the padding_length.
<br/>
<i>uppercase</i> Set ZYAN_TRUE to use uppercase letters ('A'-'F') instead of lowercase ones ('a'-'f').</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function will fail, if the ZYAN_STRING_IS_IMMUTABLE flag is set for the specified <b>ZyanString</b><b> instance.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
