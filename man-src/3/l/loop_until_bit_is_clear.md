---
title: "loop_until_bit_is_clear(3)"
name: "loop_until_bit_is_clear"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loop_until_bit_is_clear/"
description: "avr_sfr – <avr/sfr_defs.h>: Special function registers"
---

<p>avr_sfr – &lt;avr/sfr_defs.h&gt;: Special function registers</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Additional notes from &lt;avr/sfr_defs.h&gt;</p><h3>Bit manipulation</h3><pre><code>#define _BV(bit)</code></pre><h3>IO register bit manipulation</h3><pre><code>#define bit_is_set(sfr, bit)
#define bit_is_clear(sfr, bit)
#define loop_until_bit_is_set(sfr, bit)
#define loop_until_bit_is_clear(sfr, bit)</code></pre><h2>Detailed Description</h2>
<p>When working with microcontrollers, many tasks usually consist of controlling internal peripherals, or external peripherals that are connected to the device. The entire IO address space is made available as <i>memory-mapped IO</i>, i.e. it can be accessed using all the MCU instructions that are applicable to normal data memory. For most AVR devices, the IO register space is mapped into the data memory address space with an offset of 0x20 since the bottom of this space is reserved for direct access to the MCU registers. (Actual SRAM is available only behind the IO register area, starting at some specific address depending on the device.)</p>

<p>For example the user can access memory-mapped IO registers as if they were globally defined variables like this:</p>

<pre>PORTA = 0x33;
unsigned char foo = PINA;</pre>
<p>The compiler will choose the correct instruction sequence to generate based on the address of the register being accessed.</p>

<p>The advantage of using the memory-mapped registers in C programs is that it makes the programs more portable to other C compilers for the AVR platform.</p>

<p>Note that special care must be taken when accessing some of the 16-bit timer IO registers where access from both the main program and within an interrupt context can happen. See <b>Why do some 16-bit timer registers sometimes get trashed?</b>.</p>

<p><b>Porting programs that use the deprecated sbi/cbi macros</b></p>  <p>Access to the AVR single bit set and clear instructions are provided via the standard C bit manipulation commands. The sbi and cbi macros are no longer directly supported. sbi (sfr,bit) can be replaced by sfr |= <b>_BV(bit)</b> .</p>

<p>i.e.: <b>sbi(PORTB, PB1)</b>; is now PORTB |= <b>_BV(PB1)</b>;</p>

<p>This actually is more flexible than having sbi directly, as the optimizer will use a hardware sbi if appropriate, or a read/or/write operation if not appropriate. You do not need to keep track of which registers sbi/cbi will operate on.</p>

<p>Likewise, cbi (sfr,bit) is now sfr &amp;= ~(<b>_BV(bit)</b>);</p> <h2>Macro Definition Documentation</h2> <h3>#define _BV( bit)</h3>
<p><b>Value:</b></p>
<pre>(1 &lt;&lt; (bit))</pre>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p>Converts a bit number into a byte value.</p>

<p><b>Note</b></p>
<p>The bit shift is performed by the compiler which then inserts the result into the code. Thus, there is no run-time overhead when using <b>_BV()</b>.</p> <h3>#define bit_is_clear( sfr, bit)</h3>
<p><b>Value:</b></p>
<pre>(!(_SFR_BYTE(sfr) &amp; _BV(bit)))</pre>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p>Test whether bit bit in IO register sfr is clear. This will return non-zero if the bit is clear, and a 0 if the bit is set.</p> <h3>#define bit_is_set( sfr, bit)</h3>
<p><b>Value:</b></p>
<pre>(_SFR_BYTE(sfr) &amp; _BV(bit))</pre>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p>Test whether bit bit in IO register sfr is set. This will return a 0 if the bit is clear, and non-zero if the bit is set.</p> <h3>#define loop_until_bit_is_clear( sfr, bit)</h3>
<p><b>Value:</b></p>
<pre>do { } while (bit_is_set(sfr, bit))</pre>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p>Wait until bit bit in IO register sfr is clear.</p> <h3>#define loop_until_bit_is_set( sfr, bit)</h3>
<p><b>Value:</b></p>
<pre>do { } while (bit_is_clear(sfr, bit))</pre>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p>Wait until bit bit in IO register sfr is set.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
