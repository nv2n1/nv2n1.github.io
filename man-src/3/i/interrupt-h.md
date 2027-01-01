---
title: "interrupt.h(3)"
name: "interrupt-h"
section: "3"
letter: "i"
url: "/docs/linux/man/3-interrupt-h/"
description: "interrupt.h"
---

<p>interrupt.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><p>Global manipulation of the interrupt flag The global interrupt flag is maintained in the I bit of the status register (SREG).</p><p>Handling interrupts frequently requires attention regarding atomic access to objects that could be altered by code running within an interrupt context, see &lt;util/atomic.h&gt;.</p><p>Frequently, interrupts are being disabled for periods of time in order to perform certain operations without being disturbed; see Problems with reordering code for things to be taken into account with respect to compiler optimizations.</p><pre><code>#define sei()
#define cli()</code></pre><p>Macros for writing interrupt handler functions</p><pre><code>#define ISR(vector, attributes)
#define SIGNAL(vector)
#define EMPTY_INTERRUPT(vector)
#define ISR_ALIAS(vector, target_vector)
#define reti()
#define BADISR_vect</code></pre><p>ISR attributes</p><pre><code>#define ISR_BLOCK
#define ISR_NOBLOCK
#define ISR_NAKED
#define ISR_FLATTEN
#define ISR_NOICF
#define ISR_NOGCCISR
#define ISR_ALIASOF(target_vector)</code></pre><h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
