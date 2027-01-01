---
title: "assembler(3)"
name: "assembler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-assembler/"
description: "assembler – AVR-LibC and Assembler Programs"
---

<p>assembler – AVR-LibC and Assembler Programs</p>
<ul> <li><b>Introduction</b></li> <li><b>Invoking the Compiler</b></li> <li><b>Example Program</b></li> <li><b>Assembler Directives</b></li>
</ul>
<dl> 
<dt> •</dt> 
<dd><b>Sections</b></dd> 
<dt> •</dt> 
<dd><b>Symbols</b></dd> 
<dt> •</dt> 
<dd><b>Data and Alignment</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Operand Modifiers</b></dd>
</dl> <h2>Introduction</h2>
<p>There might be several reasons to write code for AVR microcontrollers using plain assembler source code. Among them are:</p>

<ul> <li>Code for devices that do not have RAM and are thus not supported by the C compiler.</li> <li>Code for very time-critical applications.</li> <li>Special tweaks that cannot be done in C.</li>
</ul>
<p>Usually, all but the first could probably be done easily using the <b>inline assembler</b> facility of the compiler.</p>

<p>Although AVR-LibC is primarily targeted to support programming AVR microcontrollers using the C (and C++) language, there's limited support for direct assembler usage as well. The benefits of it are:</p>

<ul> <li>Use of the C preprocessor and thus the ability to use the same symbolic constants that are available to C programs, as well as a flexible macro concept that can use any valid C identifier as a macro (whereas the assembler's macro concept is basically targeted to use a macro in place of an assembler instruction).</li> <li>Use of the runtime framework like automatically assigning interrupt vectors. For devices that have RAM, <b>initializing the RAM variables</b> can also be utilized.</li>
</ul> <h2>Invoking the Compiler</h2>
<p>For the purpose described in this document, the assembler and linker are usually not invoked manually, but rather using the C compiler frontend (avr-gcc) that in turn will call the assembler and linker as required.</p>

<p>This approach has the following advantages:</p>

<ul> <li>There is basically only one program to be called directly, avr-gcc, regardless of the actual source language used.</li> <li>The invokation of the C preprocessor will be automatic, and will include the appropriate options to locate required include files in the filesystem.</li> <li>The invokation of the linker will be automatic, and will include the appropriate options to locate additional libraries as well as the application start-up code (crt<i>XXX</i>.o<i>) and linker script.</i></li>
</ul>
<p>Note that the invokation of the C preprocessor will be automatic when the filename provided for the assembler file ends in .S (the capital letter &quot;s&quot;). This would even apply to operating systems that use case-insensitive filesystems since the actual decision is made based on the case of the filename suffix given on the command-line, not based on the actual filename from the file system.</p>

<p>As an alternative to using .S, the suffix .sx is recognized for this purpose (starting with GCC v4.3). This is primarily meant to be compatible with other compiler environments that have been providing this variant before in order to cope with operating systems where filenames are case-insensitive (and, with some versions of make that could not distinguish between .s and .S on such systems).</p>

<p>Alternatively, the language can explicitly be specified using the <b>-x assembler-with-cpp</b><b> option.</b></p> <h2>Example Program</h2>
<p>The following annotated example features a simple 100 kHz square wave generator using an AT90S1200 clocked with a 10.7 MHz crystal. Pin PD6 will be used for the square wave output.</p>

<pre>#include &lt;avr/io.h&gt;           // Note [1]
work    =   16                // Note [2]
tmp     =   17
inttmp  =   19
intsav  =   0
SQUARE  =   PD6               // Note [3]
#define IO(x) _SFR_IO_ADDR(x)
// Note [4]:
// 100 kHz =&gt; 200000 edges/s
tmconst = 10700000 / 200000
// # clocks in ISR until TCNT0 is set
fuzz = 8
.text
.global main                        // Note [5]
main:
    rcall   ioinit
1:  rjmp    1b                      // Note [6]
.global TIMER0_OVF_vect             // Note [7]
TIMER0_OVF_vect:
    ldi     inttmp, 256 - tmconst + fuzz
    out     IO(TCNT0), inttmp       // Note [8]
    in      intsav, IO(SREG)        // Note [9]
    sbic    IO(PORTD), SQUARE
    rjmp    1f
    sbi     IO(PORTD), SQUARE
    rjmp    2f
1:  cbi     IO(PORTD), SQUARE
2:
    out     IO(SREG), intsav
    reti
ioinit:
    sbi     IO(DDRD), SQUARE
    ldi     work, _BV(TOIE0)
    out     IO(TIMSK), work
    ldi     work, _BV(CS00)         // tmr0:  CK/1
    out     IO(TCCR0), work
    ldi     work, 256 - tmconst
    out     IO(TCNT0), work
    sei
    ret
.global __vector_default            // Note [10]
__vector_default:
    reti</pre>
<dl> 
<dt><b>Note [1] </b></dt> 
 
 
<dd>As in C programs, this includes the central processor-specific file containing the IO port definitions for the device. Note that not all include files can be included into assembler sources.  </dd> 
<dt><b>Note [2] </b></dt> 
 
 
<dd>Assignment of registers to symbolic names used locally. Another option would be to use a C preprocessor macro instead:  </dd>
</dl>

<pre>#define work 16 </pre>

<dl> 
<dt><b>Note [3] </b></dt> 
 
 
<dd>Our bit number for the square wave output. Note that the right-hand side consists of a CPP macro which will be substituted by its value (6 in this case) before actually being passed to the assembler.  </dd> 
<dt><b>Note [4] </b></dt> 
 
 
<dd>The assembler uses integer operations in the host-defined integer size (32 bits or longer) when evaluating expressions. This is in contrast to the C compiler that uses the C type int by default in order to calculate constant integer expressions.  </dd>
</dl>
<p>In order to get a 100 kHz output, we need to toggle the PD6 line 200000 times per second. Since we use timer 0 without any prescaling options in order to get the desired frequency and accuracy, we already run into serious timing considerations: while accepting and processing the timer overflow interrupt, the timer already continues to count. When pre-loading the TCCNT0 register, we therefore have to account for the number of clock cycles required for interrupt acknowledge and for the instructions to reload TCCNT0 (4 clock cycles for interrupt acknowledge, 2 cycles for the jump from the interrupt vector, 2 cycles for the 2 instructions that reload TCCNT0). This is what the constant fuzz is for.</p>

<dl> 
<dt><b>Note [5] </b></dt> 
 
 
<dd>External functions need to be declared to be .global. main is the application entry point that will be jumped to from the ininitalization routine in crts1200.o.  </dd> 
<dt><b>Note [6] </b></dt> 
 
 
<dd>The main loop is just a single jump back to itself. Square wave generation itself is completely handled by the timer 0 overflow interrupt service. A sleep instruction (using idle mode) could be used as well, but probably would not conserve much energy anyway since the interrupt service is executed quite frequently.  </dd> 
<dt><b>Note [7] </b></dt> 
 
 
<dd>Interrupt functions can get the <b>usual names</b> that are also available to C programs. The linker will then put them into the appropriate interrupt vector slots. Note that they must be declared .global in order to be acceptable for this purpose. This will only work if &lt;<b>avr/io.h</b>&gt;<b> has been included. Note that the assembler or linker have no chance to check the correct spelling of an interrupt function, so it should be double-checked. (When analyzing the resulting object file using </b>avr-objdump<b> or </b>avr-nm<b>, a name like </b>__vector_<i>N</i><i> should appear, with </i><i>N</i><i> being a small integer number.)</i>  </dd> 
<dt><b>Note [8] </b></dt> 
 
 
<dd>As explained in the section about <b>special function registers</b>, the actual IO port address should be obtained using the macro _SFR_IO_ADDR. (The AT90S1200 does not have RAM thus the memory-mapped approach to access the IO registers is not available. It would be slower than using in / out instructions anyway.)  </dd>
</dl>
<p>Since the operation to reload TCCNT0 is time-critical, it is even performed before saving SREG. Obviously, this requires that the instructions involved would not change any of the flag bits in SREG.</p>

<dl> 
<dt><b>Note [9] </b></dt> 
 
 
<dd>Interrupt routines must not clobber the global CPU state. Thus, it is usually necessary to save at least the state of the flag bits in SREG. (Note that this serves as an example here only since actually, all the following instructions would not modify SREG either, but that's not commonly the case.)  </dd>
</dl>
<p>Also, it must be made sure that registers used inside the interrupt routine do not conflict with those used outside. In the case of a RAM-less device like the AT90S1200, this can only be done by agreeing on a set of registers to be used exclusively inside the interrupt routine; there would not be any other chance to &quot;save&quot; a register anywhere.</p>

<p>If the interrupt routine is to be linked together with C modules, care must be taken to follow the <b>register usage guidelines</b> imposed by the C compiler. Also, any register modified inside the interrupt sevice needs to be saved, usually on the stack.</p>

<dl> 
<dt><b>Note [10] </b></dt> 
 
 
<dd>As explained in <b>Interrupts</b>, a global &quot;catch-all&quot; interrupt handler that gets all unassigned interrupt vectors can be installed using the name __vector_default. This must be .global, and obviously, should end in a reti instruction. (By default, a jump to location 0 would be implied instead.)  </dd>
</dl> <h2>Assembler Directives</h2>
<p>The directives available in the assembler are described in the GNU assembler (gas) manual at Assembler Directives.</p>

<p>As gas comes from a Unix origin, its directives and overall assembler syntax is slightly different than the one being used by other assemblers. Numeric constants follow the C notation (prefix 0x for hexadecimal constants, 0b for binary constants), expressions use a C-like syntax.</p>

<p>Some common directives include:</p>

<p>Section Ops Description .section <i>name</i>,<i>&quot;flags&quot;</i>,@<i>typ</i><i> Put the following objects into </i><b>named section</b><i> </i><i>name</i><i>. Set </i><b>section flags</b><i> </i><i>flags</i><i> and </i><b>section type</b><i> to </i><i>typ</i><i> </i>.pushsection ... <br/> .popsection<i> Like </i>.section<i>, but also pushes the current section and subsection onto the section stack. The current section and subsection can be restored with </i>.popsection<i>. </i>.subsection <i>int</i><i> Put the following code into subsection number </i><i>int</i><i> which is some integer. Subsections are located in order of increasing index within their input section. The default after switching to a new section by means of </i>.section<i> or </i>.pushsection<i> is subsection 0. </i>.text<i></i> <br/> .data <br/> .bss Put the following code into the .text section, .data section or .bss section, respectively. The assembler knows the right section flags and section type, for example the .text directive is basically the same like .section .text,&quot;ax&quot;,@progbits. The directives support an optional subsection argument, see .subsection above.</p>

<p>Symbol Ops Description .global <i>sym</i> <br/> .globl <i>sym</i><i> Globalize symbol </i><i>sym</i><i> so that it can be referred to in other modules. When a symbol is used without prior declaration or definition, the symbol is implicitly global. The </i>.global<i> directive can also by used to refer to that symbol, so that the linker pulls in code that defines the symbol (provided such a symbol definition exists). For example, code that puts objects in the </i>.data<i> section and that assumes that the </i><b>startup code</b><i> initializes that area, would use </i>.global __do_copy_data<i>. </i>.weak <i>syms</i><i> Declare symbols </i><i>syms</i><i> as weak symbols, where </i><i>syms</i><i> is a comma-separated list of symbols. This applies only when the symbols are also defined in the same module. When the linker encounters a weak symbol that is also defined as </i>.global<i> in a different module, then the linker will use the latter without raising a diagnostic about multiple symbol definitions. </i>.type <i>sym,@kind</i><i> Set the type of symbol </i><i>sym</i><i> to </i><i>kind</i><i>. Commonly used symbol types are </i>@function<i> for function symbols like </i>main<i> and </i>@object<i> for data symbols. This has an affect for disassemblers, debuggers and tools that show function / object properties. </i>.size <i>sym,size</i><i> Set the size associated with symbol </i><i>sym</i><i> to expression </i><i>size</i><i>. The linker works on the level of sections, it does not even know what functions are. This directive serves book-keeping, and may be useful for debuggers, disassemblers or tools that show which function / object consumes how much memory. </i>.set <i>sym, expr</i> <br/> .equ <i>sym, expr</i> <br/> <i>sym = expr</i><i> Set the value of symbol </i><i>sym</i><i> to the value of expression </i><i>expr</i><i>. When a global symbol is set multiple times, the value stored in the object file is the last value stored into the symbol. </i>.extern<i> Ignored for compatibility with other assemblers. </i>.org<i> Advance the location pointer to a specified offset </i><i>relative</i><i> to the beginning of the </i><b>input section</b><i>. The location counter cannot be moved backwards.</i> <br/> <i> This is a fairly pointless directive in an assembler environment that uses relocatable object files. The linker determines the final location of the objects. See the </i><b>FAQ</b><i> on how to relocate code to a fixed address.</i></p>

<p>Data Ops Description Alias .byte <i>list</i><i> Allocate bytes specified by a list of comma-separated expressions. </i>.2byte <i>list</i><i> Similar to </i>.byte<i>, but for 16-bit values. </i>.word<i> </i>.4byte <i>list</i><i> Similar to </i>.byte<i>, but for 32-bit values. </i>.long<i> </i>.8byte <i>list</i><i> Similar to </i>.byte<i>, but for 64-bit values. </i>.qword<i> </i>.ascii <i>&quot;string&quot;</i><i> Allocate a string of characters without \0 termination. </i>.asciz <i>&quot;string&quot;</i><i> Allocate a \0 terminated string. </i>.float <i>list</i><i> Allocate IEEE-754 single 32-bit floating-point values specified in the comma-separated </i><i>list</i><i>. </i>.double <i>list</i><i> Same, but for IEEE-754 double 64-bit floats. </i>.space <i>num[,val]</i><i> Allocate </i><i>num</i><i> bytes with value </i><i>val</i><i> where </i><i>val</i><i> is optional and defaults to zero. </i>.skip<i> </i>.zero <i>num</i><i> Insert </i><i>num</i><i> zero bytes. Alignment Ops Description Alias </i>.balign <i>val</i><i> Align the following code to </i><i>val</i><i> bytes, where </i><i>val</i><i> is an absolute expression that evaluates to a power of 2. </i>.align<i> </i>.p2align <i>expo</i><i> Align the following code to 2</i><i>expo</i><i> bytes.</i></p>

<p>Moreover, there is the <b></b>.macro<b></b> directive, which starts an assembler macro. The GNU assembler implements a powerful macro processor which even supports recursive macro definitions. For an example, see the gas documentation for .macro. A gas .macro can further be combined with C preprocessor directives. For some real-world examples, see the AVR-LibC sources macros.inc and asmdef.h.</p> <h2>Operand Modifiers</h2>
<p>There are some AVR-specific operators available like lo8(), hi8(), pm(), gs() etc. For an overview see the documentation of the <b>operand modifiers</b> in the inline assembly Cookbook.</p>

<p>Example:</p>

<pre>    ldi	 r24, lo8(gs(somefunc))
    ldi	 r25, hi8(gs(somefunc))
    call      something
    subi r24, lo8(-(my_var))
    sbci r25, hi8(-(my_var))
</pre>
<p>This passes the address of function somefunc as the first parameter to function something, and <i>adds</i> the address of variable my_var to the 16-bit return value of something.</p>
