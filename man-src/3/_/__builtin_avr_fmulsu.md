---
title: "__builtin_avr_fmulsu(3)"
name: "__builtin_avr_fmulsu"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__builtin_avr_fmulsu/"
description: "avr_builtins – <avr/builtins.h>: avr-gcc builtins documentation"
---

<p>avr_builtins – &lt;avr/builtins.h&gt;: avr-gcc builtins documentation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void __builtin_avr_sei (void)
void __builtin_avr_cli (void)
void __builtin_avr_sleep (void)
void __builtin_avr_wdr (void)
uint8_t __builtin_avr_swap (uint8_t __b)
uint16_t __builtin_avr_fmul (uint8_t __a, uint8_t __b)
int16_t __builtin_avr_fmuls (int8_t __a, int8_t __b)
int16_t __builtin_avr_fmulsu (int8_t __a, uint8_t __b)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/builtins.h&gt; 
</pre>
<p><b>Note</b></p>
<p>This file only documents some avr-gcc builtins. For functions built-in in the compiler, there should be no prototype declarations.</p>
<p>See also the GCC documentation for a full list of avr-gcc builtins.</p> <h2>Function Documentation</h2> <h3>void __builtin_avr_cli (void ) [extern]</h3>
<p>Disables all interrupts by clearing the global interrupt mask.</p> <h3><b>uint16_t</b> __builtin_avr_fmul (<b>uint8_t</b> __a, <b>uint8_t</b> __b) [extern]</h3>
<p>Emits an FMUL (fractional multiply unsigned) instruction.</p> <h3><b>int16_t</b> __builtin_avr_fmuls (<b>int8_t</b> __a, <b>int8_t</b> __b) [extern]</h3>
<p>Emits an FMUL (fractional multiply signed) instruction.</p> <h3><b>int16_t</b> __builtin_avr_fmulsu (<b>int8_t</b> __a, <b>uint8_t</b> __b) [extern]</h3>
<p>Emits an FMUL (fractional multiply signed with unsigned) instruction.</p> <h3>void __builtin_avr_sei (void ) [extern]</h3>
<p>Enables interrupts by setting the global interrupt mask.</p> <h3>void __builtin_avr_sleep (void ) [extern]</h3>
<p>Emits a SLEEP instruction.</p> <h3><b>uint8_t</b> __builtin_avr_swap (<b>uint8_t</b> __b) [extern]</h3>
<p>Emits a SWAP (nibble swap) instruction on __b.</p> <h3>void __builtin_avr_wdr (void ) [extern]</h3>
<p>Emits a WDR (watchdog reset) instruction.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
