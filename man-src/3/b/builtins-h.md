---
title: "builtins.h(3)"
name: "builtins-h"
section: "3"
letter: "b"
url: "/docs/linux/man/3-builtins-h/"
description: "builtins.h"
---

<p>builtins.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define __HAS_DELAY_CYCLES 1</code></pre><h3>Functions</h3><pre><code>void __builtin_avr_sei (void)
void __builtin_avr_cli (void)
void __builtin_avr_sleep (void)
void __builtin_avr_wdr (void)
uint8_t __builtin_avr_swap (uint8_t __b)
uint16_t __builtin_avr_fmul (uint8_t __a, uint8_t __b)
int16_t __builtin_avr_fmuls (int8_t __a, int8_t __b)
int16_t __builtin_avr_fmulsu (int8_t __a, uint8_t __b)</code></pre><h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
