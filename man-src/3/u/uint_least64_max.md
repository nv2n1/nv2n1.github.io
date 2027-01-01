---
title: "UINT_LEAST64_MAX(3)"
name: "uint_least64_max"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uint_least64_max/"
description: "avr_stdint – <stdint.h>: Standard Integer Types"
---

<p>avr_stdint – &lt;stdint.h&gt;: Standard Integer Types</p> <h2>SYNOPSIS</h2>
<h3>Exact-width integer types</h3><pre><code>Integer types having exactly the specified width
typedef signed char int8_t
typedef unsigned char uint8_t
typedef signed int int16_t
typedef unsigned int uint16_t
typedef signed long int int32_t
typedef unsigned long int uint32_t
typedef signed long long int int64_t
typedef unsigned long long int uint64_t</code></pre><h3>Integer types capable of holding object pointers</h3><pre><code>These allow you to declare variables of the same size as a pointer.
typedef int16_t intptr_t
typedef uint16_t uintptr_t</code></pre><h3>Minimum-width integer types</h3><pre><code>Integer types having at least the specified width
typedef int8_t int_least8_t
typedef uint8_t uint_least8_t
typedef int16_t int_least16_t
typedef uint16_t uint_least16_t
typedef int32_t int_least32_t
typedef uint32_t uint_least32_t
typedef int64_t int_least64_t
typedef uint64_t uint_least64_t</code></pre><h3>Fastest minimum-width integer types</h3><pre><code>Integer types being usually fastest having at least the specified width
typedef int8_t int_fast8_t
typedef uint8_t uint_fast8_t
typedef int16_t int_fast16_t
typedef uint16_t uint_fast16_t
typedef int32_t int_fast32_t
typedef uint32_t uint_fast32_t
typedef int64_t int_fast64_t
typedef uint64_t uint_fast64_t</code></pre><h3>Greatest-width integer types</h3><pre><code>Types designating integer data capable of representing any value of any integer type in the corresponding signed or unsigned category
typedef int64_t intmax_t
typedef uint64_t uintmax_t</code></pre><h3>Limits of specified-width integer types</h3><pre><code>C++ implementations should define these macros only when __STDC_LIMIT_MACROS is defined before &lt;stdint.h&gt; is included
#define INT8_MAX 0x7f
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
#define UINT64_MAX (__CONCAT(INT64_MAX, U) * 2ULL + 1ULL)</code></pre><h3>Limits of minimum-width integer types</h3><pre><code>#define INT_LEAST8_MAX INT8_MAX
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
#define UINT_LEAST64_MAX UINT64_MAX</code></pre><h3>Limits of fastest minimum-width integer types</h3><pre><code>#define INT_FAST8_MAX INT8_MAX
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
#define UINT_FAST64_MAX UINT64_MAX</code></pre><h3>Limits of integer types capable of holding object pointers</h3><pre><code>#define INTPTR_MAX INT16_MAX
#define INTPTR_MIN INT16_MIN
#define UINTPTR_MAX UINT16_MAX</code></pre><h3>Limits of greatest-width integer types</h3><pre><code>#define INTMAX_MAX INT64_MAX
#define INTMAX_MIN INT64_MIN
#define UINTMAX_MAX UINT64_MAX</code></pre><h3>Limits of other integer types</h3><pre><code>C++ implementations should define these macros only when __STDC_LIMIT_MACROS is defined before &lt;stdint.h&gt; is included
#define PTRDIFF_MAX INT16_MAX
#define PTRDIFF_MIN INT16_MIN
#define SIG_ATOMIC_MAX INT8_MAX
#define SIG_ATOMIC_MIN INT8_MIN
#define SIZE_MAX UINT16_MAX
#define WCHAR_MAX __WCHAR_MAX__
#define WCHAR_MIN __WCHAR_MIN__
#define WINT_MAX __WINT_MAX__
#define WINT_MIN __WINT_MIN__</code></pre><h3>Macros for integer constants</h3><p>C++ implementations should define these macros only when __STDC_CONSTANT_MACROS is defined before &lt;stdint.h&gt; is included.</p><pre><code>These definitions are valid for integer constants without suffix and for macros defined as integer constant without suffix
#define INT8_C(value)
#define UINT8_C(value)
#define INT16_C(value)
#define UINT16_C(value)
#define INT32_C(value)
#define UINT32_C(value)
#define INT64_C(value)
#define UINT64_C(value)
#define INTMAX_C(value)
#define UINTMAX_C(value)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;stdint.h&gt; 
</pre>
<p>Use [u]intN_t if you need exactly N bits.</p>

<p>Since these typedefs are mandated by the C99 standard, they are preferred over rolling your own typedefs.</p> <h2>Macro Definition Documentation</h2> <h3>#define INT16_C( value)</h3>
<p><b>Value:</b></p>
<pre>value</pre>

<p>define a constant of type <b>int16_t</b></p> <h3>#define INT16_MAX 0x7fff</h3>
<p>largest positive value an <b>int16_t</b> can hold.</p> <h3>#define INT16_MIN (-<b>INT16_MAX</b> - 1)</h3>
<p>smallest negative value an <b>int16_t</b> can hold.</p> <h3>#define INT32_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, L)</pre>

<p>define a constant of type <b>int32_t</b></p> <h3>#define INT32_MAX 0x7fffffffL</h3>
<p>largest positive value an <b>int32_t</b> can hold.</p> <h3>#define INT32_MIN (-<b>INT32_MAX</b> - 1L)</h3>
<p>smallest negative value an <b>int32_t</b> can hold.</p> <h3>#define INT64_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, LL)</pre>

<p>define a constant of type <b>int64_t</b></p> <h3>#define INT64_MAX 0x7fffffffffffffffLL</h3>
<p>largest positive value an <b>int64_t</b> can hold.</p> <h3>#define INT64_MIN (-<b>INT64_MAX</b> - 1LL)</h3>
<p>smallest negative value an <b>int64_t</b> can hold.</p> <h3>#define INT8_C( value)</h3>
<p><b>Value:</b></p>
<pre>((int8_t) value)</pre>

<p>define a constant of type <b>int8_t</b></p> <h3>#define INT8_MAX 0x7f</h3>
<p>largest positive value an <b>int8_t</b> can hold.</p> <h3>#define INT8_MIN (-<b>INT8_MAX</b> - 1)</h3>
<p>smallest negative value an <b>int8_t</b> can hold.</p> <h3>#define INT_FAST16_MAX <b>INT16_MAX</b></h3>
<p>largest positive value an <b>int_fast16_t</b> can hold.</p> <h3>#define INT_FAST16_MIN <b>INT16_MIN</b></h3>
<p>smallest negative value an <b>int_fast16_t</b> can hold.</p> <h3>#define INT_FAST32_MAX <b>INT32_MAX</b></h3>
<p>largest positive value an <b>int_fast32_t</b> can hold.</p> <h3>#define INT_FAST32_MIN <b>INT32_MIN</b></h3>
<p>smallest negative value an <b>int_fast32_t</b> can hold.</p> <h3>#define INT_FAST64_MAX <b>INT64_MAX</b></h3>
<p>largest positive value an <b>int_fast64_t</b> can hold.</p> <h3>#define INT_FAST64_MIN <b>INT64_MIN</b></h3>
<p>smallest negative value an <b>int_fast64_t</b> can hold.</p> <h3>#define INT_FAST8_MAX <b>INT8_MAX</b></h3>
<p>largest positive value an <b>int_fast8_t</b> can hold.</p> <h3>#define INT_FAST8_MIN <b>INT8_MIN</b></h3>
<p>smallest negative value an <b>int_fast8_t</b> can hold.</p> <h3>#define INT_LEAST16_MAX <b>INT16_MAX</b></h3>
<p>largest positive value an <b>int_least16_t</b> can hold.</p> <h3>#define INT_LEAST16_MIN <b>INT16_MIN</b></h3>
<p>smallest negative value an <b>int_least16_t</b> can hold.</p> <h3>#define INT_LEAST32_MAX <b>INT32_MAX</b></h3>
<p>largest positive value an <b>int_least32_t</b> can hold.</p> <h3>#define INT_LEAST32_MIN <b>INT32_MIN</b></h3>
<p>smallest negative value an <b>int_least32_t</b> can hold.</p> <h3>#define INT_LEAST64_MAX <b>INT64_MAX</b></h3>
<p>largest positive value an <b>int_least64_t</b> can hold.</p> <h3>#define INT_LEAST64_MIN <b>INT64_MIN</b></h3>
<p>smallest negative value an <b>int_least64_t</b> can hold.</p> <h3>#define INT_LEAST8_MAX <b>INT8_MAX</b></h3>
<p>largest positive value an <b>int_least8_t</b> can hold.</p> <h3>#define INT_LEAST8_MIN <b>INT8_MIN</b></h3>
<p>smallest negative value an <b>int_least8_t</b> can hold.</p> <h3>#define INTMAX_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, LL)</pre>

<p>define a constant of type <b>intmax_t</b></p> <h3>#define INTMAX_MAX <b>INT64_MAX</b></h3>
<p>largest positive value an <b>intmax_t</b> can hold.</p> <h3>#define INTMAX_MIN <b>INT64_MIN</b></h3>
<p>smallest negative value an <b>intmax_t</b> can hold.</p> <h3>#define INTPTR_MAX <b>INT16_MAX</b></h3>
<p>largest positive value an <b>intptr_t</b> can hold.</p> <h3>#define INTPTR_MIN <b>INT16_MIN</b></h3>
<p>smallest negative value an <b>intptr_t</b> can hold.</p> <h3>#define PTRDIFF_MAX <b>INT16_MAX</b></h3>
<p>largest positive value a ptrdiff_t can hold.</p> <h3>#define PTRDIFF_MIN <b>INT16_MIN</b></h3>
<p>smallest negative value a ptrdiff_t can hold.</p> <h3>#define SIG_ATOMIC_MAX <b>INT8_MAX</b></h3>
<p>largest positive value a sig_atomic_t can hold.</p> <h3>#define SIG_ATOMIC_MIN <b>INT8_MIN</b></h3>
<p>smallest negative value a sig_atomic_t can hold.</p> <h3>#define SIZE_MAX <b>UINT16_MAX</b></h3>
<p>largest value a size_t can hold.</p> <h3>#define UINT16_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, U)</pre>

<p>define a constant of type <b>uint16_t</b></p> <h3>#define UINT16_MAX (__CONCAT(<b>INT16_MAX</b>, U) * 2U + 1U)</h3>
<p>largest value an <b>uint16_t</b> can hold.</p> <h3>#define UINT32_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, UL)</pre>

<p>define a constant of type <b>uint32_t</b></p> <h3>#define UINT32_MAX (__CONCAT(<b>INT32_MAX</b>, U) * 2UL + 1UL)</h3>
<p>largest value an <b>uint32_t</b> can hold.</p> <h3>#define UINT64_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, ULL)</pre>

<p>define a constant of type <b>uint64_t</b></p> <h3>#define UINT64_MAX (__CONCAT(<b>INT64_MAX</b>, U) * 2ULL + 1ULL)</h3>
<p>largest value an <b>uint64_t</b> can hold.</p> <h3>#define UINT8_C( value)</h3>
<p><b>Value:</b></p>
<pre>((uint8_t) __CONCAT(value, U))</pre>

<p>define a constant of type <b>uint8_t</b></p> <h3>#define UINT8_MAX (<b>INT8_MAX</b> * 2 + 1)</h3>
<p>largest value an <b>uint8_t</b> can hold.</p> <h3>#define UINT_FAST16_MAX <b>UINT16_MAX</b></h3>
<p>largest value an <b>uint_fast16_t</b> can hold.</p> <h3>#define UINT_FAST32_MAX <b>UINT32_MAX</b></h3>
<p>largest value an <b>uint_fast32_t</b> can hold.</p> <h3>#define UINT_FAST64_MAX <b>UINT64_MAX</b></h3>
<p>largest value an <b>uint_fast64_t</b> can hold.</p> <h3>#define UINT_FAST8_MAX <b>UINT8_MAX</b></h3>
<p>largest value an <b>uint_fast8_t</b> can hold.</p> <h3>#define UINT_LEAST16_MAX <b>UINT16_MAX</b></h3>
<p>largest value an <b>uint_least16_t</b> can hold.</p> <h3>#define UINT_LEAST32_MAX <b>UINT32_MAX</b></h3>
<p>largest value an <b>uint_least32_t</b> can hold.</p> <h3>#define UINT_LEAST64_MAX <b>UINT64_MAX</b></h3>
<p>largest value an <b>uint_least64_t</b> can hold.</p> <h3>#define UINT_LEAST8_MAX <b>UINT8_MAX</b></h3>
<p>largest value an <b>uint_least8_t</b> can hold.</p> <h3>#define UINTMAX_C( value)</h3>
<p><b>Value:</b></p>
<pre>__CONCAT(value, ULL)</pre>

<p>define a constant of type <b>uintmax_t</b></p> <h3>#define UINTMAX_MAX <b>UINT64_MAX</b></h3>
<p>largest value an <b>uintmax_t</b> can hold.</p> <h3>#define UINTPTR_MAX <b>UINT16_MAX</b></h3>
<p>largest value an <b>uintptr_t</b> can hold.</p> <h2>Typedef Documentation</h2> <h3>typedef signed int <b>int16_t</b></h3>
<p>16-bit signed type.</p> <h3>typedef signed long int <b>int32_t</b></h3>
<p>32-bit signed type.</p> <h3>typedef signed long long int <b>int64_t</b></h3>
<p>64-bit signed type.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef signed char <b>int8_t</b></h3>
<p>8-bit signed type.</p> <h3>typedef <b>int16_t</b> <b>int_fast16_t</b></h3>
<p>fastest signed int with at least 16 bits.</p> <h3>typedef <b>int32_t</b> <b>int_fast32_t</b></h3>
<p>fastest signed int with at least 32 bits.</p> <h3>typedef <b>int64_t</b> <b>int_fast64_t</b></h3>
<p>fastest signed int with at least 64 bits.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef <b>int8_t</b> <b>int_fast8_t</b></h3>
<p>fastest signed int with at least 8 bits.</p> <h3>typedef <b>int16_t</b> <b>int_least16_t</b></h3>
<p>signed int with at least 16 bits.</p> <h3>typedef <b>int32_t</b> <b>int_least32_t</b></h3>
<p>signed int with at least 32 bits.</p> <h3>typedef <b>int64_t</b> <b>int_least64_t</b></h3>
<p>signed int with at least 64 bits.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef <b>int8_t</b> <b>int_least8_t</b></h3>
<p>signed int with at least 8 bits.</p> <h3>typedef <b>int64_t</b> <b>intmax_t</b></h3>
<p>largest signed int available.</p> <h3>typedef <b>int16_t</b> <b>intptr_t</b></h3>
<p>Signed pointer compatible type.</p> <h3>typedef unsigned int <b>uint16_t</b></h3>
<p>16-bit unsigned type.</p> <h3>typedef unsigned long int <b>uint32_t</b></h3>
<p>32-bit unsigned type.</p> <h3>typedef unsigned long long int <b>uint64_t</b></h3>
<p>64-bit unsigned type.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef unsigned char <b>uint8_t</b></h3>
<p>8-bit unsigned type.</p> <h3>typedef <b>uint16_t</b> <b>uint_fast16_t</b></h3>
<p>fastest unsigned int with at least 16 bits.</p> <h3>typedef <b>uint32_t</b> <b>uint_fast32_t</b></h3>
<p>fastest unsigned int with at least 32 bits.</p> <h3>typedef <b>uint64_t</b> <b>uint_fast64_t</b></h3>
<p>fastest unsigned int with at least 64 bits.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef <b>uint8_t</b> <b>uint_fast8_t</b></h3>
<p>fastest unsigned int with at least 8 bits.</p> <h3>typedef <b>uint16_t</b> <b>uint_least16_t</b></h3>
<p>unsigned int with at least 16 bits.</p> <h3>typedef <b>uint32_t</b> <b>uint_least32_t</b></h3>
<p>unsigned int with at least 32 bits.</p> <h3>typedef <b>uint64_t</b> <b>uint_least64_t</b></h3>
<p>unsigned int with at least 64 bits.</p>
<p><b>Note</b></p>
<p>This type is not available when the compiler option -mint8 is in effect.</p> <h3>typedef <b>uint8_t</b> <b>uint_least8_t</b></h3>
<p>unsigned int with at least 8 bits.</p> <h3>typedef <b>uint64_t</b> <b>uintmax_t</b></h3>
<p>largest unsigned int available.</p> <h3>typedef <b>uint16_t</b> <b>uintptr_t</b></h3>
<p>Unsigned pointer compatible type.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
