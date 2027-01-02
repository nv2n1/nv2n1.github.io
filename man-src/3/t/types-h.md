---
title: "Types.h(3)"
name: "types-h"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-h/"
description: "include/Zycore/Types.h"
---

<p>include/Zycore/Types.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Defines.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stddef.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYAN_INT8_MIN INT8_MIN
#define ZYAN_INT16_MIN INT16_MIN
#define ZYAN_INT32_MIN INT32_MIN
#define ZYAN_INT64_MIN INT64_MIN
#define ZYAN_INT8_MAX INT8_MAX
#define ZYAN_INT16_MAX INT16_MAX
#define ZYAN_INT32_MAX INT32_MAX
#define ZYAN_INT64_MAX INT64_MAX
#define ZYAN_UINT8_MAX UINT8_MAX
#define ZYAN_UINT16_MAX UINT16_MAX
#define ZYAN_UINT32_MAX UINT32_MAX
#define ZYAN_UINT64_MAX UINT64_MAX
#define ZYAN_NULL ((void*)0)
#define ZYAN_FALSE 0u
#define ZYAN_TRUE 1u
#define ZYAN_TERNARY_FALSE (-1)
#define ZYAN_TERNARY_UNKNOWN 0x00
#define ZYAN_TERNARY_TRUE 0x01</code></pre><h3>Typedefs</h3><pre><code>typedef uint8_t ZyanU8
typedef uint16_t ZyanU16
typedef uint32_t ZyanU32
typedef uint64_t ZyanU64
typedef int8_t ZyanI8
typedef int16_t ZyanI16
typedef int32_t ZyanI32
typedef int64_t ZyanI64
typedef size_t ZyanUSize
typedef ptrdiff_t ZyanISize
typedef uintptr_t ZyanUPointer
typedef intptr_t ZyanIPointer
typedef void * ZyanVoidPointer
typedef const void * ZyanConstVoidPointer
typedef ZyanU8 ZyanBool
typedef ZyanI8 ZyanTernary
typedef char * ZyanCharPointer
typedef const char * ZyanConstCharPointer</code></pre><h3>Functions</h3><pre><code>ZYAN_STATIC_ASSERT (sizeof(ZyanU8)==1)
ZYAN_STATIC_ASSERT (sizeof(ZyanU16)==2)
ZYAN_STATIC_ASSERT (sizeof(ZyanU32)==4)
ZYAN_STATIC_ASSERT (sizeof(ZyanU64)==8)
ZYAN_STATIC_ASSERT (sizeof(ZyanI8)==1)
ZYAN_STATIC_ASSERT (sizeof(ZyanI16)==2)
ZYAN_STATIC_ASSERT (sizeof(ZyanI32)==4)
ZYAN_STATIC_ASSERT (sizeof(ZyanI64)==8)
ZYAN_STATIC_ASSERT (sizeof(ZyanUSize)==sizeof(void *))
ZYAN_STATIC_ASSERT (sizeof(ZyanISize)==sizeof(void *))
ZYAN_STATIC_ASSERT (sizeof(ZyanUPointer)==sizeof(void *))
ZYAN_STATIC_ASSERT (sizeof(ZyanIPointer)==sizeof(void *))
ZYAN_STATIC_ASSERT ((ZyanI8) -1 &gt; &gt; 1&lt;(ZyanI8)((ZyanU8) -1 &gt; &gt; 1))</code></pre><h2>Detailed Description</h2>
<p>Includes and defines some default data types.</p> <h2>Typedef Documentation</h2> <h3>typedef ZyanU8 <b>ZyanBool</b></h3>
<p>Defines the <b>ZyanBool</b><b> data-type.</b></p>

<p>Represents a default boolean data-type where 0 is interpreted as false and all other values as true.</p> <h3>typedef char* <b>ZyanCharPointer</b></h3>
<p>Defines the <b>ZyanCharPointer</b><b> data-type.</b></p>

<p>This type is most often used to represent null-terminated strings aka. C-style strings.</p> <h3>typedef const char* <b>ZyanConstCharPointer</b></h3>
<p>Defines the <b>ZyanConstCharPointer</b><b> data-type.</b></p>

<p>This type is most often used to represent null-terminated strings aka. C-style strings.</p> <h3>typedef const void* <b>ZyanConstVoidPointer</b></h3>
<p>Defines the <b>ZyanConstVoidPointer</b><b> data-type.</b></p> <h3>typedef ZyanI8 <b>ZyanTernary</b></h3>
<p>Defines the <b>ZyanTernary</b><b> data-type.</b></p>

<p>The <b>ZyanTernary</b><b> is a balanced ternary type that uses three truth values indicating </b>true<b>, </b>false<b> and an indeterminate third value.</b></p> <h3>typedef void* <b>ZyanVoidPointer</b></h3>
<p>Defines the <b>ZyanVoidPointer</b><b> data-type.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
