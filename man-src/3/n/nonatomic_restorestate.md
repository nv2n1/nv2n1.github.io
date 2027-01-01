---
title: "NONATOMIC_RESTORESTATE(3)"
name: "nonatomic_restorestate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nonatomic_restorestate/"
description: "util_atomic – <util/atomic.h> Atomically and Non-Atomically Executed Code Blocks"
---

<p>util_atomic – &lt;util/atomic.h&gt; Atomically and Non-Atomically Executed Code Blocks</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define ATOMIC_BLOCK(type)
#define NONATOMIC_BLOCK(type)
#define ATOMIC_RESTORESTATE
#define ATOMIC_FORCEON
#define NONATOMIC_RESTORESTATE
#define NONATOMIC_FORCEOFF</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;util/atomic.h&gt;
</pre>
<p><b>Note</b></p>
<p>The macros in this header file require the ISO/IEC 9899:1999 (&quot;ISO C99&quot;) feature of for loop variables that are declared inside the for loop itself. For that reason, this header file can only be used if the standard level of the compiler (option --std=) is set to either c99, gnu99 or higher.</p>
<p>The macros in this header file deal with code blocks that are guaranteed to be executed Atomically or Non-Atomically. The term &quot;Atomic&quot; in this context refers to the inability of the respective code to be interrupted.</p>

<p>These macros operate via automatic manipulation of the Global Interrupt Status (I) bit of the SREG register. Exit paths from both block types are all managed automatically without the need for special considerations, i.e. the interrupt status will be restored to the same value it had when entering the respective block (unless ATOMIC_FORCEON or NONATOMIC_FORCEOFF are used).</p>
<p><b>Warning</b></p>
<p>The features in this header are implemented by means of a for loop. This means that commands like break and continue that are located in an atomic block refer to the atomic for loop, not to a loop construct that hosts the atomic block.</p>
<p>A typical example that requires atomic access is a 16 (or more) bit variable that is shared between the main execution path and an ISR. While declaring such a variable as volatile ensures that the compiler will not optimize accesses to it away, it does not guarantee atomic access to it. Assuming the following example:</p>

<pre>#include &lt;stdint.h&gt;
#include &lt;avr/interrupt.h&gt;
#include &lt;avr/io.h&gt;
volatile uint16_t ctr;
ISR(TIMER1_OVF_vect)
{
  ctr--;
}
...
int
main(void)
{
   ...
   ctr = 0x200;
   start_timer();
   while (ctr != 0)
     // wait
       ;
   ...
}</pre>
<p>There is a chance where the main context will exit its wait loop when the variable ctr just reached the value 0xFF. This happens because the compiler cannot natively access a 16-bit variable atomically in an 8-bit CPU. So the variable is for example at 0x100, the compiler then tests the low byte for 0, which succeeds. It then proceeds to test the high byte, but that moment the ISR triggers, and the main context is interrupted. The ISR will decrement the variable from 0x100 to 0xFF, and the main context proceeds. It now tests the high byte of the variable which is (now) also 0, so it concludes the variable has reached 0, and terminates the loop.</p>

<p>Using the macros from this header file, the above code can be rewritten like:</p>

<pre>#include &lt;stdint.h&gt;
#include &lt;avr/interrupt.h&gt;
#include &lt;avr/io.h&gt;
#include &lt;util/atomic.h&gt;
volatile uint16_t ctr;
ISR(TIMER1_OVF_vect)
{
  ctr--;
}
...
int
main(void)
{
   ...
   ctr = 0x200;
   start_timer();
   sei();
   uint16_t ctr_copy;
   do
   {
     ATOMIC_BLOCK(ATOMIC_FORCEON)
     {
       ctr_copy = ctr;
     }
   }
   while (ctr_copy != 0);
   ...
}</pre>
<p>This will install the appropriate interrupt protection before accessing variable ctr, so it is guaranteed to be consistently tested. If the global interrupt state were uncertain before entering the <b>ATOMIC_BLOCK</b>, it should be executed with the parameter <b>ATOMIC_RESTORESTATE</b> rather than <b>ATOMIC_FORCEON</b>.</p>

<p>See <b>Problems with reordering code</b> for things to be taken into account with respect to compiler optimizations.</p> <h2>Macro Definition Documentation</h2> <h3>#define ATOMIC_BLOCK( type)</h3>
<p>Creates a block of code that is guaranteed to be executed atomically. Upon entering the block the Global Interrupt Status flag in SREG is disabled, and re-enabled upon exiting the block from any exit path.</p>

<p>Two possible macro parameters are permitted, <b>ATOMIC_RESTORESTATE</b> and <b>ATOMIC_FORCEON</b>.</p> <h3>#define ATOMIC_FORCEON</h3>
<p>This is a possible parameter for <b>ATOMIC_BLOCK</b>. When used, it will cause the ATOMIC_BLOCK to force the state of the SREG register on exit, enabling the Global Interrupt Status flag bit. This saves a small amount of flash space, a register, and one or more processor cycles, since the previous value of the SREG register does not need to be saved at the start of the block.</p>

<p>Care should be taken that ATOMIC_FORCEON is only used when it is known that interrupts are enabled before the block's execution or when the side effects of enabling global interrupts at the block's completion are known and understood.</p> <h3>#define ATOMIC_RESTORESTATE</h3>
<p>This is a possible parameter for <b>ATOMIC_BLOCK</b>. When used, it will cause the ATOMIC_BLOCK to restore the previous state of the SREG register, saved before the Global Interrupt Status flag bit was disabled. The net effect of this is to make the ATOMIC_BLOCK's contents guaranteed atomic, without changing the state of the Global Interrupt Status flag when execution of the block completes.</p> <h3>#define NONATOMIC_BLOCK( type)</h3>
<p>Creates a block of code that is executed non-atomically. Upon entering the block the Global Interrupt Status flag in SREG is enabled, and disabled upon exiting the block from any exit path. This is useful when nested inside ATOMIC_BLOCK sections, allowing for non-atomic execution of small blocks of code while maintaining the atomic access of the other sections of the parent ATOMIC_BLOCK.</p>

<p>Two possible macro parameters are permitted, <b>NONATOMIC_RESTORESTATE</b> and <b>NONATOMIC_FORCEOFF</b>.</p> <h3>#define NONATOMIC_FORCEOFF</h3>
<p>This is a possible parameter for <b>NONATOMIC_BLOCK</b>. When used, it will cause the NONATOMIC_BLOCK to force the state of the SREG register on exit, disabling the Global Interrupt Status flag bit. This saves a small amout of flash space, a register, and one or more processor cycles, since the previous value of the SREG register does not need to be saved at the start of the block.</p>

<p>Care should be taken that NONATOMIC_FORCEOFF is only used when it is known that interrupts are disabled before the block's execution or when the side effects of disabling global interrupts at the block's completion are known and understood.</p> <h3>#define NONATOMIC_RESTORESTATE</h3>
<p>This is a possible parameter for <b>NONATOMIC_BLOCK</b>. When used, it will cause the NONATOMIC_BLOCK to restore the previous state of the SREG register, saved before the Global Interrupt Status flag bit was enabled. The net effect of this is to make the NONATOMIC_BLOCK's contents guaranteed non-atomic, without changing the state of the Global Interrupt Status flag when execution of the block completes.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
