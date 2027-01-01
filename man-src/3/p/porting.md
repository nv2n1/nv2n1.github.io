---
title: "porting(3)"
name: "porting"
section: "3"
letter: "p"
url: "/docs/linux/man/3-porting/"
description: "porting – Porting From IAR to AVR GCC"
---

<p>porting – Porting From IAR to AVR GCC</p> <h2>Introduction</h2>
<p>C language was designed to be a portable language. There two main types of porting activities: porting an application to a different platform (OS and/or processor), and porting to a different compiler. Porting to a different compiler can be exacerbated when the application is an embedded system. For example, the C language Standard, strangely, does not specify a standard for declaring and defining Interrupt Service Routines (ISRs). Different compilers have different ways of defining registers, some of which use non-standard language constructs.</p>

<p>This chapter describes some methods and pointers on porting an AVR application built with the IAR compiler to the GNU toolchain (AVR GCC). Note that this may not be an exhaustive list.</p> <h2>Registers</h2>
<p>IO header files contain identifiers for all the register names and bit names for a particular processor. IAR has individual header files for each processor and they must be included when registers are being used in the code. For example:</p>

<pre>#include &lt;iom169.h&gt; </pre>
<p><b>Note</b></p>
<p>IAR does not always use the same register names or bit names that are used in the AVR datasheet.</p>
<p>AVR GCC also has individual IO header files for each processor. However, the actual processor type is specified as a command line flag to the compiler. (Using the -mmcu=<i>processor</i><i> flag.) This is usually done in the Makefile. This allows you to specify only a single header file for any processor type:</i></p>

<pre>#include &lt;avr/io.h&gt; </pre>
<p><b>Note</b></p>
<p>The forward slash in the &lt;<b>avr/io.h</b>&gt; file name that is used to separate subdirectories can be used on Windows distributions of the toolchain and is the recommended method of including this file.</p>
<p>The compiler knows the processor type and through the single header file above, it can pull in and include the correct individual IO header file. This has the advantage that you only have to specify one generic header file, and you can easily port your application to another processor type without having to change every file to include the new IO header file.</p>

<p>The AVR toolchain tries to adhere to the exact names of the registers and names of the bits found in the AVR datasheet. There may be some descrepencies between the register names found in the IAR IO header files and the AVR GCC IO header files.</p> <h2>Interrupt Service Routines (ISRs)</h2>
<p>As mentioned above, the C language Standard, strangely, does not specify a standard way of declaring and defining an ISR. Hence, every compiler seems to have their own special way of doing so.</p>

<p>IAR declares an ISR like so:</p>

<pre>#pragma vector=TIMER0_OVF_vect
__interrupt void MotorPWMBottom()
{
    // code
}</pre>
<p>In AVR GCC, you declare an ISR like so:</p>

<pre>ISR(PCINT1_vect)
{ 
    //code
}
</pre>
<p>AVR GCC uses the ISR macro to define an ISR. This macro requries the header file:</p>

<pre>#include &lt;avr/interrupt.h&gt;</pre>
<p>The names of the various interrupt vectors are found in the individual processor IO header files that you must include with &lt;<b>avr/io.h</b>&gt;<b>.</b></p>

<p><b>Note</b></p>
<p>The names of the interrupt vectors in AVR GCC has been changed to match the names of the vectors in IAR. This significantly helps in porting applications from IAR to AVR GCC.</p> <h2>Intrinsic Routines</h2>
<p>IAR has a number of intrinsic routine such as</p>

<p>__enable_interrupts() __disable_interrupts() __watchdog_reset()</p>

<p>These intrinsic functions compile to specific AVR opcodes (SEI, CLI, WDR).</p>

<p>There are equivalent macros that are used in AVR GCC, however they are not located in a single include file.</p>

<p>AVR GCC has <b>sei()</b><b> for </b>__enable_interrupts()<b>, and </b><b>cli()</b><b> for </b>__disable_interrupts()<b>. Both of these macros are located in </b>&lt;<b>avr/interrupt.h</b>&gt;<b>.</b></p>

<p>AVR GCC has the macro <b>wdt_reset()</b><b> in place of </b>__watchdog_reset()<b>. However, there is a whole Watchdog Timer API available in AVR GCC that can be found in </b>&lt;<b>avr/wdt.h</b>&gt;<b>.</b></p> <h2>Flash Variables</h2>
<p>The C language was not designed for Harvard architecture processors with separate memory spaces. This means that there are various non-standard ways to define a variable whose data resides in the Program Memory (Flash).</p>

<p>IAR uses a non-standard keyword to declare a variable in Program Memory:</p>

<pre>__flash int mydata[] = .... </pre>
<p>AVR GCC uses Variable Attributes to achieve the same effect:</p>

<pre>int mydata[] __attribute__((progmem)) </pre>
<p><b>Note</b></p>
<p>See the GCC User Manual for more information about Variable Attributes.</p>
<p>AVR-LibC provides a convenience macro for the Variable Attribute:</p>

<pre>#include &lt;avr/pgmspace.h&gt;
.
.
.
int mydata[] PROGMEM = ....</pre>
<p><b>Note</b></p>
<p>The PROGMEM macro expands to the Variable Attribute of progmem. This macro requires that you include &lt;<b>avr/pgmspace.h</b>&gt;<b>. This is the canonical method for defining a variable in Program Space.</b></p>
<p>To read back flash data, use the pgm_read_*() macros defined in &lt;<b>avr/pgmspace.h</b>&gt;<b>. All Program Memory handling macros are defined there.</b></p>

<p>There is also a way to create a method to define variables in Program Memory that is common between the two compilers (IAR and AVR GCC). Create a header file that has these definitions:</p>

<pre>#if defined(__ICCAVR__) // IAR C Compiler
#define FLASH_DECLARE(x) __flash x
#endif
#if defined(__GNUC__) // GNU Compiler
#define FLASH_DECLARE(x) x __attribute__((__progmem__))
#endif </pre>
<p>This code snippet checks for the IAR compiler or for the GCC compiler and defines a macro FLASH_DECLARE(x) that will declare a variable in Program Memory using the appropriate method based on the compiler that is being used. Then you would used it like so:</p>

<pre>FLASH_DECLARE(int mydata[] = ...); </pre> <h2>Non-Returning main()</h2>
<p>To declare main() to be a non-returning function in IAR, it is done like this:</p>

<pre>__C_task void main(void)
{
    // code
}
</pre>
<p>To do the equivalent in AVR GCC, do this:</p>

<pre>void main(void) __attribute__((noreturn));
    
void main(void)
{
    //...
}</pre>
<p><b>Note</b></p>
<p>See the GCC User Manual for more information on Function Attributes.</p>
<p>In AVR GCC, a prototype for main() is required so you can declare the function attribute to specify that the main() function is of type &quot;noreturn&quot;. Then, define main() as normal. Note that the return type for main() is now void.</p> <h2>Locking Registers</h2>
<p>The IAR compiler allows a user to lock general registers from r15 and down by using compiler options and this keyword syntax:</p>

<pre>__regvar __no_init volatile unsigned int filteredTimeSinceCommutation @14;</pre>
<p>This line locks r14 for use only when explicitly referenced in your code thorugh the var name &quot;filteredTimeSinceCommutation&quot;. This means that the compiler cannot dispose of it at its own will.</p>

<p>To do this in AVR GCC, do this:</p>

<pre>register unsigned char counter asm(&quot;r3&quot;);</pre>
<p>Typically, it should be possible to use r2 through r15 that way.</p>

<p><b>Note</b></p>
<p>Do not reserve r0 or r1 as these are used internally by the compiler for a temporary register and for a zero value.</p>
<p>Locking registers is not recommended in AVR GCC as it removes this register from the control of the compiler, which may make code generation worse. Use at your own risk.</p>
