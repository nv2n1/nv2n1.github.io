---
title: "_MemoryBarrier(3)"
name: "_memorybarrier"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_memorybarrier/"
description: "avr_cpufunc – <avr/cpufunc.h>: Special AVR CPU functions"
---

<p>avr_cpufunc – &lt;avr/cpufunc.h&gt;: Special AVR CPU functions</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define _NOP()
#define _MemoryBarrier()</code></pre><h3>Functions</h3><pre><code>void ccp_write_io (volatile uint8_t *__ioaddr, uint8_t __value)
void ccp_write_spm (volatile uint8_t *__ioaddr, uint8_t __value)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/cpufunc.h&gt; 
</pre>
<p>This header file contains macros that access special functions of the AVR CPU which do not fit into any of the other header files.</p> <h2>Macro Definition Documentation</h2> <h3>#define _MemoryBarrier()</h3>
<p>Implement a read/write <i>memory barrier</i>. A memory barrier instructs the compiler to not cache any memory data in registers beyond the barrier. This can sometimes be more effective than blocking certain optimizations by declaring some object with a volatile qualifier.</p>

<p>See <b>Problems with reordering code</b> for things to be taken into account with respect to compiler optimizations.</p> <h3>#define _NOP()</h3>
<p>Execute a <i>no operation</i> (NOP) CPU instruction. This should not be used to implement delays, better use the functions from &lt;<b>util/delay_basic.h</b>&gt; or &lt;<b>util/delay.h</b>&gt; for this. For debugging purposes, a NOP can be useful to have an instruction that is guaranteed to be not optimized away by the compiler, so it can always become a breakpoint in the debugger.</p> <h2>Function Documentation</h2> <h3>void ccp_write_io (volatile <b>uint8_t</b> * __ioaddr, <b>uint8_t</b> __value)</h3>
<p>Write <i>__value</i> to IO Register Protected (CCP) IO register at <i>__ioaddr</i>. . See also <b>_PROTECTED_WRITE()</b><b>.</b></p> <h3>void ccp_write_spm (volatile <b>uint8_t</b> * __ioaddr, <b>uint8_t</b> __value)</h3>
<p>Write <i>__value</i> to SPM Instruction Protected (CCP) IO register at <i>__ioaddr</i>. See also <b>_PROTECTED_WRITE_SPM()</b><b>.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
