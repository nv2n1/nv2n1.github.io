---
title: "uint_farptr_t(3)"
name: "uint_farptr_t"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uint_farptr_t/"
description: "avr_inttypes – <inttypes.h>: Integer Type conversions"
---

<p>avr_inttypes – &lt;inttypes.h&gt;: Integer Type conversions</p> <h2>SYNOPSIS</h2>
<h3>Far pointers for memory access &gt; 64K</h3><pre><code>typedef int32_t int_farptr_t
typedef uint32_t uint_farptr_t</code></pre><h3>macros for printf and scanf format specifiers</h3><pre><code>For C++, these are only included if __STDC_LIMIT_MACROS is defined before including &lt;inttypes.h&gt;.
#define PRId8 'd'
#define PRIdLEAST8 'd'
#define PRIdFAST8 'd'
#define PRIi8 'i'
#define PRIiLEAST8 'i'
#define PRIiFAST8 'i'
#define PRId16 'd'
#define PRIdLEAST16 'd'
#define PRIdFAST16 'd'
#define PRIi16 'i'
#define PRIiLEAST16 'i'
#define PRIiFAST16 'i'
#define PRId32 'ld'
#define PRIdLEAST32 'ld'
#define PRIdFAST32 'ld'
#define PRIi32 'li'
#define PRIiLEAST32 'li'
#define PRIiFAST32 'li'
#define PRIdPTR PRId16
#define PRIiPTR PRIi16
#define PRIo8 'o'
#define PRIoLEAST8 'o'
#define PRIoFAST8 'o'
#define PRIu8 'u'
#define PRIuLEAST8 'u'
#define PRIuFAST8 'u'
#define PRIx8 'x'
#define PRIxLEAST8 'x'
#define PRIxFAST8 'x'
#define PRIX8 'X'
#define PRIXLEAST8 'X'
#define PRIXFAST8 'X'
#define PRIo16 'o'
#define PRIoLEAST16 'o'
#define PRIoFAST16 'o'
#define PRIu16 'u'
#define PRIuLEAST16 'u'
#define PRIuFAST16 'u'
#define PRIx16 'x'
#define PRIxLEAST16 'x'
#define PRIxFAST16 'x'
#define PRIX16 'X'
#define PRIXLEAST16 'X'
#define PRIXFAST16 'X'
#define PRIo32 'lo'
#define PRIoLEAST32 'lo'
#define PRIoFAST32 'lo'
#define PRIu32 'lu'
#define PRIuLEAST32 'lu'
#define PRIuFAST32 'lu'
#define PRIx32 'lx'
#define PRIxLEAST32 'lx'
#define PRIxFAST32 'lx'
#define PRIX32 'lX'
#define PRIXLEAST32 'lX'
#define PRIXFAST32 'lX'
#define PRIoPTR PRIo16
#define PRIuPTR PRIu16
#define PRIxPTR PRIx16
#define PRIXPTR PRIX16
#define SCNd8 'hhd'
#define SCNdLEAST8 'hhd'
#define SCNdFAST8 'hhd'
#define SCNi8 'hhi'
#define SCNiLEAST8 'hhi'
#define SCNiFAST8 'hhi'
#define SCNd16 'd'
#define SCNdLEAST16 'd'
#define SCNdFAST16 'd'
#define SCNi16 'i'
#define SCNiLEAST16 'i'
#define SCNiFAST16 'i'
#define SCNd32 'ld'
#define SCNdLEAST32 'ld'
#define SCNdFAST32 'ld'
#define SCNi32 'li'
#define SCNiLEAST32 'li'
#define SCNiFAST32 'li'
#define SCNdPTR SCNd16
#define SCNiPTR SCNi16
#define SCNo8 'hho'
#define SCNoLEAST8 'hho'
#define SCNoFAST8 'hho'
#define SCNu8 'hhu'
#define SCNuLEAST8 'hhu'
#define SCNuFAST8 'hhu'
#define SCNx8 'hhx'
#define SCNxLEAST8 'hhx'
#define SCNxFAST8 'hhx'
#define SCNo16 'o'
#define SCNoLEAST16 'o'
#define SCNoFAST16 'o'
#define SCNu16 'u'
#define SCNuLEAST16 'u'
#define SCNuFAST16 'u'
#define SCNx16 'x'
#define SCNxLEAST16 'x'
#define SCNxFAST16 'x'
#define SCNo32 'lo'
#define SCNoLEAST32 'lo'
#define SCNoFAST32 'lo'
#define SCNu32 'lu'
#define SCNuLEAST32 'lu'
#define SCNuFAST32 'lu'
#define SCNx32 'lx'
#define SCNxLEAST32 'lx'
#define SCNxFAST32 'lx'
#define SCNoPTR SCNo16
#define SCNuPTR SCNu16
#define SCNxPTR SCNx16</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;inttypes.h&gt; 
</pre>
<p>This header file includes the exact-width integer definitions from &lt;<b>stdint.h</b>&gt;<b>, and extends them with additional facilities provided by the implementation.</b></p>

<p>Currently, the extensions include two additional integer types that could hold a &quot;far&quot; pointer (i.e. a code pointer that can address more than 64 KB), as well as standard names for all printf and scanf formatting options that are supported by the <b>&lt;stdio.h&gt;: Standard IO facilities</b>. As the library does not support the full range of conversion specifiers from ISO 9899:1999, only those conversions that are actually implemented will be listed here.</p>

<p>The idea behind these conversion macros is that, for each of the types defined by &lt;<b>stdint.h</b>&gt;, a macro will be supplied that portably allows formatting an object of that type in <b>printf()</b> or <b>scanf()</b> operations. Example:</p>

<pre>#include &lt;inttypes.h&gt;
uint8_t smallval;
int32_t longval;
...
printf(&quot;The hexadecimal value of smallval is %&quot; PRIx8
       &quot;, the decimal value of longval is %&quot; PRId32 &quot;.\n&quot;,
   smallval, longval);</pre> <h2>Macro Definition Documentation</h2> <h3>#define PRId16 'd'</h3>
<p>decimal printf format for <b>int16_t</b></p> <h3>#define PRId32 'ld'</h3>
<p>decimal printf format for <b>int32_t</b></p> <h3>#define PRId8 'd'</h3>
<p>decimal printf format for <b>int8_t</b></p> <h3>#define PRIdFAST16 'd'</h3>
<p>decimal printf format for <b>int_fast16_t</b></p> <h3>#define PRIdFAST32 'ld'</h3>
<p>decimal printf format for <b>int_fast32_t</b></p> <h3>#define PRIdFAST8 'd'</h3>
<p>decimal printf format for <b>int_fast8_t</b></p> <h3>#define PRIdLEAST16 'd'</h3>
<p>decimal printf format for <b>int_least16_t</b></p> <h3>#define PRIdLEAST32 'ld'</h3>
<p>decimal printf format for <b>int_least32_t</b></p> <h3>#define PRIdLEAST8 'd'</h3>
<p>decimal printf format for <b>int_least8_t</b></p> <h3>#define PRIdPTR <b>PRId16</b></h3>
<p>decimal printf format for <b>intptr_t</b></p> <h3>#define PRIi16 'i'</h3>
<p>integer printf format for <b>int16_t</b></p> <h3>#define PRIi32 'li'</h3>
<p>integer printf format for <b>int32_t</b></p> <h3>#define PRIi8 'i'</h3>
<p>integer printf format for <b>int8_t</b></p> <h3>#define PRIiFAST16 'i'</h3>
<p>integer printf format for <b>int_fast16_t</b></p> <h3>#define PRIiFAST32 'li'</h3>
<p>integer printf format for <b>int_fast32_t</b></p> <h3>#define PRIiFAST8 'i'</h3>
<p>integer printf format for <b>int_fast8_t</b></p> <h3>#define PRIiLEAST16 'i'</h3>
<p>integer printf format for <b>int_least16_t</b></p> <h3>#define PRIiLEAST32 'li'</h3>
<p>integer printf format for <b>int_least32_t</b></p> <h3>#define PRIiLEAST8 'i'</h3>
<p>integer printf format for <b>int_least8_t</b></p> <h3>#define PRIiPTR <b>PRIi16</b></h3>
<p>integer printf format for <b>intptr_t</b></p> <h3>#define PRIo16 'o'</h3>
<p>octal printf format for <b>uint16_t</b></p> <h3>#define PRIo32 'lo'</h3>
<p>octal printf format for <b>uint32_t</b></p> <h3>#define PRIo8 'o'</h3>
<p>octal printf format for <b>uint8_t</b></p> <h3>#define PRIoFAST16 'o'</h3>
<p>octal printf format for <b>uint_fast16_t</b></p> <h3>#define PRIoFAST32 'lo'</h3>
<p>octal printf format for <b>uint_fast32_t</b></p> <h3>#define PRIoFAST8 'o'</h3>
<p>octal printf format for <b>uint_fast8_t</b></p> <h3>#define PRIoLEAST16 'o'</h3>
<p>octal printf format for <b>uint_least16_t</b></p> <h3>#define PRIoLEAST32 'lo'</h3>
<p>octal printf format for <b>uint_least32_t</b></p> <h3>#define PRIoLEAST8 'o'</h3>
<p>octal printf format for <b>uint_least8_t</b></p> <h3>#define PRIoPTR <b>PRIo16</b></h3>
<p>octal printf format for <b>uintptr_t</b></p> <h3>#define PRIu16 'u'</h3>
<p>decimal printf format for <b>uint16_t</b></p> <h3>#define PRIu32 'lu'</h3>
<p>decimal printf format for <b>uint32_t</b></p> <h3>#define PRIu8 'u'</h3>
<p>decimal printf format for <b>uint8_t</b></p> <h3>#define PRIuFAST16 'u'</h3>
<p>decimal printf format for <b>uint_fast16_t</b></p> <h3>#define PRIuFAST32 'lu'</h3>
<p>decimal printf format for <b>uint_fast32_t</b></p> <h3>#define PRIuFAST8 'u'</h3>
<p>decimal printf format for <b>uint_fast8_t</b></p> <h3>#define PRIuLEAST16 'u'</h3>
<p>decimal printf format for <b>uint_least16_t</b></p> <h3>#define PRIuLEAST32 'lu'</h3>
<p>decimal printf format for <b>uint_least32_t</b></p> <h3>#define PRIuLEAST8 'u'</h3>
<p>decimal printf format for <b>uint_least8_t</b></p> <h3>#define PRIuPTR <b>PRIu16</b></h3>
<p>decimal printf format for <b>uintptr_t</b></p> <h3>#define PRIX16 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint16_t</b></p> <h3>#define PRIx16 'x'</h3>
<p>hexadecimal printf format for <b>uint16_t</b></p> <h3>#define PRIX32 'lX'</h3>
<p>uppercase hexadecimal printf format for <b>uint32_t</b></p> <h3>#define PRIx32 'lx'</h3>
<p>hexadecimal printf format for <b>uint32_t</b></p> <h3>#define PRIX8 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint8_t</b></p> <h3>#define PRIx8 'x'</h3>
<p>hexadecimal printf format for <b>uint8_t</b></p> <h3>#define PRIXFAST16 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint_fast16_t</b></p> <h3>#define PRIxFAST16 'x'</h3>
<p>hexadecimal printf format for <b>uint_fast16_t</b></p> <h3>#define PRIXFAST32 'lX'</h3>
<p>uppercase hexadecimal printf format for <b>uint_fast32_t</b></p> <h3>#define PRIxFAST32 'lx'</h3>
<p>hexadecimal printf format for <b>uint_fast32_t</b></p> <h3>#define PRIXFAST8 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint_fast8_t</b></p> <h3>#define PRIxFAST8 'x'</h3>
<p>hexadecimal printf format for <b>uint_fast8_t</b></p> <h3>#define PRIXLEAST16 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint_least16_t</b></p> <h3>#define PRIxLEAST16 'x'</h3>
<p>hexadecimal printf format for <b>uint_least16_t</b></p> <h3>#define PRIXLEAST32 'lX'</h3>
<p>uppercase hexadecimal printf format for <b>uint_least32_t</b></p> <h3>#define PRIxLEAST32 'lx'</h3>
<p>hexadecimal printf format for <b>uint_least32_t</b></p> <h3>#define PRIXLEAST8 'X'</h3>
<p>uppercase hexadecimal printf format for <b>uint_least8_t</b></p> <h3>#define PRIxLEAST8 'x'</h3>
<p>hexadecimal printf format for <b>uint_least8_t</b></p> <h3>#define PRIXPTR <b>PRIX16</b></h3>
<p>uppercase hexadecimal printf format for <b>uintptr_t</b></p> <h3>#define PRIxPTR <b>PRIx16</b></h3>
<p>hexadecimal printf format for <b>uintptr_t</b></p> <h3>#define SCNd16 'd'</h3>
<p>decimal scanf format for <b>int16_t</b></p> <h3>#define SCNd32 'ld'</h3>
<p>decimal scanf format for <b>int32_t</b></p> <h3>#define SCNd8 'hhd'</h3>
<p>decimal scanf format for <b>int8_t</b></p> <h3>#define SCNdFAST16 'd'</h3>
<p>decimal scanf format for <b>int_fast16_t</b></p> <h3>#define SCNdFAST32 'ld'</h3>
<p>decimal scanf format for <b>int_fast32_t</b></p> <h3>#define SCNdFAST8 'hhd'</h3>
<p>decimal scanf format for <b>int_fast8_t</b></p> <h3>#define SCNdLEAST16 'd'</h3>
<p>decimal scanf format for <b>int_least16_t</b></p> <h3>#define SCNdLEAST32 'ld'</h3>
<p>decimal scanf format for <b>int_least32_t</b></p> <h3>#define SCNdLEAST8 'hhd'</h3>
<p>decimal scanf format for <b>int_least8_t</b></p> <h3>#define SCNdPTR <b>SCNd16</b></h3>
<p>decimal scanf format for <b>intptr_t</b></p> <h3>#define SCNi16 'i'</h3>
<p>generic-integer scanf format for <b>int16_t</b></p> <h3>#define SCNi32 'li'</h3>
<p>generic-integer scanf format for <b>int32_t</b></p> <h3>#define SCNi8 'hhi'</h3>
<p>generic-integer scanf format for <b>int8_t</b></p> <h3>#define SCNiFAST16 'i'</h3>
<p>generic-integer scanf format for <b>int_fast16_t</b></p> <h3>#define SCNiFAST32 'li'</h3>
<p>generic-integer scanf format for <b>int_fast32_t</b></p> <h3>#define SCNiFAST8 'hhi'</h3>
<p>generic-integer scanf format for <b>int_fast8_t</b></p> <h3>#define SCNiLEAST16 'i'</h3>
<p>generic-integer scanf format for <b>int_least16_t</b></p> <h3>#define SCNiLEAST32 'li'</h3>
<p>generic-integer scanf format for <b>int_least32_t</b></p> <h3>#define SCNiLEAST8 'hhi'</h3>
<p>generic-integer scanf format for <b>int_least8_t</b></p> <h3>#define SCNiPTR <b>SCNi16</b></h3>
<p>generic-integer scanf format for <b>intptr_t</b></p> <h3>#define SCNo16 'o'</h3>
<p>octal scanf format for <b>uint16_t</b></p> <h3>#define SCNo32 'lo'</h3>
<p>octal scanf format for <b>uint32_t</b></p> <h3>#define SCNo8 'hho'</h3>
<p>octal scanf format for <b>uint8_t</b></p> <h3>#define SCNoFAST16 'o'</h3>
<p>octal scanf format for <b>uint_fast16_t</b></p> <h3>#define SCNoFAST32 'lo'</h3>
<p>octal scanf format for <b>uint_fast32_t</b></p> <h3>#define SCNoFAST8 'hho'</h3>
<p>octal scanf format for <b>uint_fast8_t</b></p> <h3>#define SCNoLEAST16 'o'</h3>
<p>octal scanf format for <b>uint_least16_t</b></p> <h3>#define SCNoLEAST32 'lo'</h3>
<p>octal scanf format for <b>uint_least32_t</b></p> <h3>#define SCNoLEAST8 'hho'</h3>
<p>octal scanf format for <b>uint_least8_t</b></p> <h3>#define SCNoPTR <b>SCNo16</b></h3>
<p>octal scanf format for <b>uintptr_t</b></p> <h3>#define SCNu16 'u'</h3>
<p>decimal scanf format for <b>uint16_t</b></p> <h3>#define SCNu32 'lu'</h3>
<p>decimal scanf format for <b>uint32_t</b></p> <h3>#define SCNu8 'hhu'</h3>
<p>decimal scanf format for <b>uint8_t</b></p> <h3>#define SCNuFAST16 'u'</h3>
<p>decimal scanf format for <b>uint_fast16_t</b></p> <h3>#define SCNuFAST32 'lu'</h3>
<p>decimal scanf format for <b>uint_fast32_t</b></p> <h3>#define SCNuFAST8 'hhu'</h3>
<p>decimal scanf format for <b>uint_fast8_t</b></p> <h3>#define SCNuLEAST16 'u'</h3>
<p>decimal scanf format for <b>uint_least16_t</b></p> <h3>#define SCNuLEAST32 'lu'</h3>
<p>decimal scanf format for <b>uint_least32_t</b></p> <h3>#define SCNuLEAST8 'hhu'</h3>
<p>decimal scanf format for <b>uint_least8_t</b></p> <h3>#define SCNuPTR <b>SCNu16</b></h3>
<p>decimal scanf format for <b>uintptr_t</b></p> <h3>#define SCNx16 'x'</h3>
<p>hexadecimal scanf format for <b>uint16_t</b></p> <h3>#define SCNx32 'lx'</h3>
<p>hexadecimal scanf format for <b>uint32_t</b></p> <h3>#define SCNx8 'hhx'</h3>
<p>hexadecimal scanf format for <b>uint8_t</b></p> <h3>#define SCNxFAST16 'x'</h3>
<p>hexadecimal scanf format for <b>uint_fast16_t</b></p> <h3>#define SCNxFAST32 'lx'</h3>
<p>hexadecimal scanf format for <b>uint_fast32_t</b></p> <h3>#define SCNxFAST8 'hhx'</h3>
<p>hexadecimal scanf format for <b>uint_fast8_t</b></p> <h3>#define SCNxLEAST16 'x'</h3>
<p>hexadecimal scanf format for <b>uint_least16_t</b></p> <h3>#define SCNxLEAST32 'lx'</h3>
<p>hexadecimal scanf format for <b>uint_least32_t</b></p> <h3>#define SCNxLEAST8 'hhx'</h3>
<p>hexadecimal scanf format for <b>uint_least8_t</b></p> <h3>#define SCNxPTR <b>SCNx16</b></h3>
<p>hexadecimal scanf format for <b>uintptr_t</b></p> <h2>Typedef Documentation</h2> <h3>typedef <b>int32_t</b> <b>int_farptr_t</b></h3>
<p>signed integer type that can hold a pointer &gt; 64 KiB</p> <h3>typedef <b>uint32_t</b> <b>uint_farptr_t</b></h3>
<p>unsigned integer type that can hold a pointer &gt; 64 KiB, see also <b>pgm_get_far_address()</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
