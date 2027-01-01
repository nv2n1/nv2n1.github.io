---
title: "eeprom_update_long_double(3)"
name: "eeprom_update_long_double"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eeprom_update_long_double/"
description: "avr_eeprom – <avr/eeprom.h>: EEPROM handling"
---

<p>avr_eeprom – &lt;avr/eeprom.h&gt;: EEPROM handling</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define EEMEM __attribute__((__section__('.eeprom')))
#define eeprom_is_ready()
#define eeprom_busy_wait()</code></pre><h3>Functions</h3><pre><code>uint8_t eeprom_read_byte (const uint8_t *__p)
uint16_t eeprom_read_word (const uint16_t *__p)
uint32_t eeprom_read_dword (const uint32_t *__p)
uint64_t eeprom_read_qword (const uint64_t *__p)
float eeprom_read_float (const float *__p)
double eeprom_read_double (const double *__p)
long double eeprom_read_long_double (const long double *__p)
void eeprom_read_block (void *__dst, const void *__src, size_t __n)
void eeprom_write_byte (uint8_t *__p, uint8_t __value)
void eeprom_write_word (uint16_t *__p, uint16_t __value)
void eeprom_write_dword (uint32_t *__p, uint32_t __value)
void eeprom_write_qword (uint64_t *__p, uint64_t __value)
void eeprom_write_float (float *__p, float __value)
void eeprom_write_double (double *__p, double __value)
void eeprom_write_long_double (long double *__p, long double __value)
void eeprom_write_block (const void *__src, void *__dst, size_t __n)
void eeprom_update_byte (uint8_t *__p, uint8_t __value)
void eeprom_update_word (uint16_t *__p, uint16_t __value)
void eeprom_update_dword (uint32_t *__p, uint32_t __value)
void eeprom_update_qword (uint64_t *__p, uint64_t __value)
void eeprom_update_float (float *__p, float __value)
void eeprom_update_double (double *__p, double __value)
void eeprom_update_long_double (long double *__p, long double __value)
void eeprom_update_block (const void *__src, void *__dst, size_t __n)</code></pre><h3>IAR C compatibility defines</h3><pre><code>#define _EEPUT(addr, val)
#define __EEPUT(addr, val)
#define _EEGET(var, addr)
#define __EEGET(var, addr)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/eeprom.h&gt; 
</pre>
<p>This header file declares the interface to some simple library routines suitable for handling the data EEPROM contained in the AVR microcontrollers. The implementation uses a simple polled mode interface. Applications that require interrupt-controlled EEPROM access to ensure that no time will be wasted in spinloops will have to deploy their own implementation.</p>

<p><b>Notes:</b></p>  <ul> <li>In addition to the write functions there is a set of update ones. This functions read each byte first and skip the burning if the old value is the same with new. The scaning direction is from high address to low, to obtain quick return in common cases.</li> <li>All of the read/write functions first make sure the EEPROM is ready to be accessed. Since this may cause long delays if a write operation is still pending, time-critical applications should first poll the EEPROM e. g. using <b>eeprom_is_ready()</b> before attempting any actual I/O. But this functions does not wait until SELFPRGEN in SPMCSR becomes zero. Do this manually, if your softwate contains the Flash burning.</li> <li>As these functions modify IO registers, they are known to be non-reentrant. If any of these functions are used from both, standard and interrupt context, the applications must ensure proper protection (e.g. by disabling interrupts before accessing them).</li> <li>All write functions force erase_and_write programming mode.</li> <li>For Xmega the EEPROM start address is 0, like other architectures. The reading functions add the 0x2000 value to use EEPROM mapping into data space.</li>
</ul> <h2>Macro Definition Documentation</h2> <h3>#define __EEGET( var, addr)</h3>
<p><b>Value:</b></p>
<pre>(var) = eeprom_read_byte ((const uint8_t *)(addr))</pre>

<p>Read a byte from EEPROM. Compatibility define for IAR C.</p> <h3>#define __EEPUT( addr, val)</h3>
<p><b>Value:</b></p>
<pre>eeprom_write_byte ((uint8_t *)(addr), (uint8_t)(val))</pre>

<p>Write a byte to EEPROM. Compatibility define for IAR C.</p> <h3>#define _EEGET( var, addr)</h3>
<p><b>Value:</b></p>
<pre>(var) = eeprom_read_byte ((const uint8_t *)(addr))</pre>

<p>Read a byte from EEPROM. Compatibility define for IAR C.</p> <h3>#define _EEPUT( addr, val)</h3>
<p><b>Value:</b></p>
<pre>eeprom_write_byte ((uint8_t *)(addr), (uint8_t)(val))</pre>

<p>Write a byte to EEPROM. Compatibility define for IAR C.</p> <h3>#define EEMEM __attribute__((__section__('.eeprom')))</h3>
<p>Attribute expression causing a variable to be allocated within the .eeprom section.</p> <h3>#define eeprom_busy_wait()</h3>
<p><b>Value:</b></p>
<pre>do {} while (!eeprom_is_ready())</pre>

<p>Loops until the eeprom is no longer busy.</p>
<p><b>Returns</b></p>
<p>Nothing.</p> <h3>#define eeprom_is_ready()</h3>
<p><b>Returns</b></p>
<p>1 if EEPROM is ready for a new read/write operation, 0 if not.</p> <h2>Function Documentation</h2> <h3>void eeprom_read_block (void * __dst, const void * __src, size_t __n)</h3>
<p>Read a block of <i>__n</i> bytes from EEPROM address <i>__src</i> to SRAM <i>__dst</i>.</p> <h3><b>uint8_t</b> eeprom_read_byte (const <b>uint8_t</b> * __p)</h3>
<p>Read one byte from EEPROM address <i>__p</i>.</p> <h3>double eeprom_read_double (const double * __p)</h3>
<p>Read one double value (little endian) from EEPROM address <i>__p</i>.</p> <h3><b>uint32_t</b> eeprom_read_dword (const <b>uint32_t</b> * __p)</h3>
<p>Read one 32-bit double word (little endian) from EEPROM address <i>__p</i>.</p> <h3>float eeprom_read_float (const float * __p)</h3>
<p>Read one float value (little endian) from EEPROM address <i>__p</i>.</p> <h3>long double eeprom_read_long_double (const long double * __p)</h3>
<p>Read one long double value (little endian) from EEPROM address <i>__p</i>.</p> <h3><b>uint64_t</b> eeprom_read_qword (const <b>uint64_t</b> * __p)</h3>
<p>Read one 64-bit quad word (little endian) from EEPROM address <i>__p</i>.</p> <h3><b>uint16_t</b> eeprom_read_word (const <b>uint16_t</b> * __p)</h3>
<p>Read one 16-bit word (little endian) from EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_block (const void * __src, void * __dst, size_t __n)</h3>
<p>Update a block of <i>__n</i> bytes at EEPROM address <i>__dst</i> from <i>__src</i>.</p>
<p><b>Note</b></p>
<p>The argument order is mismatch with common functions like <b>strcpy()</b>.</p> <h3>void eeprom_update_byte (<b>uint8_t</b> * __p, <b>uint8_t</b> __value)</h3>
<p>Update a byte <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_double (double * __p, double __value)</h3>
<p>Update a double <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_dword (<b>uint32_t</b> * __p, <b>uint32_t</b> __value)</h3>
<p>Update a 32-bit double word <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_float (float * __p, float __value)</h3>
<p>Update a float <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_long_double (long double * __p, long double __value)</h3>
<p>Update a long double <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_qword (<b>uint64_t</b> * __p, <b>uint64_t</b> __value)</h3>
<p>Update a 64-bit quad word <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_update_word (<b>uint16_t</b> * __p, <b>uint16_t</b> __value)</h3>
<p>Update a word <i>__value</i> at EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_block (const void * __src, void * __dst, size_t __n)</h3>
<p>Write a block of <i>__n</i> bytes to EEPROM address <i>__dst</i> from <i>__src</i>.</p>
<p><b>Note</b></p>
<p>The argument order is mismatch with common functions like <b>strcpy()</b>.</p> <h3>void eeprom_write_byte (<b>uint8_t</b> * __p, <b>uint8_t</b> __value)</h3>
<p>Write a byte <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_double (double * __p, double __value)</h3>
<p>Write a double <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_dword (<b>uint32_t</b> * __p, <b>uint32_t</b> __value)</h3>
<p>Write a 32-bit double word <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_float (float * __p, float __value)</h3>
<p>Write a float <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_long_double (long double * __p, long double __value)</h3>
<p>Write a long double <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_qword (<b>uint64_t</b> * __p, <b>uint64_t</b> __value)</h3>
<p>Write a 64-bit quad word <i>__value</i> to EEPROM address <i>__p</i>.</p> <h3>void eeprom_write_word (<b>uint16_t</b> * __p, <b>uint16_t</b> __value)</h3>
<p>Write a word <i>__value</i> to EEPROM address <i>__p</i>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
