---
title: "EMPTY_INTERRUPT(3)"
name: "empty_interrupt"
section: "3"
letter: "e"
url: "/docs/linux/man/3-empty_interrupt/"
description: "avr_interrupts – <avr/interrupt.h>: Interrupts"
---

<p>avr_interrupts – &lt;avr/interrupt.h&gt;: Interrupts</p> <h2>SYNOPSIS</h2>
<h3>Global manipulation of the interrupt flag</h3><p>The global interrupt flag is maintained in the I bit of the status register (SREG).</p><p>Handling interrupts frequently requires attention regarding atomic access to objects that could be altered by code running within an interrupt context, see &lt;util/atomic.h&gt;.</p><pre><code>Frequently, interrupts are being disabled for periods of time in order to perform certain operations without being disturbed; see Problems with reordering code for things to be taken into account with respect to compiler optimizations.
#define sei()
#define cli()</code></pre><h3>Macros for writing interrupt handler functions</h3><pre><code>#define ISR(vector, attributes)
#define SIGNAL(vector)
#define EMPTY_INTERRUPT(vector)
#define ISR_ALIAS(vector, target_vector)
#define reti()
#define BADISR_vect</code></pre><h3>ISR attributes</h3><pre><code>#define ISR_BLOCK
#define ISR_NOBLOCK
#define ISR_NAKED
#define ISR_FLATTEN
#define ISR_NOICF
#define ISR_NOGCCISR
#define ISR_ALIASOF(target_vector)</code></pre><h2>Detailed Description</h2>
<p><b>Note</b></p>
<p>This discussion of interrupts was originally taken from Rich Neswold's document. See <b>Acknowledgments</b>.</p> <h3>Introduction to AVR-LibC's interrupt handling</h3>
<p>It's nearly impossible to find compilers that agree on how to handle interrupt code. Since the C language tries to stay away from machine dependent details, each compiler writer is forced to design their method of support.</p>

<p>In the AVR-GCC environment, the vector table is predefined to point to interrupt routines with predetermined names. By using the appropriate name, your routine will be called when the corresponding interrupt occurs. The device library provides a set of default interrupt routines, which will get used if you don't define your own.</p>

<p>Patching into the vector table is only one part of the problem. The compiler uses, by convention, a set of registers when it's normally executing compiler-generated code. It's important that these registers, as well as the status register, get saved and restored.</p>

<p>These details seem to make interrupt routines a little messy, but all these details are handled by the Interrupt API. An interrupt routine is defined with <b>ISR()</b>. This macro register and mark the routine as an interrupt handler for the specified peripheral. The following is an example definition of a handler for the ADC interrupt.</p>

<pre>#include &lt;avr/interrupt.h&gt;
ISR(ADC_vect)
{
    // user code here
}</pre>
<p>Refer to the chapter explaining <b>assembler programming</b> for an explanation about interrupt routines written solely in assembly.</p>
 <h3>Catch-all interrupt vector</h3>
<p>If an unexpected interrupt occurs (interrupt is enabled but no handler is installed, which usually indicates a bug), then the default action is to reset the device by jumping to the reset vector. You can override this by supplying a function named BADISR_vect which should be defined with <b>ISR()</b> as such. The name BADISR_vect is actually an alias for __vector_default. The latter must be used inside assembly code in case &lt;<b>avr/interrupt.h</b>&gt; is not included.</p>

<pre>#include &lt;avr/interrupt.h&gt;
ISR(BADISR_vect)
{
    // user code here
}</pre> <h3>Nested interrupts</h3>
<p>The AVR hardware clears the global interrupt flag in SREG when an interrupt request is serviced. Thus, normally interrupts will remain disabled inside the handler until the handler exits, where the RETI instruction (that is emitted by the compiler as part of the normal function epilogue for an ISR) will eventually re-enable further interrupts. For that reason, interrupt handlers normally do not nest. For most interrupt handlers, this is the desired behaviour, for some it is even required in order to prevent infinitely recursive interrupts (like UART interrupts, or level-triggered external interrupts). In rare circumstances though it might be desired to re-enable the global interrupt flag as early as possible in the interrupt handler, in order to not defer any other interrupt more than absolutely needed. This could be done using an <b>sei()</b><b> instruction right at the beginning of the interrupt handler, but this still leaves few instructions inside the compiler-generated function prologue to run with global interrupts disabled. The compiler can be instructed to insert a </b>SEI<b> instruction right at the beginning of an interrupt handler by declaring the handler the following way:</b></p>

<pre>ISR(XXX_vect, ISR_NOBLOCK)
{
  ...
}</pre>
<p>where XXX_vect is the name of a valid interrupt vector for the MCU type in question, as explained below.</p>
 <h3>Two vectors sharing the same code</h3>
<p>In some circumstances, the actions to be taken upon two different interrupts might be completely identical so a single implementation for the ISR would suffice. For example, pin-change interrupts arriving from two different ports could logically signal an event that is independent from the actual port (and thus interrupt vector) where it happened. Sharing interrupt vector code can be accomplished using the <b>ISR_ALIASOF()</b> attribute to the <b>ISR</b> macro:</p>

<pre>ISR(PCINT0_vect)
{
  ...
  // Code to handle the event.
}
ISR(PCINT1_vect, ISR_ALIASOF(PCINT0_vect));</pre>
<p><b>Note</b></p>
<p>There is no body to the aliased ISR.</p>
<p>Note that the <b>ISR_ALIASOF()</b> feature requires GCC 4.2 or above (or a patched version of GCC 4.1.x). See the documentation of the <b>ISR_ALIAS()</b> macro for an implementation which is less elegant but could be applied to all compiler versions.</p>
 <h3>Empty interrupt service routines</h3>
<p>In rare circumstances, in interrupt vector does not need any code to be implemented at all. The vector must be declared anyway, so when the interrupt triggers it won't execute the BADISR_vect code (which by default restarts the application).</p>

<p>This could for example be the case for interrupts that are solely enabled for the purpose of getting the controller out of <b>sleep_mode()</b>.</p>

<p>A handler for such an interrupt vector can be declared using the <b>EMPTY_INTERRUPT()</b> macro:</p>

<pre>EMPTY_INTERRUPT(ADC_vect);</pre>
<p><b>Note</b></p>
<p>There is no body to this macro.</p> <h3>Manually defined ISRs</h3>
<p>In some circumstances, the compiler-generated prologue and epilogue of the ISR might not be optimal for the job, and a manually defined ISR could be considered particularly to speedup the interrupt handling.</p>

<p>One solution to this could be to implement the entire ISR as manual assembly code in a separate (assembly) file. See <b>Combining C and assembly source files</b> for an example of how to implement it that way.</p>

<p>Another solution is to still implement the ISR in C language but take over the compiler's job of generating the prologue and epilogue. This can be done using the <b>ISR_NAKED</b> attribute to the <b>ISR()</b> macro. Note that the compiler does not generate <i>anything</i> as prologue or epilogue, so the final <b>reti()</b> must be provided by the actual implementation. SREG must be manually saved if the ISR code modifies it, and the compiler-implied assumption of <b>__zero_reg__</b><b> always being 0 could be wrong (e. g. when interrupting right after of a </b>MUL<b> instruction).</b></p>

<p><b>Warning</b></p>
<p>According to the GCC documentation, only <b>inline assembly</b> is supported in naked functions, like with <b>ISR_NAKED</b>.</p>

<pre>ISR(TIMER1_OVF_vect,  ISR_NAKED)
{
  PORTB |= _BV(0);  // results in SBI which does not affect SREG
  reti();
}</pre> <h3>Choosing the vector: Interrupt vector names</h3>
<p>The interrupt is chosen by supplying one of the vector names in the following table.</p>

<p>There are currently two different styles present for naming the vectors.</p>

<ul> <li>Starting with AVR-LibC v1.4, the style of interrupt vector names is a short phrase for the vector description followed by _vect. The short phrase matches the vector name as described in the datasheet of the respective device (and in the hardware manufacturer's XML/ATDF files), with spaces replaced by an underscore and other non-alphanumeric characters dropped. Using the suffix _vect is intented to improve portability to other C compilers available for the AVR that use a similar naming convention.</li> <li>A <b>deprecated</b> form that uses names starting with SIG_, followed by a relatively verbose but arbitrarily chosen name describing the interrupt vector. This has been the only available style in AVR-LibC up to version 1.2.x. This historical naming style is not recommended for new projects, and some headers require that the macro __AVR_LIBC_DEPRECATED_ENABLE__ is defined so that the SIG_ names ISR names are available.</li>
</ul>
<p><b>Note</b></p>
<p>The <b>ISR()</b> macro cannot really spell-check the argument passed to them. Thus, by misspelling one of the names below used in <b>ISR()</b>, a function will be created that, while possibly being usable as an interrupt function, is not actually wired into the interrupt vector table. The compiler will generate a warning if it detects a suspiciously looking name of an <b>ISR()</b> function (i.e. one that after macro replacement does not start with &quot;__vector_&quot;).</p>
<p>Apart from the <i>NAME</i>_vect<i> macros listed below, for each such ISR name there is also a macro </i><i>NAME</i>_vect_num<i> defined which resolves to the IRQ number. This is the index into the vector table, where indices start at index 0 (the reset vector).</i></p>

<p>See also <b>What ISR names are available for my device?</b> in the FAQ for how find all the IRQ names for a specific device.</p>

<p> <br/> Vector NameDescriptionApplicable for Device</p>

<p>AC0_AC_vect</p>

<p>AC0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>AC1_AC_vect</p>

<p>AC1 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny3214, ATtiny3216, ATtiny3217, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>AC2_AC_vect</p>

<p>AC2 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny3214, ATtiny3216, ATtiny3217, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64</p>

<p>ACA_AC0_vect</p>

<p>AC0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>ACA_AC1_vect</p>

<p>AC1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>ACA_ACW_vect</p>

<p>ACW Window Mode</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>ACB_AC0_vect</p>

<p>AC0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128B1, ATxmega128B3, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64B1, ATxmega64B3</p>

<p>ACB_AC1_vect</p>

<p>AC1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128B1, ATxmega128B3, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64B1, ATxmega64B3</p>

<p>ACB_ACW_vect</p>

<p>ACW Window Mode</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128B1, ATxmega128B3, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64B1, ATxmega64B3</p>

<p>ADC0_ERROR_vect</p>

<p>ADC0 IRQs</p>

<p>ATtiny1624, ATtiny1626, ATtiny1627, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>ADC0_RESRDY_vect</p>

<p>ADC0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>ADC0_SAMPRDY_vect</p>

<p>ADC0 IRQs</p>

<p>ATtiny1624, ATtiny1626, ATtiny1627, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>ADC0_WCMP_vect</p>

<p>ADC0 IRQs</p>

<p>AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p>ADC0_WCOMP_vect</p>

<p>ADC0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817</p>

<p>ADC1_RESRDY_vect</p>

<p>ADC1 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny3214, ATtiny3216, ATtiny3217</p>

<p>ADC1_WCOMP_vect</p>

<p>ADC1 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny3214, ATtiny3216, ATtiny3217</p>

<p>ADC_vect</p>

<p>ADC Conversion Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S2333, AT90S4433, AT90S4434, AT90S8535, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16M1, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32M1, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny15, ATtiny167, ATtiny24, ATtiny24A, ATtiny25, ATtiny26, ATtiny261, ATtiny261A, ATtiny40, ATtiny43U, ATtiny44, ATtiny441, ATtiny44A, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny5, ATtiny828, ATtiny84, ATtiny841, ATtiny84A, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>ADCA_CH0_vect</p>

<p>ADC Channel</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>ADCA_CH0_vect</p>

<p>Interrupt 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>ADCA_CH1_vect</p>

<p>Interrupt 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>ADCA_CH2_vect</p>

<p>Interrupt 2</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>ADCA_CH3_vect</p>

<p>Interrupt 3</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>ADCB_CH0_vect</p>

<p>Interrupt 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128B1, ATxmega128B3, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64B1, ATxmega64B3</p>

<p>ADCB_CH1_vect</p>

<p>Interrupt 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>ADCB_CH2_vect</p>

<p>Interrupt 2</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>ADCB_CH3_vect</p>

<p>Interrupt 3</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>ADC_ADC_vect</p>

<p>Conversion Complete</p>

<p>ATtiny20</p>

<p>ADC_READY_vect</p>

<p>ADC Conversion Complete</p>

<p>ATtiny1634</p>

<p>AES_vect</p>

<p>AES Krypto Unit</p>

<p>ATA5702M322</p>

<p>AESINT_vect</p>

<p>AES</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>AES_INT_vect</p>

<p>AES</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3</p>

<p>AES_Operation_vect</p>

<p>AES Block Operation Ended</p>

<p>AT90SCR100</p>

<p>AES_READY_vect</p>

<p>AES engine Ready</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>ANACOMP0_vect</p>

<p>Analog Comparator 0</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>ANACOMP1_vect</p>

<p>Analog Comparator 1</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>ANACOMP2_vect</p>

<p>Analog Comparator 2</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>ANACOMP3_vect</p>

<p>Analog Comparator 3</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>ANALOG_COMP_vect</p>

<p>Analog Comparator</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA6612C, ATA6613C, ATA6614Q, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8U2, ATtiny48, ATtiny828, ATtiny88</p>

<p>ANALOG_COMP_0_vect</p>

<p>Analog Comparator 0</p>

<p>AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B</p>

<p>ANALOG_COMP_1_vect</p>

<p>Analog Comparator 1</p>

<p>AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>ANALOG_COMP_2_vect</p>

<p>Analog Comparator 2</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>ANALOG_COMP_3_vect</p>

<p>Analog Comparator 3</p>

<p>AT90PWM161, AT90PWM81</p>

<p>ANA_COMP0_vect</p>

<p>Analog Comparator 0</p>

<p>ATtiny441, ATtiny841</p>

<p>ANA_COMP1_vect</p>

<p>Analog Comparator 1</p>

<p>ATtiny441, ATtiny841</p>

<p>ANA_COMP_vect</p>

<p>Analog Comparator</p>

<p>AT90S1200, AT90S2313, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATmega16, ATmega161, ATmega162, ATmega163, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8515, ATmega8535, ATmega8A, ATtiny10, ATtiny102, ATtiny104, ATtiny11, ATtiny12, ATtiny13, ATtiny13A, ATtiny15, ATtiny1634, ATtiny167, ATtiny20, ATtiny2313, ATtiny2313A, ATtiny24, ATtiny24A, ATtiny25, ATtiny26, ATtiny261, ATtiny261A, ATtiny28, ATtiny4, ATtiny40, ATtiny4313, ATtiny43U, ATtiny44, ATtiny44A, ATtiny45, ATtiny461, ATtiny461A, ATtiny5, ATtiny84, ATtiny84A, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny9</p>

<p>AVCCL_vect</p>

<p>AVCC Low</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>AVCCR_vect</p>

<p>AVCC Reset</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>BAT_LOW_vect</p>

<p>Battery Monitor indicates supply voltage below threshold</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>BGSCD_vect</p>

<p>Bandgap Buffer Short Circuit Detected</p>

<p>ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB</p>

<p>BOD_VLM_vect</p>

<p>BOD IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>BPINT_vect</p>

<p>Battery Protection</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega406, ATmega8HVA</p>

<p>CADC_ACC_vect</p>

<p>C ADC Accumulated Conversion Complete</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>CADC_CONV_vect</p>

<p>C ADC Instantaneous Conversion Complete</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>CADC_REG_CUR_vect</p>

<p>C ADC Regular Current</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>CANIT_vect</p>

<p>CAN Transfer Complete or Error</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64</p>

<p>CAN_INT_vect</p>

<p>CAN MOB, Burst, General Errors</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>CAN_TOVF_vect</p>

<p>CAN Timer Overflow</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>CCADC_ACC_vect</p>

<p>Coloumb Counter ADC Accumulator</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega406, ATmega8HVA</p>

<p>CCADC_CONV_vect</p>

<p>Coulomb Counter ADC Conversion Complete</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega406, ATmega8HVA</p>

<p>CCADC_REG_CUR_vect</p>

<p>Coloumb Counter ADC Regular Current</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega406, ATmega8HVA</p>

<p>CCL_CCL_vect</p>

<p>CCL IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>CFD_vect</p>

<p>Clock failure detection</p>

<p>ATmega328PB</p>

<p>CHDET_vect</p>

<p>Charger Detect</p>

<p>ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB</p>

<p>CLKCTRL_CFD_vect</p>

<p>CLKCTRL IRQs</p>

<p>AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>CPRES_vect</p>

<p>Card Presence Detection</p>

<p>AT90SCR100</p>

<p>CRCSCAN_NMI_vect</p>

<p>CRCSCAN IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827</p>

<p>DFFLR_vect</p>

<p>Data FIFO fill level reached</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>DFOUE_vect</p>

<p>Data FIFO Overflow or Underflow Error</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>DMA_CH0_vect</p>

<p>Channel 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3</p>

<p>DMA_CH1_vect</p>

<p>Channel 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3</p>

<p>DMA_CH2_vect</p>

<p>Channel 2</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>DMA_CH3_vect</p>

<p>Channel 3</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>E2CINT_vect</p>

<p>EEPROM Error Correction</p>

<p>ATA5702M322</p>

<p>EDMA_CH0_vect</p>

<p>EDMA Channel 0</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>EDMA_CH1_vect</p>

<p>EDMA Channel 1</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>EDMA_CH2_vect</p>

<p>EDMA Channel 2</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>EDMA_CH3_vect</p>

<p>EDMA Channel 3</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>EEPROM_READY_vect</p>

<p>EEPROM Ready</p>

<p>ATtiny2313</p>

<p>EEPROM_Ready_vect</p>

<p>EEPROM Ready</p>

<p>ATtiny2313A, ATtiny4313</p>

<p>EEREADY_vect</p>

<p>EEPROM Ready</p>

<p>ATA5790, ATA5790N, ATA5795, ATA6285, ATA6286, ATA6289</p>

<p>EE_RDY_vect</p>

<p>EEPROM Ready</p>

<p>AT90S2333, AT90S4433, AT90S4434, AT90S8535, ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATmega16, ATmega161, ATmega162, ATmega163, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8515, ATmega8535, ATmega8A, ATtiny12, ATtiny13, ATtiny13A, ATtiny15, ATtiny1634, ATtiny167, ATtiny24, ATtiny24A, ATtiny25, ATtiny26, ATtiny261, ATtiny261A, ATtiny43U, ATtiny44, ATtiny441, ATtiny44A, ATtiny45, ATtiny461, ATtiny461A, ATtiny84, ATtiny841, ATtiny84A, ATtiny85, ATtiny861, ATtiny861A, ATtiny87</p>

<p>EE_READY_vect</p>

<p>EEPROM Ready</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA6612C, ATA6613C, ATA6614Q, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8HVA, ATmega8U2, ATtiny48, ATtiny828, ATtiny88</p>

<p>ERDY_vect</p>

<p>EEPROM Ready</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>EXCM_vect</p>

<p>External Input Clock break down</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>EXCM_vect</p>

<p>External input Clock Monitoring</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>EXCMINT_vect</p>

<p>External Input Clock Monitoring</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>EXT_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATtiny24, ATtiny24A, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>EXXMINT_vect</p>

<p>External XTAL Oscillator Break Down</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>FAULT_PROTECTION_vect</p>

<p>Timer/Counter1 Fault Protection</p>

<p>ATtiny261, ATtiny261A, ATtiny461, ATtiny461A, ATtiny861, ATtiny861A</p>

<p>HSSPI_vect</p>

<p>High Speed SPI</p>

<p>AT90SCR100</p>

<p>IDFULL_vect</p>

<p>IDSCAN Full</p>

<p>ATA5782, ATA5831</p>

<p>INT0_vect</p>

<p>External IRQ 0</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S1200, AT90S2313, AT90S2323, AT90S2333, AT90S2343, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA5702M322, ATA5782, ATA5790, ATA5790N, ATA5795, ATA5831, ATA6285, ATA6286, ATA6289, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny10, ATtiny102, ATtiny104, ATtiny11, ATtiny12, ATtiny13, ATtiny13A, ATtiny15, ATtiny1634, ATtiny167, ATtiny20, ATtiny22, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny26, ATtiny261, ATtiny261A, ATtiny28, ATtiny4, ATtiny40, ATtiny4313, ATtiny43U, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny5, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88, ATtiny9</p>

<p>INT1_vect</p>

<p>External IRQ 1</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S2313, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA5702M322, ATA5782, ATA5831, ATA6285, ATA6286, ATA6289, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny261, ATtiny261A, ATtiny28, ATtiny4313, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>INT2_vect</p>

<p>External IRQ 2</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega164A, ATmega164P, ATmega164PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega8515, ATmega8535, ATmega8HVA, ATmega8U2</p>

<p>INT3_vect</p>

<p>External IRQ 3</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega8U2</p>

<p>INT4_vect</p>

<p>External IRQ 4</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U2, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2</p>

<p>INT5_vect</p>

<p>External IRQ 5</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U2, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2</p>

<p>INT6_vect</p>

<p>External IRQ 6</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2</p>

<p>INT7_vect</p>

<p>External IRQ 7</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U2, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2</p>

<p>INTT0_vect</p>

<p>Timer0 Interval</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>INTT1_vect</p>

<p>Timer1 Interval</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>INTVM_vect</p>

<p>Voltage Monitor</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>IO_PINS_vect</p>

<p>External IRQ 0</p>

<p>ATtiny11, ATtiny12, ATtiny15, ATtiny26</p>

<p>KEYBOARD_vect</p>

<p>Keyboard Input Changed</p>

<p>AT90SCR100</p>

<p>LCD_vect</p>

<p>LCD Start of Frame</p>

<p>ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P</p>

<p>LCD_INT_vect</p>

<p>LCD</p>

<p>ATxmega128B1, ATxmega128B3, ATxmega64B1, ATxmega64B3</p>

<p>LDFFLR_vect</p>

<p>LF Data FIFO Fill Level Reached</p>

<p>ATA5702M322</p>

<p>LDFOUE_vect</p>

<p>LF Data FIFO Overflow or Underflow Error</p>

<p>ATA5702M322</p>

<p>LFBCR_vect</p>

<p>LF Receiver Bit Count Reached</p>

<p>ATA5702M322</p>

<p>LFDBINT_vect</p>

<p>LF Receiver Data Buffer full</p>

<p>ATA5790, ATA5790N</p>

<p>LFDE_vect</p>

<p>LF Receiver Decoder Error</p>

<p>ATA5702M322</p>

<p>LFEOT_vect</p>

<p>LF Receiver End of Telegram</p>

<p>ATA5702M322</p>

<p>LFFEINT_vect</p>

<p>LF Receiver Frame End</p>

<p>ATA5702M322, ATA5790, ATA5790N</p>

<p>LFID0INT_vect</p>

<p>LF Receiver Identifier 0</p>

<p>ATA5702M322, ATA5790, ATA5790N</p>

<p>LFID1INT_vect</p>

<p>LF Receiver Identifier 1</p>

<p>ATA5702M322, ATA5790, ATA5790N</p>

<p>LFMDINT_vect</p>

<p>LF Receiver Manchester Decoder Error</p>

<p>ATA5790, ATA5790N</p>

<p>LFPBD_vect</p>

<p>LF Receiver PreBurst Detected</p>

<p>ATA5702M322</p>

<p>LFREOB_vect</p>

<p>LF Receiver End of Burst</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>LFRSCO_vect</p>

<p>LF Receiver RSSI measurement</p>

<p>ATA5702M322</p>

<p>LFRSSINT_vect</p>

<p>LF Receiver RSSi measurement</p>

<p>ATA5790, ATA5790N</p>

<p>LFRXB_vect</p>

<p>LF Receive Buffer</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>LFSDINT_vect</p>

<p>LF Receiver Signal Detect</p>

<p>ATA5790, ATA5790N</p>

<p>LFTCOR_vect</p>

<p>LF Receiver Timer Compare Match</p>

<p>ATA5702M322</p>

<p>LFWP_vect</p>

<p>LF Receiver Wake up</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>LIN_ERR_vect</p>

<p>LIN Error</p>

<p>ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1, ATtiny167, ATtiny87</p>

<p>LIN_ERROR_vect</p>

<p>LIN Error</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>LIN_STATUS_vect</p>

<p>LIN Status</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>LIN_TC_vect</p>

<p>LIN Transfer Complete</p>

<p>ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1, ATtiny167, ATtiny87</p>

<p>LOWLEVEL_IO_PINS_vect</p>

<p>Low level Input on Port B</p>

<p>ATtiny28</p>

<p>MVIO_MVIO_vect</p>

<p>MVIO IRQs</p>

<p>AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p>NMI_vect</p>

<p>NMI IRQs</p>

<p>AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>NVMCTRL_EE_vect</p>

<p>NVMCTRL IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p>NVMCTRL_NVMREADY_vect</p>

<p>NVMCTRL IRQs</p>

<p>AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>NVM_EE_vect</p>

<p>EEPROM</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>NVM_SPM_vect</p>

<p>SPM</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>OSC_OSCF_vect</p>

<p>External Oscillator Failure Interrupt (NMI)</p>

<p>ATxmega32D3</p>

<p>OSC_OSCF_vect</p>

<p>Oscillator Failure Interrupt (NMI)</p>

<p>ATxmega128A1U, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1U, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D4, ATxmega8E5</p>

<p>OSC_XOSCF_vect</p>

<p>External Oscillator Failure Interrupt (NMI)</p>

<p>ATxmega128A1, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D4, ATxmega64A1, ATxmega64A3, ATxmega64D3</p>

<p>OVRIT_vect</p>

<p>CAN Timer Overrun</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64</p>

<p>PCI0_vect</p>

<p>Pin Change IRQ 0</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>PCI1_vect</p>

<p>Pin Change IRQ 1</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>PCINT0_vect</p>

<p>Pin Change IRQ 0</p>

<p>AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA5790, ATA5790N, ATA5795, ATA6285, ATA6286, ATA6289, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8U2, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny1634, ATtiny167, ATtiny20, ATtiny2313A, ATtiny24, ATtiny24A, ATtiny25, ATtiny4, ATtiny40, ATtiny4313, ATtiny43U, ATtiny44, ATtiny441, ATtiny44A, ATtiny45, ATtiny48, ATtiny5, ATtiny828, ATtiny84, ATtiny841, ATtiny84A, ATtiny85, ATtiny87, ATtiny88, ATtiny9</p>

<p>PCINT1_vect</p>

<p>Pin Change IRQ 1</p>

<p>AT90SCR100, AT90USB162, AT90USB82, ATA5272, ATA5505, ATA5790, ATA5790N, ATA5795, ATA6285, ATA6286, ATA6289, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8U2, ATtiny102, ATtiny104, ATtiny1634, ATtiny167, ATtiny20, ATtiny2313A, ATtiny24, ATtiny24A, ATtiny40, ATtiny4313, ATtiny43U, ATtiny44, ATtiny441, ATtiny44A, ATtiny48, ATtiny828, ATtiny84, ATtiny841, ATtiny84A, ATtiny87, ATtiny88</p>

<p>PCINT2_vect</p>

<p>Pin Change IRQ 2</p>

<p>AT90SCR100, ATA6285, ATA6286, ATA6289, ATA6612C, ATA6613C, ATA6614Q, ATmega1280, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16M1, ATmega2560, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega328, ATmega328P, ATmega328PB, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega32C1, ATmega32M1, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega6450, ATmega6450A, ATmega6450P, ATmega6490, ATmega6490A, ATmega6490P, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATtiny1634, ATtiny2313A, ATtiny40, ATtiny4313, ATtiny48, ATtiny828, ATtiny88</p>

<p>PCINT3_vect</p>

<p>Pin Change IRQ 3</p>

<p>AT90SCR100, ATmega1284, ATmega1284P, ATmega164A, ATmega164P, ATmega164PA, ATmega16M1, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega328PB, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega32C1, ATmega32M1, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega6450, ATmega6450A, ATmega6450P, ATmega6490, ATmega6490A, ATmega6490P, ATmega64C1, ATmega64M1, ATtiny48, ATtiny828, ATtiny88</p>

<p>PCINT4_vect</p>

<p>Pin Change IRQ 4</p>

<p>ATmega324PB</p>

<p>PCINT_vect</p>

<p>Pin Change IRQ</p>

<p>ATtiny2313, ATtiny261, ATtiny261A, ATtiny461, ATtiny461A, ATtiny861, ATtiny861A</p>

<p>PLL_vect</p>

<p>PLL Lock Change</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>PORTA_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTA_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTA_INT_vect</p>

<p>External IRQ</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>PORTA_PORT_vect</p>

<p>PORTA IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>PORTB_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTB_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTB_PORT_vect</p>

<p>PORTB IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny204, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny404, ATtiny406, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>PORTC_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTC_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTC_INT_vect</p>

<p>External IRQ</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>PORTC_PORT_vect</p>

<p>PORTC IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny406, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>PORTD_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTD_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTD_INT_vect</p>

<p>External IRQ</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>PORTD_PORT_vect</p>

<p>PORTD IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>PORTE_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTE_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTE_PORT_vect</p>

<p>PORTE IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>PORTF_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128C3, ATxmega128D3, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32C3, ATxmega32D3, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64C3, ATxmega64D3</p>

<p>PORTF_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128C3, ATxmega128D3, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32C3, ATxmega32D3, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64C3, ATxmega64D3</p>

<p>PORTF_PORT_vect</p>

<p>PORTF IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>PORTG_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128B1, ATxmega128B3, ATxmega64B1, ATxmega64B3</p>

<p>PORTG_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128B1, ATxmega128B3, ATxmega64B1, ATxmega64B3</p>

<p>PORTG_PORT_vect</p>

<p>PORTG IRQs</p>

<p>AVR128DA64, AVR128DB64, AVR64DA64, AVR64DB64</p>

<p>PORTH_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTH_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTJ_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTJ_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTK_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTK_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTM_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128B1, ATxmega128B3, ATxmega64B1, ATxmega64B3</p>

<p>PORTM_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128B1, ATxmega128B3, ATxmega64B1, ATxmega64B3</p>

<p>PORTQ_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTQ_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>PORTR_INT0_vect</p>

<p>External IRQ 0</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTR_INT1_vect</p>

<p>External IRQ 1</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>PORTR_INT_vect</p>

<p>External IRQ</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>PSC0_CAPT_vect</p>

<p>PSC0 Capture Event</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>PSC0_EC_vect</p>

<p>PSC0 End Cycle</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>PSC0_EEC_vect</p>

<p>PSC0 End of Enhanced Cycle</p>

<p>AT90PWM161, AT90PWM81</p>

<p>PSC1_CAPT_vect</p>

<p>PSC1 Capture Event</p>

<p>AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B</p>

<p>PSC1_EC_vect</p>

<p>PSC1 End Cycle</p>

<p>AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B</p>

<p>PSC2_CAPT_vect</p>

<p>PSC2 Capture Event</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>PSC2_EC_vect</p>

<p>PSC2 End Cycle</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81</p>

<p>PSC2_EEC_vect</p>

<p>PSC2 End of Enhanced Cycle</p>

<p>AT90PWM161, AT90PWM81</p>

<p>PSC_EC_vect</p>

<p>PSC End of Cycle</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>PSC_FAULT_vect</p>

<p>PSC Fault</p>

<p>ATmega16M1, ATmega32C1, ATmega32M1, ATmega64C1, ATmega64M1</p>

<p>PTC_EOC_vect</p>

<p>PTC End of Conversion</p>

<p>ATmega324PB, ATmega328PB</p>

<p>PTC_PTC_vect</p>

<p>PTC IRQs</p>

<p>AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR32DA28, AVR32DA32, AVR32DA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64</p>

<p>PTC_WCOMP_vect</p>

<p>PTC Window Comparator</p>

<p>ATmega324PB</p>

<p>PTC_WCOMP_vect</p>

<p>PTC Window Comparator mode</p>

<p>ATmega328PB</p>

<p>QTRIP_vect</p>

<p>Touch Sensing</p>

<p>ATtiny1634, ATtiny20, ATtiny40, ATtiny828</p>

<p>RTC32_COMP_vect</p>

<p>Compare</p>

<p>ATxmega256A3B, ATxmega256A3BU</p>

<p>RTC32_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega256A3B, ATxmega256A3BU</p>

<p>RTCINT_vect</p>

<p>Real Time Clock</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>RTC_CNT_vect</p>

<p>RTC IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>RTC_COMP_vect</p>

<p>Compare</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>RTC_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>RTC_PIT_vect</p>

<p>RTC IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>SCIB_vect</p>

<p>Smart Card Reader Interface</p>

<p>AT90SCR100</p>

<p>SCNT_BACKOFF_vect</p>

<p>Symbol counter backoff</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>SCNT_CMP1_vect</p>

<p>Symbol counter compare match 1</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>SCNT_CMP2_vect</p>

<p>Symbol counter compare match 2</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>SCNT_CMP3_vect</p>

<p>Symbol counter compare match 3</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>SCNT_OVFL_vect</p>

<p>Symbol counter Overflow</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>SENINT_vect</p>

<p>Sensor Interface</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>SFFLR_vect</p>

<p>RSSI/Preamble FIFO fill level reached</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SFOUE_vect</p>

<p>RSSI/Preamble FIFO Overflow or Underflow Error</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SPI0_INT_vect</p>

<p>SPI0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>SPI0_STC_vect</p>

<p>SPI Serial Transfer Complete</p>

<p>ATmega328PB</p>

<p>SPI0_STC_vect</p>

<p>SPI0 Serial Transfer Complete</p>

<p>ATmega324PB</p>

<p>SPI1_INT_vect</p>

<p>SPI1 IRQs</p>

<p>AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64</p>

<p>SPI1_STC_vect</p>

<p>SPI1 Serial Transfer Complete</p>

<p>ATmega324PB, ATmega328PB</p>

<p>SPI2_vect</p>

<p>SPI2</p>

<p>ATA5702M322</p>

<p>SPI_vect</p>

<p>SPI Serial Transfer Complete</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SPI_vect</p>

<p>Serial Peripheral Interface</p>

<p>ATtiny20, ATtiny40, ATtiny441, ATtiny841</p>

<p>SPIC_INT_vect</p>

<p>SPI</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>SPID_INT_vect</p>

<p>SPI</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>SPIE_INT_vect</p>

<p>SPI</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>SPIF_INT_vect</p>

<p>SPI</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>SPISTC_vect</p>

<p>SPI Serial Transfer Complete</p>

<p>ATA5790, ATA5790N, ATA5795, ATA6285, ATA6286, ATA6289</p>

<p>SPI_STC_vect</p>

<p>SPI Serial Transfer Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S4434, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8HVA, ATmega8U2, ATtiny167, ATtiny828, ATtiny87</p>

<p>SPI_STC_vect</p>

<p>Serial Transfer Complete</p>

<p>AT90S2333, AT90S4414, AT90S4433, AT90S8515, ATmega16, ATmega161, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8515, ATmega8A, ATtiny48, ATtiny88</p>

<p>SPM_vect</p>

<p>SPM Ready</p>

<p>ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega64HVE, ATmega64HVE2</p>

<p>SPMR_vect</p>

<p>Store Program Memory Ready</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SPMREADY_vect</p>

<p>Store Program Memory Ready</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>SPM_RDY_vect</p>

<p>Store Program Memory Ready</p>

<p>ATA6285, ATA6286, ATA6289, ATmega16, ATmega162, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8515, ATmega8535, ATmega8A</p>

<p>SPM_READY_vect</p>

<p>Store Program Memory Ready</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32C1, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega8U2</p>

<p>SPM_Ready_vect</p>

<p>Store Program Memory Ready</p>

<p>ATA6612C, ATA6613C, ATA6614Q, ATmega168PA, ATmega168PB, ATmega328PB, ATmega48PA, ATmega48PB, ATmega88PA, ATmega88PB, ATtiny828</p>

<p>SRX_FIFO_vect</p>

<p>SPI Rx Buffer</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SSM_vect</p>

<p>Sequencer State Machine</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>STX_FIFO_vect</p>

<p>SPI Tx Buffer</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>SUPPLY_MON_vect</p>

<p>Supply Monitor</p>

<p>AT90SCR100</p>

<p>T0INT_vect</p>

<p>Timer0 Interval</p>

<p>ATA5702M322, ATA5782, ATA5790, ATA5790N, ATA5795, ATA5831</p>

<p>T1COMP_vect</p>

<p>Timer/Counter1 Compare Match</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T1INT_vect</p>

<p>Timer1 Interval</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>T1OVF_vect</p>

<p>Timer/Counter1 Overflow</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T2CAP_vect</p>

<p>Timer/Counter2 Capture Event</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T2COM_vect</p>

<p>Timer/Counter2 Compare Match</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T2COMINT_vect</p>

<p>Timer/Counter2 Compare Match</p>

<p>ATA5790, ATA5790N</p>

<p>T2COMINT_vect</p>

<p>Timer2 Compare Match</p>

<p>ATA5795</p>

<p>T2COMP_vect</p>

<p>Timer/Counter2 Compare Match</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T2OVF_vect</p>

<p>Timer/Counter2 Overflow</p>

<p>ATA5702M322, ATA5782, ATA5831, ATA6285, ATA6286, ATA6289</p>

<p>T2OVFINT_vect</p>

<p>Timer/Counter2 Overflow</p>

<p>ATA5790, ATA5790N</p>

<p>T2OVFINT_vect</p>

<p>Timer2 Overflow</p>

<p>ATA5795</p>

<p>T2RXB_vect</p>

<p>Timer2 SSI Receive Buffer</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T2TXB_vect</p>

<p>Timer2 SSI Transmit Buffer</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T2TXC_vect</p>

<p>Timer2 SSI Transmit Complete</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T3CAP_vect</p>

<p>Timer/Counter3 Capture Event</p>

<p>ATA5702M322, ATA5782, ATA5831, ATA6285, ATA6286, ATA6289</p>

<p>T3CAPINT_vect</p>

<p>Timer/Counter3 Capture Event</p>

<p>ATA5790, ATA5790N</p>

<p>T3CAPINT_vect</p>

<p>Timer3 Capture</p>

<p>ATA5795</p>

<p>T3COM2INT_vect</p>

<p>Timer/Counter3 Compare Match 2</p>

<p>ATA5790N</p>

<p>T3COMA_vect</p>

<p>Timer/Counter3 Compare Match A</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T3COMB_vect</p>

<p>Timer/Counter3 Compare Match B</p>

<p>ATA6285, ATA6286, ATA6289</p>

<p>T3COMINT_vect</p>

<p>Timer/Counter3 Compare Match</p>

<p>ATA5790, ATA5790N</p>

<p>T3COMINT_vect</p>

<p>Timer3 Compare Match</p>

<p>ATA5795</p>

<p>T3COMP_vect</p>

<p>Timer/Counter3 Compare Match</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T3OVF_vect</p>

<p>Timer/Counter3 Overflow</p>

<p>ATA5702M322, ATA5782, ATA5831, ATA6285, ATA6286, ATA6289</p>

<p>T3OVFINT_vect</p>

<p>Timer/Counter3 Overflow</p>

<p>ATA5790, ATA5790N</p>

<p>T3OVFINT_vect</p>

<p>Timer3 Overflow</p>

<p>ATA5795</p>

<p>T4CAP_vect</p>

<p>Timer/Counter4 Capture Event</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T4COMP_vect</p>

<p>Timer/Counter4 Compare Match</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T4OVF_vect</p>

<p>Timer/Counter4 Overflow</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T5COMP_vect</p>

<p>Timer/Counter5 Compare Match</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>T5OVF_vect</p>

<p>Timer/Counter5 Overflow</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>TCA0_CMP1_vect</p>

<p>TCA0 IRQs</p>

<p>ATtiny3214</p>

<p>TCA0_HUNF_vect</p>

<p>TCA0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCA0_LCMP0_vect</p>

<p>TCA0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCA0_LCMP1_vect</p>

<p>TCA0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCA0_LCMP2_vect</p>

<p>TCA0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCA0_LUNF_vect</p>

<p>TCA0 IRQs</p>

<p>ATtiny3214</p>

<p>TCA0_OVF_vect</p>

<p>TCA0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCA1_HUNF_vect</p>

<p>TCA1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCA1_LCMP0_vect</p>

<p>TCA1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCA1_LCMP1_vect</p>

<p>TCA1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCA1_LCMP2_vect</p>

<p>TCA1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCA1_OVF_vect</p>

<p>TCA1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCB0_INT_vect</p>

<p>TCB0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCB1_INT_vect</p>

<p>TCB1 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCB2_INT_vect</p>

<p>TCB2 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TCB3_INT_vect</p>

<p>TCB3 IRQs</p>

<p>ATmega1609, ATmega3209, ATmega4809, ATmega809, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR16EA48, AVR32DA48, AVR32DB48, AVR32EA48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64, AVR64EA48</p>

<p>TCB4_INT_vect</p>

<p>TCB4 IRQs</p>

<p>AVR128DA64, AVR128DB64, AVR64DA64, AVR64DB64</p>

<p>TCC0_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC0_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC0_CCC_vect</p>

<p>Compare or Capture C</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC0_CCD_vect</p>

<p>Compare or Capture D</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC0_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC0_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128B3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64B1, ATxmega64B3, ATxmega64D3</p>

<p>TCC1_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TCC1_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TCC1_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TCC1_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TCC2_HUNF_vect</p>

<p>High Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC2_LCMPA_vect</p>

<p>Low Byte Compare A</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC2_LCMPB_vect</p>

<p>Low Byte Compare B</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC2_LCMPC_vect</p>

<p>Low Byte Compare C</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC2_LCMPD_vect</p>

<p>Low Byte Compare D</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC2_LUNF_vect</p>

<p>Low Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCC4_CCA_vect</p>

<p>Channel A Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC4_CCB_vect</p>

<p>Channel B Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC4_CCC_vect</p>

<p>Channel C Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC4_CCD_vect</p>

<p>Channel D Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC4_ERR_vect</p>

<p>Error</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC4_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC5_CCA_vect</p>

<p>Channel A Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC5_CCB_vect</p>

<p>Channel B Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC5_ERR_vect</p>

<p>Error</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCC5_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCD0_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_CCC_vect</p>

<p>Compare or Capture C</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_CCD_vect</p>

<p>Compare or Capture D</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega16A4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCD0_OVF_vect</p>

<p>TCD0 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny814, ATtiny816, ATtiny817, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p>TCD0_TRIG_vect</p>

<p>TCD0 IRQs</p>

<p>ATtiny1614, ATtiny1616, ATtiny1617, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny814, ATtiny816, ATtiny817, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p>TCD1_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>TCD1_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>TCD1_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>TCD1_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>TCD2_HUNF_vect</p>

<p>High Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD2_LCMPA_vect</p>

<p>Low Byte Compare A</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD2_LCMPB_vect</p>

<p>Low Byte Compare B</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD2_LCMPC_vect</p>

<p>Low Byte Compare C</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD2_LCMPD_vect</p>

<p>Low Byte Compare D</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD2_LUNF_vect</p>

<p>Low Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D4, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D4</p>

<p>TCD5_CCA_vect</p>

<p>Channel A Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCD5_CCB_vect</p>

<p>Channel B Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCD5_ERR_vect</p>

<p>Error</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCD5_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>TCE0_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_CCC_vect</p>

<p>Compare or Capture C</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_CCD_vect</p>

<p>Compare or Capture D</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_CMP0_vect</p>

<p>TCE0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCE0_CMP1_vect</p>

<p>TCE0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCE0_CMP2_vect</p>

<p>TCE0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCE0_CMP3_vect</p>

<p>TCE0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCE0_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A4U, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A4U, ATxmega64B1, ATxmega64D3, ATxmega64D4</p>

<p>TCE0_OVF_vect</p>

<p>TCE0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCE1_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega16A4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>TCE1_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega16A4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>TCE1_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega16A4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>TCE1_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega16A4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>TCE2_HUNF_vect</p>

<p>High Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCE2_LCMPA_vect</p>

<p>Low Byte Compare A</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCE2_LCMPB_vect</p>

<p>Low Byte Compare B</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCE2_LCMPC_vect</p>

<p>Low Byte Compare C</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCE2_LCMPD_vect</p>

<p>Low Byte Compare D</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCE2_LUNF_vect</p>

<p>Low Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128B1, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF0_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF0_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF0_CCC_vect</p>

<p>Compare or Capture C</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF0_CCD_vect</p>

<p>Compare or Capture D</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF0_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF0_INT_vect</p>

<p>TCF0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>TCF0_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128D3, ATxmega192A3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256D3, ATxmega32D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64D3</p>

<p>TCF1_CCA_vect</p>

<p>Compare or Capture A</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TCF1_CCB_vect</p>

<p>Compare or Capture B</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TCF1_ERR_vect</p>

<p>Error</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TCF1_OVF_vect</p>

<p>Overflow</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TCF2_HUNF_vect</p>

<p>High Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF2_LCMPA_vect</p>

<p>Low Byte Compare A</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF2_LCMPB_vect</p>

<p>Low Byte Compare B</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF2_LCMPC_vect</p>

<p>Low Byte Compare C</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF2_LCMPD_vect</p>

<p>Low Byte Compare D</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TCF2_LUNF_vect</p>

<p>Low Byte Underflow</p>

<p>ATxmega128A3U, ATxmega128C3, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32C3, ATxmega384C3, ATxmega384D3, ATxmega64A3U, ATxmega64C3</p>

<p>TIM0_CAPT_vect</p>

<p>Timer/Counter0 Input Capture</p>

<p>ATtiny10, ATtiny102, ATtiny104, ATtiny4, ATtiny5, ATtiny9</p>

<p>TIM0_COMPA_vect</p>

<p>Timer/Counter0 Compare Match A</p>

<p>ATmega406, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny4, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny5, ATtiny84, ATtiny84A, ATtiny9</p>

<p>TIM0_COMPB_vect</p>

<p>Timer/Counter0 Compare Match B</p>

<p>ATmega406, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny4, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny5, ATtiny84, ATtiny84A, ATtiny9</p>

<p>TIM0_OVF_vect</p>

<p>Timer/Counter0 Overflow</p>

<p>ATmega406, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny4, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny5, ATtiny84, ATtiny84A, ATtiny9</p>

<p>TIM1_CAPT_vect</p>

<p>Timer/Counter1 Input Capture</p>

<p>ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny40, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>TIM1_COMP_vect</p>

<p>Timer/Counter1 Compare Match</p>

<p>ATmega406</p>

<p>TIM1_COMPA_vect</p>

<p>Timer/Counter1 Compare Match A</p>

<p>ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>TIM1_COMPB_vect</p>

<p>Timer/Counter1 Compare Match B</p>

<p>ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>TIM1_OVF_vect</p>

<p>Timer/Counter1 Overflow</p>

<p>ATmega406, ATtiny1634, ATtiny20, ATtiny24, ATtiny24A, ATtiny40, ATtiny43U, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>TIMER0_CAPT_vect</p>

<p>Timer/Counter0 Input Capture</p>

<p>ATtiny261, ATtiny261A, ATtiny461, ATtiny461A, ATtiny861, ATtiny861A</p>

<p>TIMER0_COMP_vect</p>

<p>Timer/Counter0 Compare Match</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, ATmega103, ATmega128, ATmega128A, ATmega16, ATmega161, ATmega162, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega32, ATmega323, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega64, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega8535</p>

<p>TIMER0_COMP_vect</p>

<p>Timer0 Compare Match</p>

<p>ATmega8515</p>

<p>TIMER0_COMPA_vect</p>

<p>Timer/Counter0 Compare Match A</p>

<p>AT90PWM2B, AT90PWM3B, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8HVA, ATmega8U2, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>TIMER0_COMPB_vect</p>

<p>Timer/Counter0 Compare Match B</p>

<p>AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA6612C, ATA6613C, ATA6614Q, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8HVA, ATmega8U2, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny88</p>

<p>TIMER0_COMP_A_vect</p>

<p>Timer/Counter0 Compare Match A</p>

<p>AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM3, AT90PWM316</p>

<p>TIMER0_IC_vect</p>

<p>Timer/Counter0 Input Capture</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega64HVE, ATmega64HVE2, ATmega8HVA</p>

<p>TIMER0_OVF0_vect</p>

<p>Timer/Counter0 Overflow</p>

<p>AT90S2313, AT90S2323, AT90S2343, ATtiny22, ATtiny26</p>

<p>TIMER0_OVF_vect</p>

<p>Timer/Counter0 Overflow</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90S1200, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny11, ATtiny12, ATtiny15, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny28, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>TIMER1_CAPT1_vect</p>

<p>Timer/Counter1 Capture Event</p>

<p>AT90S2313</p>

<p>TIMER1_CAPT_vect</p>

<p>Timer/Counter1 Input Capture</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8U2, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny4313, ATtiny441, ATtiny48, ATtiny828, ATtiny841, ATtiny87, ATtiny88</p>

<p>TIMER1_CMPA_vect</p>

<p>Timer/Counter1 Compare Match 1A</p>

<p>ATtiny26</p>

<p>TIMER1_CMPB_vect</p>

<p>Timer/Counter1 Compare Match 1B</p>

<p>ATtiny26</p>

<p>TIMER1_COMP1_vect</p>

<p>Timer/Counter1 Compare Match</p>

<p>AT90S2313</p>

<p>TIMER1_COMP_vect</p>

<p>Timer/Counter1 Compare Match</p>

<p>AT90S2333, AT90S4433, ATtiny15</p>

<p>TIMER1_COMPA_vect</p>

<p>Timer/Counter1 Compare Match A</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90S4414, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>TIMER1_COMPB_vect</p>

<p>Timer/Counter1 Compare Match B</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90S4414, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>TIMER1_COMPC_vect</p>

<p>Timer/Counter1 Compare Match C</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2</p>

<p>TIMER1_COMPD_vect</p>

<p>Timer/Counter1 Compare Match D</p>

<p>ATtiny261, ATtiny261A, ATtiny461, ATtiny461A, ATtiny861, ATtiny861A</p>

<p>TIMER1_IC_vect</p>

<p>Timer/Counter1 Input Capture</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega64HVE, ATmega64HVE2, ATmega8HVA</p>

<p>TIMER1_OVF1_vect</p>

<p>Timer/Counter1 Overflow</p>

<p>AT90S2313, ATtiny26</p>

<p>TIMER1_OVF_vect</p>

<p>Timer/Counter1 Overflow</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega8, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATmega8HVA, ATmega8U2, ATtiny15, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88</p>

<p>TIMER2_CAPT_vect</p>

<p>Timer/Counter2 Input Capture</p>

<p>ATtiny441, ATtiny841</p>

<p>TIMER2_COMP_vect</p>

<p>Timer/Counter2 Compare Match</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90S4434, AT90S8535, ATmega103, ATmega128, ATmega128A, ATmega16, ATmega161, ATmega162, ATmega163, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega32, ATmega323, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega64, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega8, ATmega8535, ATmega8A</p>

<p>TIMER2_COMPA_vect</p>

<p>Timer/Counter2 Compare Match A</p>

<p>AT90SCR100, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATA6612C, ATA6613C, ATA6614Q, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATtiny441, ATtiny841</p>

<p>TIMER2_COMPB_vect</p>

<p>Timer/Counter2 Compare Match B</p>

<p>AT90SCR100, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATA6612C, ATA6613C, ATA6614Q, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATtiny441, ATtiny841</p>

<p>TIMER2_OVF_vect</p>

<p>Timer/Counter2 Overflow</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90S4434, AT90S8535, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATA6612C, ATA6613C, ATA6614Q, ATmega103, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega161, ATmega162, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega16A, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328, ATmega328P, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega32A, ATmega32U6, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64RFR2, ATmega8, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATtiny441, ATtiny841</p>

<p>TIMER3_CAPT_vect</p>

<p>Timer/Counter3 Input Capture</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2</p>

<p>TIMER3_COMPA_vect</p>

<p>Timer/Counter3 Compare Match A</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2</p>

<p>TIMER3_COMPB_vect</p>

<p>Timer/Counter3 Compare Match B</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2</p>

<p>TIMER3_COMPC_vect</p>

<p>Timer/Counter3 Compare Match C</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATmega128, ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2</p>

<p>TIMER3_OVF_vect</p>

<p>Timer/Counter3 Overflow</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644RFR2, ATmega64A, ATmega64RFR2</p>

<p>TIMER4_CAPT_vect</p>

<p>Timer/Counter4 Input Capture</p>

<p>ATmega1280, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER4_COMPA_vect</p>

<p>Timer/Counter4 Compare Match A</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER4_COMPB_vect</p>

<p>Timer/Counter4 Compare Match B</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER4_COMPC_vect</p>

<p>Timer/Counter4 Compare Match C</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER4_COMPD_vect</p>

<p>Timer/Counter4 Compare Match D</p>

<p>ATmega16U4, ATmega32U4</p>

<p>TIMER4_FPF_vect</p>

<p>Timer/Counter4 Fault Protection</p>

<p>ATmega16U4, ATmega32U4</p>

<p>TIMER4_OVF_vect</p>

<p>Timer/Counter4 Overflow</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324PB, ATmega328PB, ATmega32U4, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER5_CAPT_vect</p>

<p>Timer/Counter5 Input Capture</p>

<p>ATmega1280, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER5_COMPA_vect</p>

<p>Timer/Counter5 Compare Match A</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER5_COMPB_vect</p>

<p>Timer/Counter5 Compare Match B</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER5_COMPC_vect</p>

<p>Timer/Counter5 Compare Match C</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TIMER5_OVF_vect</p>

<p>Timer/Counter5 Overflow</p>

<p>ATmega1280, ATmega1281, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega640, ATmega644RFR2, ATmega64RFR2</p>

<p>TMRXBINT_vect</p>

<p>Timer Modulator SSI Receive Buffer</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>TMTCF_vect</p>

<p>Tx Modulator Telegram Finish</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>TMTXBINT_vect</p>

<p>Timer Modulator SSI Transmit Buffer</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>TMTXCINT_vect</p>

<p>Timer Modulator Transmit Complete</p>

<p>ATA5790, ATA5790N, ATA5795</p>

<p>TPINT_vect</p>

<p>Transponder Mode</p>

<p>ATA5702M322, ATA5790, ATA5790N, ATA5795</p>

<p>TPTOERR_vect</p>

<p>Transponder Timeout Error</p>

<p>ATA5702M322</p>

<p>TRX24_AMI0_vect</p>

<p>Address match Interrupt of address filter 0</p>

<p>ATmega1284RFR2, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_AMI1_vect</p>

<p>Address match Interrupt of address filter 1</p>

<p>ATmega1284RFR2, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_AMI2_vect</p>

<p>Address match Interrupt of address filter 2</p>

<p>ATmega1284RFR2, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_AMI3_vect</p>

<p>Address match Interrupt of address filter 3</p>

<p>ATmega1284RFR2, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_AWAKE_vect</p>

<p>TRx24 AWAKE tranceiver is reaching state TRx_OFF</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_CCA_ED_DONE_vect</p>

<p>TRx24 CCA/ED done</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_PLL_LOCK_vect</p>

<p>TRx24 PLL lock</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_PLL_UNLOCK_vect</p>

<p>TRx24 PLL unlock</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_RX_END_vect</p>

<p>TRx24 Rx_END</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_RX_START_vect</p>

<p>TRx24 Receive start</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_TX_END_vect</p>

<p>TRx24 Tx_END</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_TX_START_vect</p>

<p>TRx24 Tx start</p>

<p>ATmega1284RFR2, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TRX24_XAH_AMI_vect</p>

<p>TRx24 XAH AMI</p>

<p>ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega2564RFR2, ATmega256RFR2, ATmega644RFR2, ATmega64RFR2</p>

<p>TWI0_vect</p>

<p>Two Wire Serial Interface 0</p>

<p>ATmega324PB, ATmega328PB</p>

<p>TWI0_TWIM_vect</p>

<p>TWI0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TWI0_TWIS_vect</p>

<p>TWI0 IRQs</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>TWI1_vect</p>

<p>Two Wire Serial Interface 1</p>

<p>ATA5702M322, ATmega324PB, ATmega328PB</p>

<p>TWI1_TWIM_vect</p>

<p>TWI1 IRQs</p>

<p>AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB32, AVR128DB48, AVR128DB64, AVR32DA32, AVR32DA48, AVR32DB32, AVR32DB48, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB32, AVR64DB48, AVR64DB64</p>

<p>TWI1_TWIS_vect</p>

<p>TWI1 IRQs</p>

<p>AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB32, AVR128DB48, AVR128DB64, AVR32DA32, AVR32DA48, AVR32DB32, AVR32DB48, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB32, AVR64DB48, AVR64DB64</p>

<p>TWI2_vect</p>

<p>Two Wire Serial Interface 2</p>

<p>ATA5702M322</p>

<p>TWI_vect</p>

<p>Two Wire Serial Interface</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB646, AT90USB647, ATA6612C, ATA6613C, ATA6614Q, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega16, ATmega163, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16A, ATmega16HVB, ATmega16HVBREVB, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega32, ATmega323, ATmega324A, ATmega324P, ATmega324PA, ATmega328, ATmega328P, ATmega32A, ATmega32HVB, ATmega32HVBREVB, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATtiny1634, ATtiny48, ATtiny88</p>

<p>TWIBUSCD_vect</p>

<p>Two Wire Bus Connect/Disconnect</p>

<p>ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB</p>

<p>TWIC_TWIM_vect</p>

<p>TWI Master</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>TWIC_TWIS_vect</p>

<p>TWI Slave</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>TWID_TWIM_vect</p>

<p>TWI Master</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TWID_TWIS_vect</p>

<p>TWI Slave</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TWIE_TWIM_vect</p>

<p>TWI Master</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TWIE_TWIS_vect</p>

<p>TWI Slave</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>TWIF_TWIM_vect</p>

<p>TWI Master</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TWIF_TWIS_vect</p>

<p>TWI Slave</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>TWI_BUS_CD_vect</p>

<p>Two Wire Bus Connect/Disconnect</p>

<p>ATmega406</p>

<p>TWI_SLAVE_vect</p>

<p>TWI Slave</p>

<p>ATtiny20, ATtiny40, ATtiny441, ATtiny828, ATtiny841</p>

<p>TXDONE_vect</p>

<p>Transmission Done, Bit Timer Flag 2</p>

<p>AT86RF401</p>

<p>TXEMPTY_vect</p>

<p>Transmit Buffer Empty, Bit Itmer Flag 0</p>

<p>AT86RF401</p>

<p>UART0_RX_vect</p>

<p>UART0 Rx Complete</p>

<p>ATmega161</p>

<p>UART0_TX_vect</p>

<p>UART0 Tx Complete</p>

<p>ATmega161</p>

<p>UART0_UDRE_vect</p>

<p>UART0 Data Register Empty</p>

<p>ATmega161</p>

<p>UART1_RX_vect</p>

<p>UART1 Rx Complete</p>

<p>ATmega161</p>

<p>UART1_TX_vect</p>

<p>UART1 Tx Complete</p>

<p>ATmega161</p>

<p>UART1_UDRE_vect</p>

<p>UART1 Data Register Empty</p>

<p>ATmega161</p>

<p>UART_RX_vect</p>

<p>UART Rx Complete</p>

<p>AT90S2313, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, ATmega103, ATmega163</p>

<p>UART_TX_vect</p>

<p>UART Tx Complete</p>

<p>AT90S2313, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, ATmega103, ATmega163</p>

<p>UART_UDRE_vect</p>

<p>UART Data Register Empty</p>

<p>AT90S2313, AT90S2333, AT90S4414, AT90S4433, AT90S4434, AT90S8515, AT90S8535, ATmega103, ATmega163</p>

<p>UHF_EOTA_vect</p>

<p>UHF Receiver End of telegram on Rx path A</p>

<p>ATA5782, ATA5831</p>

<p>UHF_EOTB_vect</p>

<p>UHF Receiver End of telegram on Rx path B</p>

<p>ATA5782, ATA5831</p>

<p>UHF_NBITA_vect</p>

<p>UHF Receiver new bit on Rx path A</p>

<p>ATA5782, ATA5831</p>

<p>UHF_NBITB_vect</p>

<p>UHF Receiver new bit on Rx path B</p>

<p>ATA5782, ATA5831</p>

<p>UHF_SOTA_vect</p>

<p>UHF Receiver start of telegram ok on Rx path A</p>

<p>ATA5782, ATA5831</p>

<p>UHF_SOTB_vect</p>

<p>UHF Receiver start of telegram ok on Rx path B</p>

<p>ATA5782, ATA5831</p>

<p>UHF_WCOA_vect</p>

<p>UHF Receiver wake up ok on Rx path A</p>

<p>ATA5782, ATA5831</p>

<p>UHF_WCOB_vect</p>

<p>UHF Receiver wake up ok on Rx path B</p>

<p>ATA5782, ATA5831</p>

<p>USART0_DRE_vect</p>

<p>USART0 Data Register Empty</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART0_RX_vect</p>

<p>USART0 Rx Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90SCR100, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega165A, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega325A, ATmega325P, ATmega325PA, ATmega328PB, ATmega329, ATmega329A, ATmega329P, ATmega329PA, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega649A, ATmega649P, ATmega64A, ATmega64RFR2, ATtiny441, ATtiny841</p>

<p>USART0_RXC_vect</p>

<p>USART0 Rx Complete</p>

<p>ATmega1608, ATmega1609, ATmega162, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART0_RXS_vect</p>

<p>USART0 Start</p>

<p>ATtiny1634</p>

<p>USART0_START_vect</p>

<p>USART0 Start Frame Detection</p>

<p>ATmega324PB, ATmega328PB, ATtiny441, ATtiny841</p>

<p>USART0_TX_vect</p>

<p>USART0 Tx Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90SCR100, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega165A, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega328PB, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATmega64A, ATmega64RFR2, ATtiny441, ATtiny841</p>

<p>USART0_TXC_vect</p>

<p>USART0 Tx Complete</p>

<p>ATmega1608, ATmega1609, ATmega162, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1604, ATtiny1606, ATtiny1607, ATtiny1614, ATtiny1616, ATtiny1617, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny202, ATtiny204, ATtiny212, ATtiny214, ATtiny3214, ATtiny3216, ATtiny3217, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny402, ATtiny404, ATtiny406, ATtiny412, ATtiny414, ATtiny416, ATtiny417, ATtiny424, ATtiny426, ATtiny427, ATtiny804, ATtiny806, ATtiny807, ATtiny814, ATtiny816, ATtiny817, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART0_UDRE_vect</p>

<p>USART0 Data Register Empty</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90SCR100, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega164A, ATmega164P, ATmega164PA, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega325A, ATmega325P, ATmega325PA, ATmega328PB, ATmega329, ATmega329A, ATmega329P, ATmega329PA, ATmega64, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega649A, ATmega649P, ATmega64A, ATmega64RFR2, ATtiny2313A, ATtiny4313, ATtiny441, ATtiny841</p>

<p>USART1_DRE_vect</p>

<p>USART1 Data Register Empty</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART1_RX_vect</p>

<p>USART1 Rx Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328PB, ATmega32U2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2, ATtiny441, ATtiny841</p>

<p>USART1_RXC_vect</p>

<p>USART1 Rx Complete</p>

<p>ATmega1608, ATmega1609, ATmega162, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART1_RXS_vect</p>

<p>USART1 Start</p>

<p>ATtiny1634</p>

<p>USART1_START_vect</p>

<p>USART1 Start Frame Detection</p>

<p>ATmega324PB, ATmega328PB, ATtiny441, ATtiny841</p>

<p>USART1_TX_vect</p>

<p>USART1 Tx Complete</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328PB, ATmega32U2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2, ATtiny441, ATtiny841</p>

<p>USART1_TXC_vect</p>

<p>USART1 Tx Complete</p>

<p>ATmega1608, ATmega1609, ATmega162, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, ATtiny1624, ATtiny1626, ATtiny1627, ATtiny1634, ATtiny3224, ATtiny3226, ATtiny3227, ATtiny424, ATtiny426, ATtiny427, ATtiny824, ATtiny826, ATtiny827, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32, AVR64DU28, AVR64DU32, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART1_UDRE_vect</p>

<p>USART1 Data Register Empty</p>

<p>AT90CAN128, AT90CAN32, AT90CAN64, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega128, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128A, ATmega128RFA1, ATmega128RFR2, ATmega162, ATmega164A, ATmega164P, ATmega164PA, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328PB, ATmega32U2, ATmega32U4, ATmega32U6, ATmega64, ATmega640, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64A, ATmega64RFR2, ATmega8U2, ATtiny441, ATtiny841</p>

<p>USART2_DRE_vect</p>

<p>USART2 Data Register Empty</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART2_RX_vect</p>

<p>USART2 Rx Complete</p>

<p>ATmega1280, ATmega2560, ATmega324PB, ATmega640</p>

<p>USART2_RXC_vect</p>

<p>USART2 Rx Complete</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART2_START_vect</p>

<p>USART2 Start Frame Detection</p>

<p>ATmega324PB</p>

<p>USART2_TX_vect</p>

<p>USART2 Tx Complete</p>

<p>ATmega1280, ATmega2560, ATmega324PB, ATmega640</p>

<p>USART2_TXC_vect</p>

<p>USART2 Tx Complete</p>

<p>ATmega1608, ATmega1609, ATmega3208, ATmega3209, ATmega4808, ATmega4809, ATmega808, ATmega809, AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR16EA28, AVR16EA32, AVR16EA48, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR32EA28, AVR32EA32, AVR32EA48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64, AVR64EA28, AVR64EA32, AVR64EA48</p>

<p>USART2_UDRE_vect</p>

<p>USART2 Data Register Empty</p>

<p>ATmega1280, ATmega2560, ATmega324PB, ATmega640</p>

<p>USART3_DRE_vect</p>

<p>USART3 Data Register Empty</p>

<p>ATmega1609, ATmega3209, ATmega4809, ATmega809, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART3_RX_vect</p>

<p>USART3 Rx Complete</p>

<p>ATmega1280, ATmega2560, ATmega640</p>

<p>USART3_RXC_vect</p>

<p>USART3 Rx Complete</p>

<p>ATmega1609, ATmega3209, ATmega4809, ATmega809, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART3_TX_vect</p>

<p>USART3 Tx Complete</p>

<p>ATmega1280, ATmega2560, ATmega640</p>

<p>USART3_TXC_vect</p>

<p>USART3 Tx Complete</p>

<p>ATmega1609, ATmega3209, ATmega4809, ATmega809, AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART3_UDRE_vect</p>

<p>USART3 Data Register Empty</p>

<p>ATmega1280, ATmega2560, ATmega640</p>

<p>USART4_DRE_vect</p>

<p>USART4 Data Register Empty</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART4_RXC_vect</p>

<p>USART4 Rx Complete</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART4_TXC_vect</p>

<p>USART4 Tx Complete</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>USART5_DRE_vect</p>

<p>USART5 Data Register Empty</p>

<p>AVR128DA64, AVR128DB64, AVR64DA64, AVR64DB64</p>

<p>USART5_RXC_vect</p>

<p>USART5 Rx Complete</p>

<p>AVR128DA64, AVR128DB64, AVR64DA64, AVR64DB64</p>

<p>USART5_TXC_vect</p>

<p>USART5 Tx Complete</p>

<p>AVR128DA64, AVR128DB64, AVR64DA64, AVR64DB64</p>

<p>USARTC0_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTC0_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTC0_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTC1_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTC1_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTC1_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega32C4, ATxmega384C3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTD0_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTD0_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTD0_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega16C4, ATxmega16D4, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega32D3, ATxmega32D4, ATxmega32E5, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64C3, ATxmega64D3, ATxmega64D4, ATxmega8E5</p>

<p>USARTD1_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTD1_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTD1_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega32A4, ATxmega32A4U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U</p>

<p>USARTE0_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32D3, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>USARTE0_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32D3, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>USARTE0_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128C3, ATxmega128D3, ATxmega128D4, ATxmega16A4, ATxmega16A4U, ATxmega192A3, ATxmega192A3U, ATxmega192C3, ATxmega192D3, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega256D3, ATxmega32A4, ATxmega32A4U, ATxmega32C3, ATxmega32D3, ATxmega384C3, ATxmega384D3, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64C3, ATxmega64D3, ATxmega64D4</p>

<p>USARTE1_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTE1_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTE1_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTF0_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTF0_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTF0_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega128A3, ATxmega128A3U, ATxmega192A3, ATxmega192A3U, ATxmega256A3, ATxmega256A3B, ATxmega256A3BU, ATxmega256A3U, ATxmega64A1, ATxmega64A1U, ATxmega64A3, ATxmega64A3U</p>

<p>USARTF1_DRE_vect</p>

<p>Data Register Empty</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>USARTF1_RXC_vect</p>

<p>Reception Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>USARTF1_TXC_vect</p>

<p>Transmission Complete</p>

<p>ATxmega128A1, ATxmega128A1U, ATxmega64A1, ATxmega64A1U</p>

<p>USART_DRE_vect</p>

<p>USART Data Register empty</p>

<p>ATtiny102, ATtiny104</p>

<p>USART_RX_vect</p>

<p>USART Rx Complete</p>

<p>AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, ATA6612C, ATA6613C, ATA6614Q, ATmega165, ATmega165P, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega3250PA, ATmega328, ATmega328P, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega6490, ATmega6490A, ATmega6490P, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATtiny2313, ATtiny2313A, ATtiny4313, ATtiny828</p>

<p>USART_RXC_vect</p>

<p>USART Rx Complete</p>

<p>ATmega16, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8A, ATtiny102, ATtiny104</p>

<p>USART_RXS_vect</p>

<p>USART Rx Start</p>

<p>ATtiny102, ATtiny104</p>

<p>USART_START_vect</p>

<p>USART Start Edge</p>

<p>ATmega168PB, ATmega48PB, ATmega88PB, ATtiny828</p>

<p>USART_TX_vect</p>

<p>USART Tx Complete</p>

<p>AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, ATA6612C, ATA6613C, ATA6614Q, ATmega165, ATmega165P, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega3250, ATmega3250A, ATmega3250P, ATmega328, ATmega328P, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega6450, ATmega6450A, ATmega6450P, ATmega8515, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATtiny2313, ATtiny2313A, ATtiny4313, ATtiny828</p>

<p>USART_TXC_vect</p>

<p>USART Tx Complete</p>

<p>ATmega16, ATmega16A, ATmega32, ATmega323, ATmega32A, ATmega8, ATmega8A, ATtiny102, ATtiny104</p>

<p>USART_UDRE_vect</p>

<p>UART Data Register Empty</p>

<p>ATmega8515</p>

<p>USART_UDRE_vect</p>

<p>USART Data Register Empty</p>

<p>AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, ATA6612C, ATA6613C, ATA6614Q, ATmega16, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16A, ATmega32, ATmega323, ATmega3250PA, ATmega328, ATmega328P, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega32A, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega6490, ATmega6490A, ATmega6490P, ATmega8, ATmega8535, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8A, ATtiny2313, ATtiny828</p>

<p>USB0_BUSEVENT_vect</p>

<p>USB0 IRQs</p>

<p>AVR64DU28, AVR64DU32</p>

<p>USB0_TRNCOMPL_vect</p>

<p>USB0 IRQs</p>

<p>AVR64DU28, AVR64DU32</p>

<p>USBHost_Control_vect</p>

<p>USB Host Controller</p>

<p>AT90SCR100</p>

<p>USBHost_Pipe_vect</p>

<p>USB Host Pipe</p>

<p>AT90SCR100</p>

<p>USB_BUSEVENT_vect</p>

<p>SOF, suspend, resume, reset bus event Interrupts, crc, Underflow, Overflow and stall Error Interrupts</p>

<p>ATxmega128A1U, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega64A1U, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3</p>

<p>USB_COM_vect</p>

<p>USB Endpoint/Pipe Interrupt Communication Request</p>

<p>AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega16U2, ATmega16U4, ATmega32U2, ATmega32U4, ATmega32U6, ATmega8U2</p>

<p>USB_Endpoint_vect</p>

<p>USB Endpoint Related</p>

<p>AT90SCR100</p>

<p>USB_GEN_vect</p>

<p>USB General IRQ</p>

<p>AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATmega16U2, ATmega16U4, ATmega32U2, ATmega32U4, ATmega32U6, ATmega8U2</p>

<p>USB_Protocol_vect</p>

<p>USB Protocol Related</p>

<p>AT90SCR100</p>

<p>USB_TRNCOMPL_vect</p>

<p>Transaction Complete</p>

<p>ATxmega128A1U, ATxmega128A3U, ATxmega128A4U, ATxmega128B1, ATxmega128B3, ATxmega128C3, ATxmega16A4U, ATxmega16C4, ATxmega192A3U, ATxmega192C3, ATxmega256A3BU, ATxmega256A3U, ATxmega256C3, ATxmega32A4U, ATxmega32C3, ATxmega32C4, ATxmega384C3, ATxmega64A1U, ATxmega64A3U, ATxmega64A4U, ATxmega64B1, ATxmega64B3, ATxmega64C3</p>

<p>USI_OVERFLOW_vect</p>

<p>USI Overflow</p>

<p>ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATtiny2313, ATtiny2313A, ATtiny4313</p>

<p>USI_OVF_vect</p>

<p>USI Counter Overflow</p>

<p>ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATtiny1634, ATtiny167, ATtiny24, ATtiny24A, ATtiny25, ATtiny26, ATtiny261, ATtiny261A, ATtiny43U, ATtiny44, ATtiny44A, ATtiny45, ATtiny461, ATtiny461A, ATtiny84, ATtiny84A, ATtiny85, ATtiny861, ATtiny861A, ATtiny87</p>

<p>USI_START_vect</p>

<p>USI Start Condition</p>

<p>ATA5272, ATA5505, ATA6616C, ATA6617C, ATA664251, ATmega165, ATmega165A, ATmega165P, ATmega165PA, ATmega169, ATmega169A, ATmega169P, ATmega169PA, ATmega325, ATmega3250, ATmega3250A, ATmega3250P, ATmega3250PA, ATmega325A, ATmega325P, ATmega325PA, ATmega329, ATmega3290, ATmega3290A, ATmega3290P, ATmega3290PA, ATmega329A, ATmega329P, ATmega329PA, ATmega645, ATmega6450, ATmega6450A, ATmega6450P, ATmega645A, ATmega645P, ATmega649, ATmega6490, ATmega6490A, ATmega6490P, ATmega649A, ATmega649P, ATtiny167, ATtiny2313, ATtiny2313A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4313, ATtiny43U, ATtiny45, ATtiny461, ATtiny461A, ATtiny85, ATtiny861, ATtiny861A, ATtiny87</p>

<p>USI_STR_vect</p>

<p>USI Start Condition</p>

<p>ATtiny1634, ATtiny24, ATtiny24A, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>USI_STRT_vect</p>

<p>USI Start</p>

<p>ATtiny26</p>

<p>VADC_vect</p>

<p>Voltage ADC Conversion Complete</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega406, ATmega8HVA</p>

<p>VADC_ACC_vect</p>

<p>Voltage ADC Accumulated Conversion Complete</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>VADC_CONV_vect</p>

<p>Voltage ADC Instantaneous Conversion Complete</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>VLM_vect</p>

<p>Vcc Voltage Level Monitor</p>

<p>ATtiny10, ATtiny102, ATtiny104, ATtiny4, ATtiny5, ATtiny9</p>

<p>VMINT_vect</p>

<p>Voltage Monitor</p>

<p>ATA5795</p>

<p>VMINT_vect</p>

<p>Voltage Monitoring</p>

<p>ATA5790, ATA5790N</p>

<p>VMON_vect</p>

<p>Voltage Monitoring</p>

<p>ATA5702M322, ATA5782, ATA5831</p>

<p>VREGMON_vect</p>

<p>Voltage Regulator Monitor</p>

<p>ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega32HVB, ATmega32HVBREVB, ATmega8HVA</p>

<p>WAKEUP_vect</p>

<p>Wakeup Timer Overflow</p>

<p>ATmega64HVE, ATmega64HVE2</p>

<p>WAKE_UP_vect</p>

<p>Wakeup Timer Overflow</p>

<p>ATmega406</p>

<p>WATCHDOG_vect</p>

<p>Watchdog Timeout</p>

<p>ATtiny24, ATtiny44, ATtiny44A, ATtiny84, ATtiny84A</p>

<p>WDT_vect</p>

<p>Watchdog Timeout</p>

<p>AT90PWM1, AT90PWM161, AT90PWM2, AT90PWM216, AT90PWM2B, AT90PWM3, AT90PWM316, AT90PWM3B, AT90PWM81, AT90SCR100, AT90USB1286, AT90USB1287, AT90USB162, AT90USB646, AT90USB647, AT90USB82, ATA5272, ATA5505, ATA6612C, ATA6613C, ATA6614Q, ATA6616C, ATA6617C, ATA664251, ATmega1280, ATmega1281, ATmega1284, ATmega1284P, ATmega1284RFR2, ATmega128RFA1, ATmega128RFR2, ATmega164A, ATmega164P, ATmega164PA, ATmega168, ATmega168A, ATmega168P, ATmega168PA, ATmega168PB, ATmega16HVA, ATmega16HVA2, ATmega16HVB, ATmega16HVBREVB, ATmega16M1, ATmega16U2, ATmega16U4, ATmega2560, ATmega2561, ATmega2564RFR2, ATmega256RFR2, ATmega324A, ATmega324P, ATmega324PA, ATmega324PB, ATmega328, ATmega328P, ATmega328PB, ATmega32C1, ATmega32HVB, ATmega32HVBREVB, ATmega32M1, ATmega32U2, ATmega32U4, ATmega32U6, ATmega406, ATmega48, ATmega48A, ATmega48P, ATmega48PA, ATmega48PB, ATmega640, ATmega644, ATmega644A, ATmega644P, ATmega644PA, ATmega644RFR2, ATmega64C1, ATmega64HVE, ATmega64HVE2, ATmega64M1, ATmega64RFR2, ATmega88, ATmega88A, ATmega88P, ATmega88PA, ATmega88PB, ATmega8HVA, ATmega8U2, ATtiny10, ATtiny102, ATtiny104, ATtiny13, ATtiny13A, ATtiny1634, ATtiny167, ATtiny20, ATtiny24A, ATtiny25, ATtiny261, ATtiny261A, ATtiny4, ATtiny40, ATtiny43U, ATtiny441, ATtiny45, ATtiny461, ATtiny461A, ATtiny48, ATtiny5, ATtiny828, ATtiny841, ATtiny85, ATtiny861, ATtiny861A, ATtiny87, ATtiny88, ATtiny9</p>

<p>WDT_OVERFLOW_vect</p>

<p>Watchdog Timer Overflow</p>

<p>ATtiny2313, ATtiny2313A, ATtiny4313</p>

<p>WEX0_FDFEVC_vect</p>

<p>WEX0 IRQs</p>

<p>AVR16EB14, AVR16EB20, AVR16EB28, AVR16EB32</p>

<p>XCL_CC_vect</p>

<p>Timer/Counter Compare or Capture</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>XCL_UNF_vect</p>

<p>Timer/Counter Underflow</p>

<p>ATxmega32E5, ATxmega8E5</p>

<p>XOSCFD_vect</p>

<p>Crystal failure detect</p>

<p>ATmega324PB</p>

<p>ZCD0_ZCD_vect</p>

<p>ZCD0 IRQs</p>

<p>AVR128DA28, AVR128DA32, AVR128DA48, AVR128DA64, AVR128DB28, AVR128DB32, AVR128DB48, AVR128DB64, AVR32DA28, AVR32DA32, AVR32DA48, AVR32DB28, AVR32DB32, AVR32DB48, AVR64DA28, AVR64DA32, AVR64DA48, AVR64DA64, AVR64DB28, AVR64DB32, AVR64DB48, AVR64DB64</p>

<p>ZCD1_ZCD_vect</p>

<p>ZCD1 IRQs</p>

<p>AVR128DA48, AVR128DA64, AVR128DB48, AVR128DB64, AVR32DA48, AVR32DB48, AVR64DA48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>ZCD2_ZCD_vect</p>

<p>ZCD2 IRQs</p>

<p>AVR128DA64, AVR128DB48, AVR128DB64, AVR32DB48, AVR64DA64, AVR64DB48, AVR64DB64</p>

<p>ZCD3_ZCD_vect</p>

<p>ZCD3 IRQs</p>

<p>AVR16DD14, AVR16DD20, AVR16DD28, AVR16DD32, AVR32DD14, AVR32DD20, AVR32DD28, AVR32DD32, AVR64DD14, AVR64DD20, AVR64DD28, AVR64DD32</p>

<p><b>Note</b></p>
<p>For the following devices, only the deprecated SIG_ names are available: AT43USB320, AT43USB355, AT76C711, AT90C8534, AT94K, M3000.</p> <h2>Macro Definition Documentation</h2> <h3>#define BADISR_vect</h3>
<pre>#include &lt;avr/interrupt.h&gt; 
</pre>
<p>This is a vector which is aliased to __vector_default, the vector executed when an IRQ fires with no accompanying ISR handler. This may be used along with the <b>ISR()</b> macro to create a catch-all for undefined but used ISRs for debugging purposes.</p> <h3>#define cli()</h3>
<p><b>Value:</b></p>
<pre>__asm__ __volatile__ (&quot;cli&quot; ::: &quot;memory&quot;)</pre>

<p>Disables all interrupts by clearing the global interrupt mask. This function actually compiles into a single line of assembly, so there is no function call overhead. However, the macro also implies a <i>memory barrier</i> which can cause additional loss of optimization.</p>

<p>In order to implement atomic access to multi-byte objects, consider using the macros from &lt;<b>util/atomic.h</b>&gt;, rather than implementing them manually with <b>cli()</b> and <b>sei()</b>.</p> <h3>#define EMPTY_INTERRUPT( vector)</h3>
<p>Defines an empty interrupt handler function. This will not generate any prolog or epilog code and will only return from the <b>ISR</b>. Do not define a function body as this will define it for you. Example:</p>

<pre>EMPTY_INTERRUPT(ADC_vect);
</pre> <h3>#define ISR( vector, attributes)</h3>
<p>Introduces an interrupt handler function (interrupt service routine) that runs with global interrupts initially disabled by default with no attributes specified.</p>

<p>The attributes are optional and alter the behaviour and resultant generated code of the interrupt routine. Multiple attributes may be used for a single function, with a space seperating each attribute.</p>

<p>Valid attributes are <b>ISR_BLOCK</b>, <b>ISR_NOBLOCK</b>, <b>ISR_NAKED</b>, <b>ISR_FLATTEN</b>, <b>ISR_NOICF</b>, <b>ISR_NOGCCISR</b> and <b>ISR_ALIASOF(vect)</b>.</p>

<p>vector must be one of the interrupt vector names that are valid for the particular MCU type.</p> <h3>#define ISR_ALIAS( vector, target_vector)</h3>
<p>Aliases a given vector to another one in the same manner as the ISR_ALIASOF attribute for the <b>ISR()</b> macro. Unlike the ISR_ALIASOF attribute macro however, this is compatible for all versions of GCC rather than just GCC version 4.2 onwards.</p>

<p><b>Note</b></p>
<p>This macro creates a trampoline function for the aliased macro. This will result in a two cycle penalty for the aliased vector compared to the ISR the vector is aliased to, due to the JMP/RJMP opcode used.</p>
<p><b>Deprecated</b></p>
<p>For new code, the use of <b>ISR(..., ISR_ALIASOF(...))</b> is recommended.</p>
<p>Example:</p>

<pre>ISR(INT0_vect)
{
    PORTB = 42;
}
ISR_ALIAS(INT1_vect, INT0_vect);
</pre> <h3>#define ISR_ALIASOF( target_vector)</h3>
<p>The ISR is linked to another ISR, specified by the vect parameter. This is compatible with GCC 4.2 and greater only.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro. Example:</p>

<pre>ISR (INT0_vect)
{
    PORTB = 42;
}
ISR (INT1_vect, ISR_ALIASOF (INT0_vect));
</pre> <h3>#define ISR_BLOCK</h3>
<p>Identical to an ISR with no attributes specified. Global interrupts are initially disabled by the AVR hardware when entering the ISR, without the compiler modifying this state.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p> <h3>#define ISR_FLATTEN</h3>
<p>The compiler will try to inline all called function into the ISR. This has an effect with GCC 4.6 and newer only.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p> <h3>#define ISR_NAKED</h3>
<p>ISR is created with no prologue or epilogue code. The user code is responsible for preservation of the machine state including the SREG register, as well as placing a <b>reti()</b> at the end of the interrupt routine.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p>

<p><b>Note</b></p>
<p>According to GCC documentation, the only code supported in naked functions is <b>inline assembly</b>.</p> <h3>#define ISR_NOBLOCK</h3>
<p>ISR runs with global interrupts initially enabled. The interrupt enable flag is activated by the compiler as early as possible within the ISR to ensure minimal processing delay for nested interrupts.</p>

<p>This may be used to create nested ISRs, however care should be taken to avoid stack overflows, or to avoid infinitely entering the ISR for those cases where the AVR hardware does not clear the respective interrupt flag before entering the ISR.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p> <h3>#define ISR_NOGCCISR</h3>
<p>Do not generate __gcc_isr pseudo instructions for this ISR. This has an effect with GCC 8 and newer only.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p> <h3>#define ISR_NOICF</h3>
<p>Avoid identical-code-folding optimization against this ISR. This has an effect with GCC 5 and newer only.</p>

<p>Use this attribute in the attributes parameter of the <b>ISR</b> macro.</p> <h3>#define reti()</h3>
<p><b>Value:</b></p>
<pre>__asm__ __volatile__ (&quot;reti&quot; ::: &quot;memory&quot;)</pre>

<p>Returns from an interrupt routine, enabling global interrupts. This should be the last command executed before leaving an <b>ISR</b> defined with the <b>ISR_NAKED</b> attribute.</p>

<p>This macro actually compiles into a single line of assembly, so there is no function call overhead.</p>

<p><b>Note</b></p>
<p>According to the GCC documentation, the only code supported in naked functions is <b>inline assembly</b>.</p> <h3>#define sei()</h3>
<p><b>Value:</b></p>
<pre>__asm__ __volatile__ (&quot;sei&quot; ::: &quot;memory&quot;)</pre>

<p>Enables interrupts by setting the global interrupt mask. This function actually compiles into a single line of assembly, so there is no function call overhead. However, the macro also implies a <i>memory barrier</i> which can cause additional loss of optimization.</p>

<p>In order to implement atomic access to multi-byte objects, consider using the macros from &lt;<b>util/atomic.h</b>&gt;, rather than implementing them manually with <b>cli()</b> and <b>sei()</b>.</p> <h3>#define SIGNAL( vector)</h3>
<p>Introduces an interrupt handler function that runs with global interrupts initially disabled.</p>

<p>This is the same as the ISR macro without optional attributes.</p>
<p><b>Deprecated</b></p>
<p>Do not use <b>SIGNAL()</b> in new code. Use <b>ISR()</b> instead.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
