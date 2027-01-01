---
title: "pgm_read_unsigned_long_long_far(3)"
name: "pgm_read_unsigned_long_long_far"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgm_read_unsigned_long_long_far/"
description: "avr_pgmspace – <avr/pgmspace.h>: Program Space Utilities"
---

<p>avr_pgmspace – &lt;avr/pgmspace.h&gt;: Program Space Utilities</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define PROGMEM_FAR __attribute__((__section__('.progmemx.data')))
#define PROGMEM __attribute__((__progmem__))
#define PSTR(str)
#define PSTR_FAR(str)
#define pgm_read_byte_near(__addr)
#define pgm_read_word_near(__addr)
#define pgm_read_dword_near(__addr)
#define pgm_read_qword_near(__addr)
#define pgm_read_float_near(addr)
#define pgm_read_ptr_near(__addr)
#define pgm_read_byte_far(__addr)
#define pgm_read_word_far(__addr)
#define pgm_read_dword_far(__addr)
#define pgm_read_qword_far(__addr)
#define pgm_read_ptr_far(__addr)
#define pgm_read_byte(__addr)
#define pgm_read_word(__addr)
#define pgm_read_dword(__addr)
#define pgm_read_qword(__addr)
#define pgm_read_ptr(__addr)
#define pgm_get_far_address(var)</code></pre><h3>Functions</h3><pre><code>static char pgm_read_char (const char *__addr)
static unsigned char pgm_read_unsigned_char (const unsigned char *__addr)
static signed char pgm_read_signed_char (const signed char *__addr)
static uint8_t pgm_read_u8 (const uint8_t *__addr)
static int8_t pgm_read_i8 (const int8_t *__addr)
static short pgm_read_short (const short *__addr)
static unsigned short pgm_read_unsigned_short (const unsigned short *__addr)
static uint16_t pgm_read_u16 (const uint16_t *__addr)
static int16_t pgm_read_i16 (const int16_t *__addr)
static int pgm_read_int (const int *__addr)
static signed pgm_read_signed (const signed *__addr)
static unsigned pgm_read_unsigned (const unsigned *__addr)
static signed int pgm_read_signed_int (const signed int *__addr)
static unsigned int pgm_read_unsigned_int (const unsigned int *__addr)
static __int24 pgm_read_i24 (const __int24 *__addr)
static __uint24 pgm_read_u24 (const __uint24 *__addr)
static uint32_t pgm_read_u32 (const uint32_t *__addr)
static int32_t pgm_read_i32 (const int32_t *__addr)
static long pgm_read_long (const long *__addr)
static unsigned long pgm_read_unsigned_long (const unsigned long *__addr)
static long long pgm_read_long_long (const long long *__addr)
static unsigned long long pgm_read_unsigned_long_long (const unsigned long long *__addr)
static uint64_t pgm_read_u64 (const uint64_t *__addr)
static int64_t pgm_read_i64 (const int64_t *__addr)
static float pgm_read_float (const float *__addr)
static double pgm_read_double (const double *__addr)
static long double pgm_read_long_double (const long double *__addr)
static char pgm_read_char_far (uint_farptr_t __addr)
static unsigned char pgm_read_unsigned_char_far (uint_farptr_t __addr)
static signed char pgm_read_signed_char_far (uint_farptr_t __addr)
static uint8_t pgm_read_u8_far (uint_farptr_t __addr)
static int8_t pgm_read_i8_far (uint_farptr_t __addr)
static short pgm_read_short_far (uint_farptr_t __addr)
static unsigned short pgm_read_unsigned_short_far (uint_farptr_t __addr)
static uint16_t pgm_read_u16_far (uint_farptr_t __addr)
static int16_t pgm_read_i16_far (uint_farptr_t __addr)
static int pgm_read_int_far (uint_farptr_t __addr)
static unsigned pgm_read_unsigned_far (uint_farptr_t __addr)
static unsigned int pgm_read_unsigned_int_far (uint_farptr_t __addr)
static signed pgm_read_signed_far (uint_farptr_t __addr)
static signed int pgm_read_signed_int_far (uint_farptr_t __addr)
static long pgm_read_long_far (uint_farptr_t __addr)
static unsigned long pgm_read_unsigned_long_far (uint_farptr_t __addr)
static __int24 pgm_read_i24_far (uint_farptr_t __addr)
static __uint24 pgm_read_u24_far (uint_farptr_t __addr)
static uint32_t pgm_read_u32_far (uint_farptr_t __addr)
static int32_t pgm_read_i32_far (uint_farptr_t __addr)
static long long pgm_read_long_long_far (uint_farptr_t __addr)
static unsigned long long pgm_read_unsigned_long_long_far (uint_farptr_t __addr)
static uint64_t pgm_read_u64_far (uint_farptr_t __addr)
static int64_t pgm_read_i64_far (uint_farptr_t __addr)
static float pgm_read_float_far (uint_farptr_t __addr)
static double pgm_read_double_far (uint_farptr_t __addr)
static long double pgm_read_long_double_far (uint_farptr_t __addr)
const void * memchr_P (const void *, int __val, size_t __len)
int memcmp_P (const void *, const void *, size_t)
void * memccpy_P (void *, const void *, int __val, size_t)
void * memcpy_P (void *, const void *, size_t)
void * memmem_P (const void *, size_t, const void *, size_t)
const void * memrchr_P (const void *, int __val, size_t __len)
char * strcat_P (char *, const char *)
const char * strchr_P (const char *, int __val)
const char * strchrnul_P (const char *, int __val)
int strcmp_P (const char *, const char *)
char * strcpy_P (char *, const char *)
int strcasecmp_P (const char *, const char *)
char * strcasestr_P (const char *, const char *)
size_t strcspn_P (const char *__s, const char *__reject)
size_t strlcat_P (char *, const char *, size_t)
size_t strlcpy_P (char *, const char *, size_t)
size_t strnlen_P (const char *, size_t)
int strncmp_P (const char *, const char *, size_t)
int strncasecmp_P (const char *, const char *, size_t)
char * strncat_P (char *, const char *, size_t)
char * strncpy_P (char *, const char *, size_t)
char * strpbrk_P (const char *__s, const char *__accept)
const char * strrchr_P (const char *, int __val)
char * strstr_P (const char *, const char *)
char * strtok_P (char *__s, const char *__delim)
char * strtok_rP (char *__s, const char *__delim, char **__last)
size_t strlen_PF (uint_farptr_t src)
size_t strnlen_PF (uint_farptr_t src, size_t len)
void * memcpy_PF (void *dest, uint_farptr_t src, size_t len)
char * strcpy_PF (char *dest, uint_farptr_t src)
char * strncpy_PF (char *dest, uint_farptr_t src, size_t len)
char * strcat_PF (char *dest, uint_farptr_t src)
size_t strlcat_PF (char *dst, uint_farptr_t src, size_t siz)
char * strncat_PF (char *dest, uint_farptr_t src, size_t len)
int strcmp_PF (const char *s1, uint_farptr_t s2)
int strncmp_PF (const char *s1, uint_farptr_t s2, size_t n)
int strcasecmp_PF (const char *s1, uint_farptr_t s2)
int strncasecmp_PF (const char *s1, uint_farptr_t s2, size_t n)
uint_farptr_t strchr_PF (uint_farptr_t, int __val)
char * strstr_PF (const char *s1, uint_farptr_t s2)
size_t strlcpy_PF (char *dst, uint_farptr_t src, size_t siz)
int memcmp_PF (const void *, uint_farptr_t, size_t)
static size_t strlen_P (const char *s)
template&lt;typename T&gt; T pgm_read&lt; T &gt; (const T *addr)
template&lt;typename T&gt; T pgm_read_far&lt; T &gt; (uint_farptr_t addr)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/io.h&gt;
#include &lt;avr/pgmspace.h&gt;
</pre>
<p>The functions in this module provide interfaces for a program to access data stored in program space (flash memory) of the device.</p>

<p><b>Note</b></p>
<p>These functions are an attempt to provide some compatibility with header files that come with IAR C, to make porting applications between different compilers easier. This is not 100% compatibility though (GCC does not have full support for multiple address spaces yet).</p>
<p>If you are working with strings which are completely based in RAM, use the standard string functions described in <b>&lt;string.h&gt;: Strings</b>.</p>

<p>If possible, put your constant tables in the lower 64 KB and use <b>pgm_read_byte_near()</b> or <b>pgm_read_word_near()</b> instead of <b>pgm_read_byte_far()</b> or <b>pgm_read_word_far()</b> since it is more efficient that way, and you can still use the upper 64K for executable code. All functions that are suffixed with a _P <i>require</i> their arguments to be in the lower 64 KB of the flash ROM, as they do not use ELPM instructions. This is normally not a big concern as the linker setup arranges any program space constants declared using the macros from this header file so they are placed right after the interrupt vectors, and in front of any executable code. However, it can become a problem if there are too many of these constants, or for bootloaders on devices with more than 64 KB of ROM. <i>All these functions will not work in that situation.</i></p>

<p>For <b>Xmega</b> devices, make sure the NVM controller command register (NVM.CMD or NVM_CMD) is set to 0x00 (NOP) before using any of these functions.</p> <h2>Macro Definition Documentation</h2> <h3>#define pgm_get_far_address( var)</h3>
<p>This macro evaluates to a <b>uint_farptr_t</b> 32-bit &quot;far&quot; pointer (only 24 bits used) to data even beyond the 64 KiB limit for the 16-bit ordinary pointer. It is similar to the '&amp;' operator, with some limitations. Example:</p>

<pre>#include &lt;avr/pgmspace.h&gt;
// Section .progmemx.data is located after all the code sections.
PROGMEM_FAR
const int data[] = { 2, 3, 5, 7, 9, 11 };
int get_data (uint8_t idx)
{
    uint_farptr_t pdata = pgm_get_far_address (data[0]);
    return pgm_read_int_far (pdata + idx * sizeof(int));
}
</pre>
<p>Comments:</p>

<ul> <li>The overhead is minimal and it's mainly due to the 32-bit size operation.</li> <li>24 bit sizes guarantees the code compatibility for use in future devices.</li> <li>var has to be resolved at link-time as an existing symbol, i.e. a simple variable name, an array name, or an array or structure element provided the offset is known at compile-time, and var is located in static storage, etc.</li>
</ul> <h3>#define pgm_read_byte( __addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_byte_near(__addr)</pre>

<p>Read a byte from the program space with a 16-bit (near) nyte-address.</p> <h3>#define pgm_read_byte_far( __addr)</h3>
<p><b>Value:</b></p>
<pre>__ELPM (__addr)</pre>

<p>Read a byte from the program space with a 32-bit (far) byte-address.</p> <h3>#define pgm_read_byte_near( __addr)</h3>
<p><b>Value:</b></p>
<pre>__LPM ((uint16_t)(__addr))</pre>

<p>Read a byte from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_dword( __addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_dword_near(__addr)</pre>

<p>Read a double word from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_dword_far( __addr)</h3>
<p><b>Value:</b></p>
<pre>__ELPM_dword (__addr)</pre>

<p>Read a double word from the program space with a 32-bit (far) byte-address.</p> <h3>#define pgm_read_dword_near( __addr)</h3>
<p><b>Value:</b></p>
<pre>    __LPM_dword ((uint16_t)(__addr))</pre>

<p>Read a double word from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_float_near( addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_float (addr)</pre>

<p>Read a float from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_ptr( __addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_ptr_near(__addr)</pre>

<p>Read a pointer from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_ptr_far( __addr)</h3>
<p><b>Value:</b></p>
<pre>((void*) __ELPM_word (__addr))</pre>

<p>Read a pointer from the program space with a 32-bit (far) byte-address.</p> <h3>#define pgm_read_ptr_near( __addr)</h3>
<p><b>Value:</b></p>
<pre>    ((void*) __LPM_word ((uint16_t)(__addr)))</pre>

<p>Read a pointer from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_qword( __addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_qword_near(__addr)</pre>

<p>Read a quad-word from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_qword_far( __addr)</h3>
<p><b>Value:</b></p>
<pre>__ELPM_qword (__addr)</pre>

<p>Read a quad-word from the program space with a 32-bit (far) byte-address.</p> <h3>#define pgm_read_qword_near( __addr)</h3>
<p><b>Value:</b></p>
<pre>__LPM_qword ((uint16_t)(__addr))</pre>

<p>Read a quad-word from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_word( __addr)</h3>
<p><b>Value:</b></p>
<pre>pgm_read_word_near(__addr)</pre>

<p>Read a word from the program space with a 16-bit (near) byte-address.</p> <h3>#define pgm_read_word_far( __addr)</h3>
<p><b>Value:</b></p>
<pre>__ELPM_word (__addr)</pre>

<p>Read a word from the program space with a 32-bit (far) byte-address.</p> <h3>#define pgm_read_word_near( __addr)</h3>
<p><b>Value:</b></p>
<pre>__LPM_word ((uint16_t)(__addr))</pre>

<p>Read a word from the program space with a 16-bit (near) byte-address.</p> <h3>#define PROGMEM __attribute__((__progmem__))</h3>
<p>Attribute to use in order to declare an object being located in flash ROM.</p> <h3>#define PROGMEM_FAR __attribute__((__section__('.progmemx.data')))</h3>
<p>Attribute to use in order to declare an object being located in far flash ROM. This is similar to <b>PROGMEM</b>, except that it puts the static storage object in section <b>.progmemx.data</b><b>. In order to access the object, the </b>pgm_read_*_far<b> and </b>_PF<b> functions declare in this header can be used. In order to get its address, see </b><b>pgm_get_far_address()</b><b>.</b></p>

<p>It only makes sense to put read-only objects in this section, though the compiler does not diagnose when this is not the case.</p> <h3>#define PSTR( str)</h3>
<p><b>Value:</b></p>
<pre>({ static const PROGMEM char c[] = (str); &amp;c[0]; })</pre>

<p>Used to declare a static pointer to a string in program space.</p> <h3>#define PSTR_FAR( str)</h3>
<p><b>Value:</b></p>
<pre>({ static const PROGMEM_FAR char c[] = (str); pgm_get_far_address(c[0]); })</pre>

<p>Used to define a string literal in far program space, and to return its address of type <b>uint_farptr_t</b>.</p> <h2>Function Documentation</h2> <h3>void * memccpy_P (void * dest, const void * src, int val, size_t len) [extern]</h3>
<p>This function is similar to <b>memccpy()</b> except that src is pointer to a string in program space.</p> <h3>const void * memchr_P (const void * s, int val, size_t len) [extern]</h3>
<p>Scan flash memory for a character. The <b>memchr_P()</b> function scans the first len bytes of the flash memory area pointed to by s for the character val. The first byte to match val (interpreted as an unsigned character) stops the operation.</p>

<p><b>Returns</b></p>
<p>The <b>memchr_P()</b> function returns a pointer to the matching byte or NULL if the character does not occur in the given memory area.</p> <h3>int memcmp_P (const void * s1, const void * s2, size_t len) [extern]</h3>
<p>Compare memory areas. The <b>memcmp_P()</b> function compares the first len bytes of the memory areas s1 and flash s2. The comparision is performed using unsigned char operations.</p>

<p><b>Returns</b></p>
<p>The <b>memcmp_P()</b> function returns an integer less than, equal to, or greater than zero if the first len bytes of s1 is found, respectively, to be less than, to match, or be greater than the first len bytes of s2.</p> <h3>int memcmp_PF (const void * s1, <b>uint_farptr_t</b> s2, size_t len) [extern]</h3>
<p>Compare memory areas. The <b>memcmp_PF()</b> function compares the first len bytes of the memory areas s1 and flash s2. The comparision is performed using unsigned char operations. It is an equivalent of <b>memcmp_P()</b> function, except that it is capable working on all FLASH including the exteded area above 64kB.</p>

<p><b>Returns</b></p>
<p>The <b>memcmp_PF()</b> function returns an integer less than, equal to, or greater than zero if the first len bytes of s1 is found, respectively, to be less than, to match, or be greater than the first len bytes of s2.</p> <h3>void * memcpy_P (void * dest, const void * src, size_t n) [extern]</h3>
<p>The <b>memcpy_P()</b> function is similar to <b>memcpy()</b>, except the src string resides in program space.</p>

<p><b>Returns</b></p>
<p>The <b>memcpy_P()</b> function returns a pointer to dest.</p> <h3>void * memcpy_PF (void * dest, <b>uint_farptr_t</b> src, size_t n) [extern]</h3>
<p>Copy a memory block from flash to SRAM. The <b>memcpy_PF()</b> function is similar to <b>memcpy()</b>, except the data is copied from the program space and is addressed using a far pointer.</p>

<p><b>Parameters</b></p>
<p><i>dest</i> A pointer to the destination buffer
<br/>
<i>src</i> A far pointer to the origin of data in flash memory
<br/>
<i>n</i> The number of bytes to be copied</p>
<p><b>Returns</b></p>
<p>The <b>memcpy_PF()</b> function returns a pointer to <i>dst</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>void * memmem_P (const void * s1, size_t len1, const void * s2, size_t len2) [extern]</h3>
<p>The <b>memmem_P()</b> function is similar to <b>memmem()</b> except that s2 is pointer to a string in program space.</p> <h3>const void * memrchr_P (const void * src, int val, size_t len) [extern]</h3>
<p>The <b>memrchr_P()</b> function is like the <b>memchr_P()</b> function, except that it searches backwards from the end of the len bytes pointed to by src instead of forwards from the front. (Glibc, GNU extension.)</p>

<p><b>Returns</b></p>
<p>The <b>memrchr_P()</b> function returns a pointer to the matching byte or NULL if the character does not occur in the given memory area.</p> <h3>template&lt;typename T&gt; T pgm_read&lt; T &gt; (const T * addr)</h3>
<p>Read an object of type T from program memory address addr and return it. This template is only available when macro __pgm_read_template__ is defined.</p> <h3>char pgm_read_char (const char * __addr) [inline], [static]</h3>
<p>Read a char from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>char pgm_read_char_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a char from far byte-address __addr. The address is in the program memory.</p> <h3>double pgm_read_double (const double * __addr) [inline], [static]</h3>
<p>Read a double from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>double pgm_read_double_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a double from far byte-address __addr. The address is in the program memory.</p> <h3>template&lt;typename T&gt; T pgm_read_far&lt; T &gt; (<b>uint_farptr_t</b> addr)</h3>
<p>Read an object of type T from program memory address addr and return it. This template is only available when macro __pgm_read_template__ is defined.</p> <h3>float pgm_read_float (const float * __addr) [inline], [static]</h3>
<p>Read a float from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>float pgm_read_float_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a float from far byte-address __addr. The address is in the program memory.</p> <h3><b>int16_t</b> pgm_read_i16 (const <b>int16_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>int16_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>int16_t</b> pgm_read_i16_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>int16_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3>__int24 pgm_read_i24 (const __int24 * __addr) [inline], [static]</h3>
<p>Read an __int24 from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>__int24 pgm_read_i24_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an __int24 from far byte-address __addr. The address is in the program memory.</p> <h3><b>int32_t</b> pgm_read_i32 (const <b>int32_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>int32_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>int32_t</b> pgm_read_i32_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>int32_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3><b>int64_t</b> pgm_read_i64 (const <b>int64_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>int64_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>int64_t</b> pgm_read_i64_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>int64_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3><b>int8_t</b> pgm_read_i8 (const <b>int8_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>int8_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>int8_t</b> pgm_read_i8_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>int8_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3>int pgm_read_int (const int * __addr) [inline], [static]</h3>
<p>Read an int from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>int pgm_read_int_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an int from far byte-address __addr. The address is in the program memory.</p> <h3>long pgm_read_long (const long * __addr) [inline], [static]</h3>
<p>Read a long from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>long double pgm_read_long_double (const long double * __addr) [inline], [static]</h3>
<p>Read a long double from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>long double pgm_read_long_double_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a long double from far byte-address __addr. The address is in the program memory.</p> <h3>long pgm_read_long_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a long from far byte-address __addr. The address is in the program memory.</p> <h3>long long pgm_read_long_long (const long long * __addr) [inline], [static]</h3>
<p>Read a long long from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>long long pgm_read_long_long_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a long long from far byte-address __addr. The address is in the program memory.</p> <h3>short pgm_read_short (const short * __addr) [inline], [static]</h3>
<p>Read a short from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>short pgm_read_short_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a short from far byte-address __addr. The address is in the program memory.</p> <h3>signed pgm_read_signed (const signed * __addr) [inline], [static]</h3>
<p>Read a signed from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>signed char pgm_read_signed_char (const signed char * __addr) [inline], [static]</h3>
<p>Read a signed char from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>signed char pgm_read_signed_char_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a signed char from far byte-address __addr. The address is in the program memory.</p> <h3>signed pgm_read_signed_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a signed from far byte-address __addr. The address is in the program memory.</p> <h3>signed int pgm_read_signed_int (const signed int * __addr) [inline], [static]</h3>
<p>Read a signed int from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>signed int pgm_read_signed_int_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read a signed int from far byte-address __addr. The address is in the program memory.</p> <h3><b>uint16_t</b> pgm_read_u16 (const <b>uint16_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>uint16_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>uint16_t</b> pgm_read_u16_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>uint16_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3>__uint24 pgm_read_u24 (const __uint24 * __addr) [inline], [static]</h3>
<p>Read an __uint24 from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>__uint24 pgm_read_u24_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an __uint24 from far byte-address __addr. The address is in the program memory.</p> <h3><b>uint32_t</b> pgm_read_u32 (const <b>uint32_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>uint32_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>uint32_t</b> pgm_read_u32_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>uint32_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3><b>uint64_t</b> pgm_read_u64 (const <b>uint64_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>uint64_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>uint64_t</b> pgm_read_u64_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>uint64_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3><b>uint8_t</b> pgm_read_u8 (const <b>uint8_t</b> * __addr) [inline], [static]</h3>
<p>Read an <b>uint8_t</b><b> from 16-bit (near) byte-address </b>__addr<b>. The address is in the lower 64 KiB of program memory.</b></p> <h3><b>uint8_t</b> pgm_read_u8_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an <b>uint8_t</b><b> from far byte-address </b>__addr<b>. The address is in the program memory.</b></p> <h3>unsigned pgm_read_unsigned (const unsigned * __addr) [inline], [static]</h3>
<p>Read an unsigned from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned char pgm_read_unsigned_char (const unsigned char * __addr) [inline], [static]</h3>
<p>Read an unsigned char from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned char pgm_read_unsigned_char_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned char from far byte-address __addr. The address is in the program memory.</p> <h3>unsigned pgm_read_unsigned_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned from far byte-address __addr. The address is in the program memory.</p> <h3>unsigned int pgm_read_unsigned_int (const unsigned int * __addr) [inline], [static]</h3>
<p>Read an unsigned int from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned int pgm_read_unsigned_int_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned int from far byte-address __addr. The address is in the program memory.</p> <h3>unsigned long pgm_read_unsigned_long (const unsigned long * __addr) [inline], [static]</h3>
<p>Read an unsigned long from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned long pgm_read_unsigned_long_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned long from far byte-address __addr. The address is in the program memory.</p> <h3>unsigned long long pgm_read_unsigned_long_long (const unsigned long long * __addr) [inline], [static]</h3>
<p>Read an unsigned long long from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned long long pgm_read_unsigned_long_long_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned long long from far byte-address __addr. The address is in the program memory.</p> <h3>unsigned short pgm_read_unsigned_short (const unsigned short * __addr) [inline], [static]</h3>
<p>Read an unsigned short from 16-bit (near) byte-address __addr. The address is in the lower 64 KiB of program memory.</p> <h3>unsigned short pgm_read_unsigned_short_far (<b>uint_farptr_t</b> __addr) [inline], [static]</h3>
<p>Read an unsigned short from far byte-address __addr. The address is in the program memory.</p> <h3>int strcasecmp_P (const char * s1, const char * s2) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strcasecmp_P()</b> function compares the two strings s1 and s2, ignoring the case of the characters.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to a string in the devices SRAM.
<br/>
<i>s2</i> A pointer to a string in the devices Flash.</p>
<p><b>Returns</b></p>
<p>The <b>strcasecmp_P()</b> function returns an integer less than, equal to, or greater than zero if s1 is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strcasecmp_P()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>int strcasecmp_PF (const char * s1, <b>uint_farptr_t</b> s2) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strcasecmp_PF()</b> function compares the two strings <i>s1</i> and <i>s2</i>, ignoring the case of the characters.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to the first string in SRAM
<br/>
<i>s2</i> A far pointer to the second string in Flash</p>
<p><b>Returns</b></p>
<p>The <b>strcasecmp_PF()</b> function returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be less than, to match, or be greater than <i>s2</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strcasestr_P (const char * s1, const char * s2) [extern]</h3>
<p>This funtion is similar to <b>strcasestr()</b> except that s2 is pointer to a string in program space.</p> <h3>char * strcat_P (char * dest, const char * src) [extern]</h3>
<p>The <b>strcat_P()</b> function is similar to <b>strcat()</b> except that the <i>src</i> string must be located in program space (flash).</p>

<p><b>Returns</b></p>
<p>The <b>strcat()</b> function returns a pointer to the resulting string <i>dest</i>.</p> <h3>char * strcat_PF (char * dst, <b>uint_farptr_t</b> src) [extern]</h3>
<p>Concatenates two strings. The <b>strcat_PF()</b> function is similar to <b>strcat()</b> except that the <i>src</i> string must be located in program space (flash) and is addressed using a far pointer</p>

<p><b>Parameters</b></p>
<p><i>dst</i> A pointer to the destination string in SRAM
<br/>
<i>src</i> A far pointer to the string to be appended in Flash</p>
<p><b>Returns</b></p>
<p>The <b>strcat_PF()</b> function returns a pointer to the resulting string <i>dst</i>. The contents of RAMPZ SFR are undefined when the function returns</p> <h3>const char * strchr_P (const char * s, int val) [extern]</h3>
<p>Locate character in program space string. The <b>strchr_P()</b> function locates the first occurrence of val (converted to a char) in the string pointed to by s in program space. The terminating null character is considered to be part of the string.</p>

<p>The <b>strchr_P()</b> function is similar to <b>strchr()</b> except that s is pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strchr_P()</b> function returns a pointer to the matched character or NULL if the character is not found.</p> <h3><b>uint_farptr_t</b> strchr_PF (<b>uint_farptr_t</b> s, int val) [extern]</h3>
<p>Locate character in far program space string. The <b>strchr_PF()</b> function locates the first occurrence of val (converted to a char) in the string pointed to by s in far program space. The terminating null character is considered to be part of the string.</p>

<p>The <b>strchr_PF()</b> function is similar to <b>strchr()</b> except that s is a far pointer to a string in program space that's <i>not</i> <i>required</i> to be located in the lower 64 KiB block like it is the case for <b>strchr_P()</b>.</p>

<p><b>Returns</b></p>
<p>The <b>strchr_PF()</b> function returns a far pointer to the matched character or 0 if the character is not found.</p> <h3>const char * strchrnul_P (const char * s, int c) [extern]</h3>
<p>The <b>strchrnul_P()</b> function is like <b>strchr_P()</b> except that if c is not found in s, then it returns a pointer to the null byte at the end of s, rather than NULL. (Glibc, GNU extension.)</p>

<p><b>Returns</b></p>
<p>The <b>strchrnul_P()</b> function returns a pointer to the matched character, or a pointer to the null byte at the end of s (i.e., s+strlen(s)) if the character is not found.</p> <h3>int strcmp_P (const char * s1, const char * s2) [extern]</h3>
<p>The <b>strcmp_P()</b> function is similar to <b>strcmp()</b> except that s2 is pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strcmp_P()</b> function returns an integer less than, equal to, or greater than zero if s1 is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strcmp_P()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>int strcmp_PF (const char * s1, <b>uint_farptr_t</b> s2) [extern]</h3>
<p>Compares two strings. The <b>strcmp_PF()</b> function is similar to <b>strcmp()</b> except that <i>s2</i> is a far pointer to a string in program space.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to the first string in SRAM
<br/>
<i>s2</i> A far pointer to the second string in Flash</p>
<p><b>Returns</b></p>
<p>The <b>strcmp_PF()</b> function returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be less than, to match, or be greater than <i>s2</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strcpy_P (char * dest, const char * src) [extern]</h3>
<p>The <b>strcpy_P()</b> function is similar to <b>strcpy()</b> except that src is a pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strcpy_P()</b> function returns a pointer to the destination string dest.</p> <h3>char * strcpy_PF (char * dst, <b>uint_farptr_t</b> src) [extern]</h3>
<p>Duplicate a string. The <b>strcpy_PF()</b> function is similar to <b>strcpy()</b> except that <i>src</i> is a far pointer to a string in program space.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> A pointer to the destination string in SRAM
<br/>
<i>src</i> A far pointer to the source string in Flash</p>
<p><b>Returns</b></p>
<p>The <b>strcpy_PF()</b> function returns a pointer to the destination string <i>dst</i>. The contents of RAMPZ SFR are undefined when the funcion returns.</p> <h3>size_t strcspn_P (const char * s, const char * reject) [extern]</h3>
<p>The <b>strcspn_P()</b> function calculates the length of the initial segment of s which consists entirely of characters not in reject. This function is similar to <b>strcspn()</b> except that reject is a pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strcspn_P()</b> function returns the number of characters in the initial segment of s which are not in the string reject. The terminating zero is not considered as a part of string.</p> <h3>size_t strlcat_P (char * dst, const char * src, size_t siz) [extern]</h3>
<p>Concatenate two strings. The <b>strlcat_P()</b> function is similar to <b>strlcat()</b>, except that the src string must be located in program space (flash).</p>

<p>Appends src to string dst of size siz (unlike <b>strncat()</b>, siz is the full size of dst, not space left). At most siz-1 characters will be copied. Always NULL terminates (unless siz &lt;= strlen(dst)).</p>

<p><b>Returns</b></p>
<p>The <b>strlcat_P()</b> function returns strlen(src) + MIN(siz, strlen(initial dst)). If retval &gt;= siz, truncation occurred.</p> <h3>size_t strlcat_PF (char * dst, <b>uint_farptr_t</b> src, size_t n) [extern]</h3>
<p>Concatenate two strings. The <b>strlcat_PF()</b> function is similar to <b>strlcat()</b>, except that the <i>src</i> string must be located in program space (flash) and is addressed using a far pointer.</p>

<p>Appends src to string dst of size <i>n</i> (unlike <b>strncat()</b>, <i>n</i> is the full size of <i>dst</i>, not space left). At most <i>n-1</i> characters will be copied. Always NULL terminates (unless <i>n</i> &lt;= strlen(<i>dst</i>)).</p>

<p><b>Parameters</b></p>
<p><i>dst</i> A pointer to the destination string in SRAM
<br/>
<i>src</i> A far pointer to the source string in Flash
<br/>
<i>n</i> The total number of bytes allocated to the destination string</p>
<p><b>Returns</b></p>
<p>The <b>strlcat_PF()</b> function returns strlen(<i>src</i>) + MIN(<i>n</i>, strlen(initial <i>dst</i>)). If retval &gt;= <i>n</i>, truncation occurred. The contents of RAMPZ SFR are undefined when the funcion returns.</p> <h3>size_t strlcpy_P (char * dst, const char * src, size_t siz) [extern]</h3>
<p>Copy a string from progmem to RAM. Copy src to string dst of size siz. At most siz-1 characters will be copied. Always NULL terminates (unless siz == 0). The <b>strlcpy_P()</b> function is similar to <b>strlcpy()</b> except that the src is pointer to a string in memory space.</p>

<p><b>Returns</b></p>
<p>The <b>strlcpy_P()</b> function returns strlen(src). If retval &gt;= siz, truncation occurred.</p> <h3>size_t strlcpy_PF (char * dst, <b>uint_farptr_t</b> src, size_t siz) [extern]</h3>
<p>Copy a string from progmem to RAM. Copy src to string dst of size siz. At most siz-1 characters will be copied. Always NULL terminates (unless siz == 0).</p>

<p><b>Returns</b></p>
<p>The <b>strlcpy_PF()</b> function returns strlen(src). If retval &gt;= siz, truncation occurred. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>size_t strlen_P (const char * src) [inline], [static]</h3>
<p>The <b>strlen_P()</b> function is similar to <b>strlen()</b>, except that src is a pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strlen_P()</b> function returns the number of characters in src.</p>
<p><b>Note</b></p>
<p><b>strlen_P()</b> is implemented as an inline function in the <b>avr/pgmspace.h</b> header file, which will check if the length of the string is a constant and known at compile time. If it is not known at compile time, the macro will issue a call to __strlen_P() which will then calculate the length of the string as normal.</p> <h3>size_t strlen_PF (<b>uint_farptr_t</b> s) [extern]</h3>
<p>Obtain the length of a string. The <b>strlen_PF()</b> function is similar to <b>strlen()</b>, except that <i>s</i> is a far pointer to a string in program space.</p>

<p><b>Parameters</b></p>
<p><i>s</i> A far pointer to the string in flash</p>
<p><b>Returns</b></p>
<p>The <b>strlen_PF()</b> function returns the number of characters in <i>s</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>int strncasecmp_P (const char * s1, const char * s2, size_t n) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strncasecmp_P()</b> function is similar to <b>strcasecmp_P()</b>, except it only compares the first n characters of s1.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to a string in the devices SRAM.
<br/>
<i>s2</i> A pointer to a string in the devices Flash.
<br/>
<i>n</i> The maximum number of bytes to compare.</p>
<p><b>Returns</b></p>
<p>The <b>strncasecmp_P()</b> function returns an integer less than, equal to, or greater than zero if s1 (or the first n bytes thereof) is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strncasecmp_P()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>int strncasecmp_PF (const char * s1, <b>uint_farptr_t</b> s2, size_t n) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strncasecmp_PF()</b> function is similar to <b>strcasecmp_PF()</b>, except it only compares the first <i>n</i> characters of <i>s1</i> and the string in flash is addressed using a far pointer.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to a string in SRAM
<br/>
<i>s2</i> A far pointer to a string in Flash
<br/>
<i>n</i> The maximum number of bytes to compare</p>
<p><b>Returns</b></p>
<p>The <b>strncasecmp_PF()</b> function returns an integer less than, equal to, or greater than zero if <i>s1</i> (or the first <i>n</i> bytes thereof) is found, respectively, to be less than, to match, or be greater than <i>s2</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strncat_P (char * dest, const char * src, size_t len) [extern]</h3>
<p>Concatenate two strings. The <b>strncat_P()</b> function is similar to <b>strncat()</b>, except that the <i>src</i> string must be located in program space (flash).</p>

<p><b>Returns</b></p>
<p>The <b>strncat_P()</b> function returns a pointer to the resulting string dest.</p> <h3>char * strncat_PF (char * dst, <b>uint_farptr_t</b> src, size_t n) [extern]</h3>
<p>Concatenate two strings. The <b>strncat_PF()</b> function is similar to <b>strncat()</b>, except that the <i>src</i> string must be located in program space (flash) and is addressed using a far pointer.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> A pointer to the destination string in SRAM
<br/>
<i>src</i> A far pointer to the source string in Flash
<br/>
<i>n</i> The maximum number of bytes to append</p>
<p><b>Returns</b></p>
<p>The <b>strncat_PF()</b> function returns a pointer to the resulting string <i>dst</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>int strncmp_P (const char * s1, const char * s2, size_t n) [extern]</h3>
<p>The <b>strncmp_P()</b> function is similar to <b>strcmp_P()</b> except it only compares the first (at most) n characters of s1 and s2.</p>

<p><b>Returns</b></p>
<p>The <b>strncmp_P()</b> function returns an integer less than, equal to, or greater than zero if s1 (or the first n bytes thereof) is found, respectively, to be less than, to match, or be greater than s2.</p> <h3>int strncmp_PF (const char * s1, <b>uint_farptr_t</b> s2, size_t n) [extern]</h3>
<p>Compare two strings with limited length. The <b>strncmp_PF()</b> function is similar to <b>strcmp_PF()</b> except it only compares the first (at most) <i>n</i> characters of <i>s1</i> and <i>s2</i>.</p>

<p><b>Parameters</b></p>
<p><i>s1</i> A pointer to the first string in SRAM
<br/>
<i>s2</i> A far pointer to the second string in Flash
<br/>
<i>n</i> The maximum number of bytes to compare</p>
<p><b>Returns</b></p>
<p>The <b>strncmp_PF()</b> function returns an integer less than, equal to, or greater than zero if <i>s1</i> (or the first <i>n</i> bytes thereof) is found, respectively, to be less than, to match, or be greater than <i>s2</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strncpy_P (char * dest, const char * src, size_t n) [extern]</h3>
<p>The <b>strncpy_P()</b> function is similar to <b>strcpy_P()</b> except that not more than n bytes of src are copied. Thus, if there is no null byte among the first n bytes of src, the result will not be null-terminated.</p>

<p>In the case where the length of src is less than that of n, the remainder of dest will be padded with nulls.</p>

<p><b>Returns</b></p>
<p>The <b>strncpy_P()</b> function returns a pointer to the destination string dest.</p> <h3>char * strncpy_PF (char * dst, <b>uint_farptr_t</b> src, size_t n) [extern]</h3>
<p>Duplicate a string until a limited length. The <b>strncpy_PF()</b> function is similar to <b>strcpy_PF()</b> except that not more than <i>n</i> bytes of <i>src</i> are copied. Thus, if there is no null byte among the first <i>n</i> bytes of <i>src</i>, the result will not be null-terminated.</p>

<p>In the case where the length of <i>src</i> is less than that of <i>n</i>, the remainder of <i>dst</i> will be padded with nulls.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> A pointer to the destination string in SRAM
<br/>
<i>src</i> A far pointer to the source string in Flash
<br/>
<i>n</i> The maximum number of bytes to copy</p>
<p><b>Returns</b></p>
<p>The <b>strncpy_PF()</b> function returns a pointer to the destination string <i>dst</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>size_t strnlen_P (const char * src, size_t len) [extern]</h3>
<p>Determine the length of a fixed-size string. The <b>strnlen_P()</b> function is similar to <b>strnlen()</b>, except that src is a pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The strnlen_P function returns strlen_P(src), if that is less than len, or len if there is no '\0' character among the first len characters pointed to by src.</p> <h3>size_t strnlen_PF (<b>uint_farptr_t</b> s, size_t len) [extern]</h3>
<p>Determine the length of a fixed-size string. The <b>strnlen_PF()</b> function is similar to <b>strnlen()</b>, except that <i>s</i> is a far pointer to a string in program space.</p>

<p><b>Parameters</b></p>
<p><i>s</i> A far pointer to the string in Flash
<br/>
<i>len</i> The maximum number of length to return</p>
<p><b>Returns</b></p>
<p>The strnlen_PF function returns strlen_P(<i>s</i>), if that is less than <i>len</i>, or <i>len</i> if there is no '\0' character among the first <i>len</i> characters pointed to by <i>s</i>. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strpbrk_P (const char * s, const char * accept) [extern]</h3>
<p>The <b>strpbrk_P()</b> function locates the first occurrence in the string s of any of the characters in the flash string accept. This function is similar to <b>strpbrk()</b> except that accept is a pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strpbrk_P()</b> function returns a pointer to the character in s that matches one of the characters in accept, or NULL if no such character is found. The terminating zero is not considered as a part of string: if one or both args are empty, the result will NULL.</p> <h3>const char * strrchr_P (const char * s, int val) [extern]</h3>
<p>Locate character in string. The <b>strrchr_P()</b> function returns a pointer to the last occurrence of the character val in the flash string s.</p>

<p><b>Returns</b></p>
<p>The <b>strrchr_P()</b> function returns a pointer to the matched character or NULL if the character is not found.</p> <h3>char * strstr_P (const char * s1, const char * s2) [extern]</h3>
<p>Locate a substring. The <b>strstr_P()</b> function finds the first occurrence of the substring s2 in the string s1. The terminating '\0' characters are not compared. The <b>strstr_P()</b> function is similar to <b>strstr()</b> except that s2 is pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strstr_P()</b> function returns a pointer to the beginning of the substring, or NULL if the substring is not found. If s2 points to a string of zero length, the function returns s1.</p> <h3>char * strstr_PF (const char * s1, <b>uint_farptr_t</b> s2) [extern]</h3>
<p>Locate a substring. The <b>strstr_PF()</b> function finds the first occurrence of the substring s2 in the string s1. The terminating '\0' characters are not compared. The <b>strstr_PF()</b> function is similar to <b>strstr()</b> except that s2 is a far pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strstr_PF()</b> function returns a pointer to the beginning of the substring, or NULL if the substring is not found. If s2 points to a string of zero length, the function returns s1. The contents of RAMPZ SFR are undefined when the function returns.</p> <h3>char * strtok_P (char * s, const char * delim) [extern]</h3>
<p>Parses the string into tokens. <b>strtok_P()</b> parses the string s into tokens. The first call to <b>strtok_P()</b> should have s as its first argument. Subsequent calls should have the first argument set to NULL. If a token ends with a delimiter, this delimiting character is overwritten with a '\0' and a pointer to the next character is saved for the next call to <b>strtok_P()</b>. The delimiter string delim may be different for each call.</p>

<p>The <b>strtok_P()</b> function is similar to <b>strtok()</b> except that delim is pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strtok_P()</b> function returns a pointer to the next token or NULL when no more tokens are found.</p>
<p><b>Note</b></p>
<p><b>strtok_P()</b> is NOT reentrant. For a reentrant version of this function see <b>strtok_rP()</b>.</p> <h3>char * strtok_rP (char * string, const char * delim, char ** last) [extern]</h3>
<p>Parses string into tokens. The <b>strtok_rP()</b> function parses string into tokens. The first call to <b>strtok_rP()</b> should have string as its first argument. Subsequent calls should have the first argument set to NULL. If a token ends with a delimiter, this delimiting character is overwritten with a '\0' and a pointer to the next character is saved for the next call to <b>strtok_rP()</b>. The delimiter string delim may be different for each call. last is a user allocated char* pointer. It must be the same while parsing the same string. <b>strtok_rP()</b> is a reentrant version of <b>strtok_P()</b>.</p>

<p>The <b>strtok_rP()</b> function is similar to <b>strtok_r()</b> except that delim is pointer to a string in program space.</p>

<p><b>Returns</b></p>
<p>The <b>strtok_rP()</b> function returns a pointer to the next token or NULL when no more tokens are found.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
