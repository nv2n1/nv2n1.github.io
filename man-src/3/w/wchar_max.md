---
title: "WCHAR_MAX(3)"
name: "wchar_max"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wchar_max/"
description: "stdint.h"
---

<p>stdint.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><p>Limits of specified-width integer types C++ implementations should define these macros only when __STDC_LIMIT_MACROS is defined before &lt;stdint.h&gt; is included</p><pre><code>#define INT8_MAX 0x7f
#define INT8_MIN (-INT8_MAX - 1)
#define UINT8_MAX (INT8_MAX * 2 + 1)
#define INT16_MAX 0x7fff
#define INT16_MIN (-INT16_MAX - 1)
#define UINT16_MAX (__CONCAT(INT16_MAX, U) * 2U + 1U)
#define INT32_MAX 0x7fffffffL
#define INT32_MIN (-INT32_MAX - 1L)
#define UINT32_MAX (__CONCAT(INT32_MAX, U) * 2UL + 1UL)
#define INT64_MAX 0x7fffffffffffffffLL
#define INT64_MIN (-INT64_MAX - 1LL)
#define UINT64_MAX (__CONCAT(INT64_MAX, U) * 2ULL + 1ULL)</code></pre><p>Limits of minimum-width integer types</p><pre><code>#define INT_LEAST8_MAX INT8_MAX
#define INT_LEAST8_MIN INT8_MIN
#define UINT_LEAST8_MAX UINT8_MAX
#define INT_LEAST16_MAX INT16_MAX
#define INT_LEAST16_MIN INT16_MIN
#define UINT_LEAST16_MAX UINT16_MAX
#define INT_LEAST32_MAX INT32_MAX
#define INT_LEAST32_MIN INT32_MIN
#define UINT_LEAST32_MAX UINT32_MAX
#define INT_LEAST64_MAX INT64_MAX
#define INT_LEAST64_MIN INT64_MIN
#define UINT_LEAST64_MAX UINT64_MAX</code></pre><p>Limits of fastest minimum-width integer types</p><pre><code>#define INT_FAST8_MAX INT8_MAX
#define INT_FAST8_MIN INT8_MIN
#define UINT_FAST8_MAX UINT8_MAX
#define INT_FAST16_MAX INT16_MAX
#define INT_FAST16_MIN INT16_MIN
#define UINT_FAST16_MAX UINT16_MAX
#define INT_FAST32_MAX INT32_MAX
#define INT_FAST32_MIN INT32_MIN
#define UINT_FAST32_MAX UINT32_MAX
#define INT_FAST64_MAX INT64_MAX
#define INT_FAST64_MIN INT64_MIN
#define UINT_FAST64_MAX UINT64_MAX</code></pre><p>Limits of integer types capable of holding object pointers</p><pre><code>#define INTPTR_MAX INT16_MAX
#define INTPTR_MIN INT16_MIN
#define UINTPTR_MAX UINT16_MAX</code></pre><p>Limits of greatest-width integer types</p><pre><code>#define INTMAX_MAX INT64_MAX
#define INTMAX_MIN INT64_MIN
#define UINTMAX_MAX UINT64_MAX</code></pre><p>Limits of other integer types C++ implementations should define these macros only when __STDC_LIMIT_MACROS is defined before &lt;stdint.h&gt; is included</p><pre><code>#define PTRDIFF_MAX INT16_MAX
#define PTRDIFF_MIN INT16_MIN
#define SIG_ATOMIC_MAX INT8_MAX
#define SIG_ATOMIC_MIN INT8_MIN
#define SIZE_MAX UINT16_MAX
#define WCHAR_MAX __WCHAR_MAX__
#define WCHAR_MIN __WCHAR_MIN__
#define WINT_MAX __WINT_MAX__
#define WINT_MIN __WINT_MIN__</code></pre><p>Macros for integer constants C++ implementations should define these macros only when __STDC_CONSTANT_MACROS is defined before &lt;stdint.h&gt; is included.</p><p>These definitions are valid for integer constants without suffix and for macros defined as integer constant without suffix</p><pre><code>#define INT8_C(value)
#define UINT8_C(value)
#define INT16_C(value)
#define UINT16_C(value)
#define INT32_C(value)
#define UINT32_C(value)
#define INT64_C(value)
#define UINT64_C(value)
#define INTMAX_C(value)
#define UINTMAX_C(value)</code></pre><h3>Typedefs</h3><p>Exact-width integer types Integer types having exactly the specified width</p><pre><code>typedef signed char int8_t
typedef unsigned char uint8_t
typedef signed int int16_t
typedef unsigned int uint16_t
typedef signed long int int32_t
typedef unsigned long int uint32_t
typedef signed long long int int64_t
typedef unsigned long long int uint64_t</code></pre><p>Integer types capable of holding object pointers These allow you to declare variables of the same size as a pointer.</p><pre><code>typedef int16_t intptr_t
typedef uint16_t uintptr_t</code></pre><p>Minimum-width integer types Integer types having at least the specified width</p><pre><code>typedef int8_t int_least8_t
typedef uint8_t uint_least8_t
typedef int16_t int_least16_t
typedef uint16_t uint_least16_t
typedef int32_t int_least32_t
typedef uint32_t uint_least32_t
typedef int64_t int_least64_t
typedef uint64_t uint_least64_t</code></pre><p>Fastest minimum-width integer types Integer types being usually fastest having at least the specified width</p><pre><code>typedef int8_t int_fast8_t
typedef uint8_t uint_fast8_t
typedef int16_t int_fast16_t
typedef uint16_t uint_fast16_t
typedef int32_t int_fast32_t
typedef uint32_t uint_fast32_t
typedef int64_t int_fast64_t
typedef uint64_t uint_fast64_t</code></pre><p>Greatest-width integer types Types designating integer data capable of representing any value of any integer type in the corresponding signed or unsigned category</p><pre><code>typedef int64_t intmax_t
typedef uint64_t uintmax_t</code></pre><h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
