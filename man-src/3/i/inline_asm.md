---
title: "inline_asm(3)"
name: "inline_asm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline_asm/"
description: "inline_asm – Inline Assembler Cookbook"
---

<p>inline_asm – Inline Assembler Cookbook</p>
<p>AVR-GCC <br/> Inline Assembler Cookbook</p>

<ul> <li><b>About this Document</b></li> <li><b>Building Blocks</b></li>
</ul>
<dl> 
<dt> •</dt> 
<dd><b>The Anatomy of a GCC asm Statement</b></dd> 
<dt> •</dt> 
<dd><b>Special Sequences</b></dd> 
<dt> •</dt> 
<dd><b>Constraints</b></dd> 
<dt> •</dt> 
<dd><b>Constraint Modifiers</b></dd> 
<dt> •</dt> 
<dd><b>Instructions and Constraints</b></dd> 
<dt> •</dt> 
<dd><b>Print Modifiers</b></dd> 
<dt> •</dt> 
<dd><b>Operand Modifiers</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Examples</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>Swapping Nibbles</b></dd> 
<dt> •</dt> 
<dd><b>Swapping Bytes</b></dd> 
<dt> •</dt> 
<dd><b>Accessing Memory</b></dd> 
<dt> •</dt> 
<dd><b>Accessing Bytes of wider Expressions</b></dd> 
<dt> •</dt> 
<dd><b>Inline Functions and __builtin_constant_p</b></dd> 
<dt> •</dt> 
<dd><b>Jumping and Branching</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Binding local Variables to Registers</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>Interfacing non-ABI Functions</b></dd>
</dl>
<ul> <li><b>Specifying the Assembly Name of Static Objects</b></li> <li><b>What won't work</b></li>
</ul> <h2>About this Document</h2>
<p>The GNU C/C++ compiler for AVR RISC processors offers to embed assembly language code into C/C++ programs. This cool feature may be used for manually optimizing time critical parts of the software, or to use specific processor instructions which are not available in the C language.</p>

<p>It's assumed that you are familiar with writing AVR assembler programs, because this is not an AVR assembler programming tutorial. It's not a C/C++ tutorial either.</p>

<p>Note that this document does not cover files written completely in assembly language, refer to <b>AVR-LibC and Assembler Programs</b> for this.</p>

<p>Copyright (C) 2001-2002 by egnite Software GmbH</p>

<p>Permission is granted to copy and distribute verbatim copies of this manual provided that the copyright notice and this permission notice are preserved on all copies. Permission is granted to copy and distribute modified versions of this manual provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>

<p>This document describes version 4.7 of the compiler or newer.</p>

<p>Herne, 17th of May 2002 Harald Kipp harald.kipp-at-egnite.de</p>
 <h2>The Anatomy of a GCC asm Statement</h2>
<p>A GCC inline assembly statement starts with the keyword asm, __asm or __asm__, where the first one is not available in strict ANSI mode.</p>

<p>In its simplest form, the inline assembly statement has no operands and injects just one instruction into the code stream, like in</p>

<pre>__asm (&quot;nop&quot;);
</pre>
<p> <br/> In its generic form, an asm statements can have one of the following three forms:</p>

<dl> 
<dt><b>A simple asm without operands </b></dt> 
 
 

</dl>

<pre>__asm (code-string);</pre>
<p> <br/> code-string is a string literal that will be added as is into the generated assembly code. This even applies to the % character. The only replacement is that \n and \t are interpreted as newline resp. TAB character.</p>

<p>This type of asm statement may occur at top level, outside any function as global asm. When its placement relative to functions is important, consider -fno-toplevel-reorder.</p>

<dl> 
<dt><b>An asm with operands </b></dt> 
 
 

</dl>

<pre>__asm volatile (code-string : output-operands : input-operands : clobbers);</pre>
<p> <br/> This is the most widely used form of an asm statement. It must be located in a function.</p>

<p>output-operands, input-operands and clobbers are comma-separated lists of operands resp. clobber specifications. Any of them may be empty, for example when the asm has no outputs. At least one : (colon) must be present, otherwise it will be a simple asm without operands and without % replacements.</p>

<dl> 
<dt><b>An asm goto statement </b></dt> 
 
 

</dl>

<pre>__asm goto (code-string : : input-operands : clobbers : labels);</pre>
<p> <br/> Like the asm above, but labels is a comma-separated list of C/C++ code labels which would be valid in a goto statement. And output-operands must be empty, because it is impossible to generate output reloads after the code has transferred control to one of the labels. <br/> As there are no output operands, asm goto is implicitly volatile. When volatile is specified explicitly, the goto keyword may be placed after or before the volatile.</p>

<p>Notes on the various parts:</p>

<dl> 
<dt><b>Volatility </b></dt> 
 
 
<dd>Keyword volatile is optional and means that the asm statement has side effects that are not expressed in terms of the operands or clobbers. The asm statement must not be optimized away or reordered with respect to other volatile statements like volatile memory accesses or other volatile asm.  </dd>
</dl>
<p>Any asm statement without output-operands is implicitly volatile.</p>

<p>A non-volatile asm statement with output operands that are all unused may be optimized away when all output operands are unused.</p>

<p>Instead of volatile, __volatile or __volatile__ can be used.</p>

<dl> 
<dt><b></b>code-string<b> </b></dt> 
 
 
<dd>A string literal that contains the code that is to be injected in the assembly code generated by the compiler. %-expressions are replaced by the string representations of the operands, and the number of lines is determined to estimate the code size of the asm. <br/> Apart from that, <b>the compiler does not analyze the code provided in the code template.</b> <br/> This means that the code appears to the compiler <i>as if it was executed in one parallel chunk, all at once</i>. It is important to keep that in mind, in particular for cases where input and output operands may overlap.  </dd> 
<dt><b></b>output-operands<b> </b></dt> 
 
 
 
<dt><b></b>input-operands<b> </b></dt> 
 
 
<dd>A comma-separated list of operands, which may take the following forms. In any case, the first operand can be referred to as &quot;%0&quot; in code-string, the second one as &quot;%1&quot; etc.  </dd> 
<dt><b></b></dt> 
 
 
<dd>expr is a C expression that's an input or output (or both) to the asm statement. An output expression must be an lvalue, i.e. it must be valid to assign a value to it. <br/> &quot;constraints&quot; is a string literal with <b>constraints</b> and <b>constraint modifiers</b>. For example, constraint &quot;r&quot; stands for <i>general-purpose register</i>. A simple input operand would be</dd>
</dl>

<pre>&quot;r&quot; (value + 1)
</pre>
<p> <br/> The compiler computes value + 1 and supplies it in some general-purpose register R2...R31. In many cases, an upper d-register R16...R31 is required for instructions like LDI or ANDI. A respective output operand specification is</p>

<pre>&quot;=d&quot; (result)
</pre>
<p> <br/> <b>Notice that this operand may overlap with input operands!</b> <br/> When an operand is written before all input operands are consumed, then in almost all cases the output operand requires an early-clobber modifier &amp; so that it won't overlap with any input operand:</p>

<pre>&quot;=&amp;d&quot; (result)
</pre>
<p> <br/> An operand that's both an output and an input can be expressed with the + constraint modifier:</p>

<pre>&quot;+d&quot; (result)
</pre>
<p> <br/> Such an operand is both output and input, and hence it won't overlap with other operands.</p>

<dl> 
<dt><b></b>[name] </dt> 
 
 
<dd>Like above. In addition, a named operand can be referred to as %[name] in code-string. This is useful in long asm statements with many operands.  </dd> 
<dt><b></b>clobbers<b> </b></dt> 
 
 
<dd>A comma-separated list of string literals like &quot;16&quot;, &quot;r16&quot; or &quot;memory&quot;.  </dd>
</dl>
<p>The first two clobbers mean that the asm destroys register R16. Only the lower-case form is allowed, and register names like Z are not recognized.</p>

<p>&quot;memory&quot; means that the asm touches memory in some way. When the asm writes to some RAM location for example, the compiler must not optimize RAM accesses across the asm because the memory may change.</p>

<p>Clobbering <b>__tmp_reg__</b><b> by means of </b>&quot;r0&quot;<b> has no effect, but such a clobber may be added to indicate to the reader that the asm clobbers R0.</b></p>

<p>Clobbering <b>__zero_reg__</b><b> by means of </b>&quot;r1&quot;<b> has no effect. When the asm destroys the zero register, for example by means of a </b>MUL<b> instruction, then the code must restore the register at the end by means of </b>&quot;clr __zero_reg__&quot;<b></b></p>

<dl> 
<dt><b>The size of an asm </b></dt> 
 
 
<dd>The code size of an asm statement is the number of lines multiplied by 4 bytes, the maximal possible AVR instruction length. The length is needed when (conditional) jumps cross the asm statement in order to compute (upper bounds for) jump offsets of PC-relative jumps.  </dd>
</dl>
<p>The number of lines is one plus the number of line breaks in code-string. These may be physical line breaks from \n characters and logical line breaks from $ characters.</p>

<p>Before we start with the first examples, we list all the bells and whistles that can be used to compose an inline assembly statement: <b>special sequences</b>, <b>constraints</b>, <b>constraint modifiers</b>, <b>print modifiers</b> and <b>operand modifiers</b>.</p> <h2>Special Sequences</h2>
<p>There are special sequences that can be used in the assembly template.</p>

<p>Sequence Description __SREG__The I/O address of the status register SREG at 0x3F__tmp_reg__The <b>temporary register</b> R0 (R16 on reduced Tiny)__zero_reg__The <b>zero register</b> R1, always zero (R17 on reduced Tiny)$ A logical line separator, used to separate multiple instruction in one physical line \n A physical newline, used to separate multiple instructions \t A TAB character, can be used for better legibility of the generated asm \&quot; A &quot; character (double quote) \\ A \ character (backslash) %% A % charater (percent) %~ &quot;r&quot; or &quot;&quot;, used to construct call or rcall by means of &quot;%~call&quot;, depending on the architecture %! &quot;&quot; or &quot;e&quot;, used to construct indirect calls like icall or eicall by means of &quot;%!icall&quot;, depending on the architecture %= A number that's unique for the compilation unit and the respective inline asm code, used to construct unique labels Comment Description ; text A single-line assembly comment that extends to the end of the physical line /* text */ A multi-line C comment</p>

<ul> <li>Moreover, the following I/O addresses are defined provided the device supports the respective SFR: __SP_L__, __SP_H__, __CCP__, __RAMPX__, __RAMPY__, __RAMPZ__, __RAMPD__.</li> <li>Register __tmp_reg__ may be freely used by inline assembly code and need not be restored at the end of the code.</li> <li>Register __zero_reg__ contains a value of zero. When that value is destroyed, for example by a MUL instruction, its value has to be restored at the end of the code by means of</li>
</ul>

<pre>clr __zero_reg__
</pre>
<dl> 
<dt>•</dt> 
<dd>In inline asm without operands (i.e without a single colon), a % will always insert a single %. No %-codes are available.</dd>
</dl>
<p>Sequences like __SREG__ are not evaluated as part of the inline asm, they are just copied to the asm code as they are. At the top of each assembly file, the compiler prints definitions like</p>

<pre>__SREG__ = 0x3f
</pre>
<p> <br/> so that they can also be used in inline assembly.</p> <h2>Constraints</h2>
<p>The most up-to-date and detailed information on constraints for the AVR can be found in the avr-gcc Wiki.</p>

<p>Constraint Registers Range a Simple upper registers that support FMUL R16 ... R23b Base pointer registers that support LDD, STD Y, Z (R28 ... R31)d Upper registersR16 ... R31e Pointer registers that support LD, ST X, Y, Z (R26 ... R31)l Lower registersR2 ... R15r Any registerR2 ... R31w Upper registers that support ADIW R24 ... R31x X pointer registersR26, R27y Y pointer registersR28, R29z Z pointer registersR30, R31Constraint Constant Range I 6-bit unsigned integer constant0 to 63J 6-bit negative integer constant63 to 0M 8-bit unsigned integer constant0 to 255n Integer constanti Immediate value known at link-time, like the address of a variable in static storageEF Floating-point constantYnn Fixed-point or integer constantConstraint Explanation Notes m A memory locationX Any valid operand0 ... 9 Matches the respective operand number</p>

<ul> <li>Constraints without a modifier specify input operands.</li> <li>Constraints with a modifier specify output operands.</li> <li>More than one constraint like in &quot;rn&quot; specifies the union of the specified constraints; &quot;r&quot; and &quot;n&quot; in this case.</li> <li>All constraints listed above are single-letter constraints, except Ynn which is a 3-letter constraint.</li>
</ul>
<p>Constraint modifiers are:</p>

<p>Modifier Meaning = Output-only operand. Without &amp; it may overlap with input operands + Output operand that's also an input=&amp; &quot;Early-clobber&quot;. Register should be used for output only and won't overlap with any input operand(s)</p>

<p>The selection of the proper constraint depends on the range of the constants or registers, which must be acceptable to the AVR instruction they are used with. The C compiler doesn't check any line of your assembler code. But it is able to check the constraint against your C expression. However, if you specify the wrong constraints, then the compiler may silently pass wrong code to the assembler. And, of course, the assembler will fail with some cryptic output or internal errors, or in the worst case wrong code may be the result.</p>

<p>For example, if you specify the constraint &quot;r&quot; and you are using this register with an ORI instruction, then the compiler may select any register. This will fail if the compiler chooses R2 to R15. (It will never choose R0 or R1, because these are uses for special purposes.) That's why the correct constraint in that case is &quot;d&quot;. On the other hand, if you use the constraint &quot;M&quot;, the compiler will make sure that you don't pass anything else but an 8-bit unsigned integer value known at compile-time.</p>

<p>The following table shows all AVR assembler mnemonics which require operands, and the related constraints.</p>

<p>Mnemonic Constraints Mnemonic Constraints adc r,r add r,r adiw w,I and r,r andi d,M asr r bclr I bld r,I brbc I,label brbs I,label bset I bst r,I call i <b>cbi</b><b> </b>I,I<b> </b>cbr<b> </b>d,I<b> </b>clr<b> </b>r<b> </b>com<b> </b>r<b> </b>cp<b> </b>r,r<b> </b>cpc<b> </b>r,r<b> </b>cpi<b> </b>d,M<b> </b>cpse<b> </b>r,r<b> </b>dec<b> </b>r<b> </b>elpm<b> </b>r,z<b> </b>eor<b> </b>r,r<b> </b>fmul<b> </b>a,a<b> </b>fmuls<b> </b>a,a<b> </b>fmulsu<b> </b>a,a<b> </b>in<b> </b>r,I<b> </b>inc<b> </b>r<b> </b>jmp<b> </b>i<b> </b>lac<b> </b>z,r<b> </b>las<b> </b>z,r<b> </b>lat<b> </b>z,r<b> </b>ld<b> </b>r,e<b> </b>ldd<b> </b>r,b<b> </b>ldi<b> </b>d,M<b> </b>lds<b> </b>r,i<b> </b>lpm<b> </b>r,z<b> </b>lsl<b> </b>r<b> </b>lsr<b> </b>r<b> </b>mov<b> </b>r,r<b> </b>movw<b> </b>r,r<b> </b>mul<b> </b>r,r<b> </b>muls<b> </b>r,r<b> </b>mulsu<b> </b>a,a<b> </b>neg<b> </b>r<b> </b>or<b> </b>r,r<b> </b>ori<b> </b>d,M<b> </b>out<b> </b>I,r<b> </b>pop<b> </b>r<b> </b>push<b> </b>r<b> </b>rcall<b> </b>i<b> </b>rjmp<b> </b>i<b> </b>rol<b> </b>r<b> </b>ror<b> </b>r<b> </b>sbc<b> </b>r,r<b> </b>sbci<b> </b>d,M<b> </b><b>sbi</b><b> </b>I,I<b> </b>sbic<b> </b>I,I<b> </b>sbiw<b> </b>w,I<b> </b>sbr<b> </b>d,M<b> </b>sbrc<b> </b>r,I<b> </b>sbrs<b> </b>r,I<b> </b>ser<b> </b>d<b> </b>st<b> </b>e,r<b> </b>std<b> </b>b,r<b> </b>sts<b> </b>i,r<b> </b>sub<b> </b>r,r<b> </b>subi<b> </b>d,M<b> </b>swap<b> </b>r<b> </b>tst<b> </b>r<b> </b>xch<b> </b>z,r<b></b></p> <h2>Print Modifiers</h2>
<p>The %-operands in the inline assembly template can be adjusted by special print-modify characters. The one-letter modifier follows the % and precedes the operand number like in &quot;%a0&quot;, or precedes the name in named operands like in &quot;%a[address]&quot;.</p>

<p>Modifier Number of <br/> Arguments Explanation Suitable <br/> Constraints %a0 1 Print pointer register as address X, Y or Z, like in &quot;LD r0, %a0+&quot; x, y, z, b, e %i0 1 Print compile-time RAM address as I/O address, like in &quot;OUT %i0, r0&quot; with argument &quot;n&quot;(&amp;SREG) n %n0 1 Print the negative of a compile-time integer constant n %r0 1 Print the register number of a register, like in &quot;CLR %r0+7&quot; for the MSB of a 64-bit register reg %x0 1 Print a function name without gs() modifier, like in &quot;%~CALL %x0&quot; with argument &quot;s&quot;(main) s %A0 1 Add 0 to the register number (no effect) reg %B0 1 Add 1 to the register number reg %C0 1 Add 2 to the register number reg %D0 1 Add 3 to the register number reg %T0%t1 2 Print the register that holds bit number %1 of register %0 reg + n %T0%T1 2 Print operands suitable for BLD/BST, like in &quot;BST %T0%T1&quot;, including the required , reg + n</p>

<dl> 
<dt>•</dt> 
<dd>Register constraints are: r, d, w, x, y, z, b, e, a, l.</dd>
</dl> <h2>Operand Modifiers</h2>
<p>Modifier Explanation Purpose lo8() 1st Byte of a link-time constant, bits 0...7 Getting parts <br/> of a byte-address hi8() 2nd Byte of a link-time constant, bits 8...15 hlo8() 3rd Byte of a link-time constant, bits 16...23 hhi8() 4th Byte of a link-time constant, bits 24...31 hh8() Same like hlo8 pm_lo8() 1st Byte of a link-time constant divided by 2, bits 1...8 Getting parts <br/> of a word-address pm_hi8() 2nd Byte of a link-time constant divided by 2, bits 9...16 pm_hh8() 3rd Byte of a link-time constant divided by 2, bits 17...24 pm() Link-time constant divided by 2 in order to get a <b>p</b>rogram <b>m</b>emory (word) addresses, like in lo8(pm(main)) Word-address gs() Function address divided by 2 in order to get a (word) addresses, like in lo8(gs(main)). <b>G</b>enerate <b>s</b>tub (trampoline) as needed. This is required to calculate the address of a code label on devices with more than 128 KiB of program memory that's supposed to be used in EICALL. For rationale, see the GCC documentation. On devices with less program memory, gs() behaves like pm() Function address <br/> for [E]ICALL</p>

<p>When the argument of a modifier is not computable at assembler-time, then the assembler has to encode the expression in an abstract form using RELOCs. Consequence is that only a very limited number of argument expressions is supported when they are not computable at assembler-time.</p> <h2>Examples</h2>
<p>Some examples show the assembly code as generated by the compiler. It's the code from the .s files as generated with option -save-temps. Adding the high-level source to the generated assembly can be turned on with <b>-fverbose-asm</b><b> since GCC v8.</b></p> <h3>Swapping Nibbles</h3>
<p>The fist example uses the swap instruction to swap the nibbles of a byte. Input and output of swap are located in the same general purpose register. This means the input operand, operand 1 below, must be located in the same register(s) like operand 0, so that the right <b>constraint</b> for operand 1 is &quot;0&quot;:</p>

<pre>asm (&quot;swap&quot; : &quot;=r&quot; (value) : &quot;0&quot; (value));
</pre>
<p> <br/> All side effects of the code are described by the constraints and the clobbers, so that there is no need for this asm to be volatile. In particular, this asm may be optimized out when the output value is unused. <br/> A shorter pattern to state that value is both input and output is by means of <b>constraint modifier</b> +</p>

<pre>asm (&quot;swap&quot; : &quot;+r&quot; (value));
</pre> <h3>Swapping Bytes</h3>
<p>Swapping nibbles was a piece of cake, so let's swap the bytes of a 16-bit value. In order to access the constituent bytes of the 16-bit input and output values, we use the <b>print modifiers</b> %A and %B.</p>

<p>The asm is placed in a small C test case so that we can inspect the resulting assembly code as generated by the compiler with -save-temps.</p>

<pre>void callee (int, int);
void func (int param)
{
    int swapped;
    asm (&quot;mov %A0, %B1&quot; &quot;\n\t&quot;
         &quot;mov %B0, %A1&quot;
         : &quot;=r&quot; (swapped) : &quot;r&quot; (param));
    callee (param, swapped);
}</pre>
<p>The &quot;\n\t&quot; <b>sequence</b> adds a line feed that is required between the two instructions, and a TAB to align the two instructions in the generated assembly. There is no &quot;\n\t&quot; after the last instruction because that would just increase the <b>size of the asm</b>. <br/> The generated assembly works as expected. The compiler wraps it in #APP / #NOAPP annotations:</p>

<pre>func:
/* #APP */
    mov r22, r25     ;  swapped, param
    mov r23, r24     ;  swapped, param
/* #NOAPP */
    jmp callee
</pre>
<p>Wrong! <b>While the generated code above is correct, the inline asm itself is not!</b> <br/> We see this with a slightly adjusted test case where the arguments of callee have been swapped, but that uses the same inline asm:</p>

<pre>void func (int param)
{
    int swapped;
    asm (&quot;mov %A0, %B1&quot; &quot;\n\t&quot;
         &quot;mov %B0, %A1&quot;
         : &quot;=r&quot; (swapped) : &quot;r&quot; (param));
    callee (swapped, param);
}
</pre>
<p>The result is the following assembly:</p>

<pre>func:
    movw r22,r24
/* #APP */
    mov r24, r25     ;  swapped, param
    mov r25, r24     ;  swapped, param
/* #NOAPP */
    jmp callee</pre>
<p>which is obviously wrong, because after the code from the inline asm, the low byte of swapped and the high byte will always have the same value of r25.</p>

<p>The reason is that the output operand overlaps the input, <i>and</i> the output is changed before all of the input operands are consumed. This is a so-called <i>early-clobber</i> situation. There are two possible solutions to this predicament:</p>

<dl> 
<dt>•</dt> 
<dd>Mark the output operand with the early-clobber <b>constraint modifier</b>:</dd>
</dl>

<pre>asm (&quot;mov %A0, %B1&quot; &quot;\n\t&quot;
     &quot;mov %B0, %A1&quot;
     : &quot;=&amp;r&quot; (swapped) : &quot;r&quot; (param));
</pre>
<dl> 
<dt>•</dt> 
<dd>Use constraints and a code sequence that expect input and output in the same registers:</dd>
</dl>

<pre>asm (&quot;eor %A0, %B0&quot; &quot;\n\t&quot;
     &quot;eor %B0, %A0&quot; &quot;\n\t&quot;
     &quot;eor %A0, %B0&quot;
     : &quot;=r&quot; (swapped) : &quot;0&quot; (param));
</pre> <h3>Accessing Memory</h3>
<p>Accessing memory requires that the AVR instructions that perform the memory access are provided with the appropriate memory address.</p>

<dl> 
<dt>1.</dt> 
<dd>The address can be provided directly, like __SREG__, 0x3f, as a symbol, or as a symbol plus a constant offset.</dd> 
<dt>2.</dt> 
<dd>Provide the address by means of an inline asm operand.</dd>
</dl>
<p>Approach 1 is simpler as it does not require an asm operand, while approach 2 is in many cases more powerful because macros defined per, say, #include &lt;<b>avr/io.h</b>&gt;<b> can be used as operands, whereas such headers are not included in the assembly code as generated by the compiler.</b></p>

<p>Reading a SFR like PORTB can be performed by</p>

<pre>asm volatile (&quot;in %0, %1&quot; : &quot;=r&quot; (result) : &quot;I&quot; _SFR_IO_ADDR (PORTB));
</pre>
<p> <br/> Macro _SFR_IO_ADDR is provided by <b>avr/sfr_defs.h</b><b> which is included by </b><b>avr/io.h</b><b>.</b></p>

<p>Since GCC v4.7, <b>print modifier</b> %i is supported, which prints RAM addresses like &amp; PORTB as an I/O address:</p>

<pre>asm volatile (&quot;in %0, %i1&quot; : &quot;=r&quot; (result) : &quot;I&quot; (&amp; PORTB));</pre>
<p>When the address is not an I/O address, then LDS or LD must be used, depending on whether the address is known at link-time or only at run-time. For example, the following macro provides the functionality to clear an SFR. The code discriminates between the possibilities that</p>
<ul> <li>The SFR address is known at compile-time and is an I/O address.</li> <li>The SFR address is known at compile-time but is not in the I/O range.</li> <li>The SFR address is not known at compile-time.</li>
</ul>

<pre>#include &lt;avr/io.h&gt;
#define CLEAR_REG(sfr)                          \
do {                                            \
  if (__builtin_constant_p (&amp; (sfr))            \
      &amp;&amp; _SFR_IO_REG_P (sfr))                   \
    asm volatile (&quot;out %i0, __zero_reg__&quot;       \
                  :: &quot;I&quot; (&amp; (sfr)) : &quot;memory&quot;); \
  else if (__builtin_constant_p (&amp; (sfr)))      \
    asm volatile (&quot;sts %0, __zero_reg__&quot;        \
                  :: &quot;n&quot; (&amp; (sfr)) : &quot;memory&quot;); \
  else                                          \
    asm volatile (&quot;st %a0, __zero_reg__&quot;        \
                  :: &quot;e&quot; (&amp; (sfr)) : &quot;memory&quot;); \
} while (0)</pre>
<p>The last case with constraint &quot;e&quot; works because &amp;sfr is a 16-bit value, and 16-bit values (and larger) start in even registers. Therefore, the address will be located in R27:R26, R29:R28 or in R31:R30, which print modifier %a will print as X, Y or Z, respectively. The address will never end up in, say, R30:R29.</p>

<p>The test case</p>

<pre>void clear_3_regs (uint8_t volatile *psfr)
{
    CLEAR_REG (PORTB);
    CLEAR_REG (UDR0);
    CLEAR_REG (*psfr);
}</pre>
<p>compiles for ATmega328 and with optimization turned on to</p>

<pre>clear_3_regs:
    movw r30,r24
/* #APP */
    out 0x5, __zero_reg__
    sts 198, __zero_reg__
    st Z,    __zero_reg__   ;  psfr
/* #NOAPP */
    ret</pre>
<p>As __builtin_constant_p is used to infer whether the address of the SFR is known at compile-time, extra care must be taken when the functionality is implemented as an inline function:</p>

<pre>static inline __attribute__((__always_inline__))
void clear_reg (uint8_t volatile *psfr)
{
  // !!! The following cast is required to make __builtin_constant_p
  // !!! work as expected in the inline function.
  uintptr_t addr = (uintptr_t) psfr;
  if (__builtin_constant_p (addr)
      &amp;&amp; _SFR_IO_REG_P (* psfr))
    asm volatile (&quot;out %i0, __zero_reg__&quot;
                  :: &quot;I&quot; (addr) : &quot;memory&quot;);
  else if (__builtin_constant_p (addr))
    asm volatile (&quot;sts %0, __zero_reg__&quot;
                  :: &quot;n&quot; (addr) : &quot;memory&quot;);
  else
    asm volatile (&quot;st %a0, __zero_reg__&quot;
                  :: &quot;e&quot; (addr) : &quot;memory&quot;);
}
void clear_3_pregs (uint8_t volatile *psfr)
{
  clear_reg (&amp; PORTB);
  clear_reg (&amp; UDR0);
  clear_reg (psfr);
}
</pre>
<p><b>Casting the address </b>psfr<b> to an integer type in the inline function is required</b> so that the compiler will recognize constant addresses. <br/> Also notice that we have to pass the <i>address of the SFR</i> to the inline function. Passing the SFR directly like in the marco approach won't work for obvious reasons.</p> <h3>Accessing Bytes of wider Expressions</h3>
<p>Finally, an example that atomically increments a 16-bit integer. The code is wrapped in IN SREG / CLI / OUT SREG to make it atomic. It reads the 16-bit value data from its absolute address, increments it and then writes it back:</p>

<pre>uint16_t volatile data;
void inc_data (void)
{
    uint16_t tmp;
    asm volatile (&quot;in __tmp_reg__, __SREG__&quot;   &quot;\n\t&quot;
                  &quot;cli&quot;                        &quot;\n\t&quot;
                  &quot;lds %A[temp], %[addr]&quot;      &quot;\n\t&quot;
                  &quot;lds %B[temp], %[addr]+1&quot;    &quot;\n\t&quot;
#ifdef __AVR_TINY__
                  // Reduced Tiny does not have ADIW.
                  &quot;subi %A[temp], lo8(-1)&quot;     &quot;\n\t&quot;
                  &quot;sbci %B[temp], hi8(-1)&quot;     &quot;\n\t&quot;
#else
                  &quot;adiw %[temp], 1&quot;            &quot;\n\t&quot;
#endif
                  &quot;sts %[addr]+1, %B[temp]&quot;    &quot;\n\t&quot;
                  &quot;sts %[addr],   %A[temp]&quot;    &quot;\n\t&quot;
                  &quot;out __SREG__, __tmp_reg__&quot;
#ifdef __AVR_TINY__
                  // No need to restrict tmp to a &quot;w&quot; register. And on
                  // avr-gcc v13.2 and older, &quot;w&quot; contains no regs.
                  : [temp] &quot;=d&quot; (tmp), &quot;+m&quot; (data)
#else
                  : [temp] &quot;=w&quot; (tmp), &quot;+m&quot; (data)
#endif
                  : [addr] &quot;i&quot; (&amp; data));
}</pre>
<p>Notice there are three different ways required to access the different bytes of the involved 16-bit entities:</p>

<ul> <li>For the 16-bit general purpose register %[temp], <b>print modifiers</b> %A and %B are used.</li> <li>For the 16-bit value data in static storage, %[addr]+1 is used to access the high byte. The resulting expression data+1 is computable at link-time and evaluated by the linker.</li> <li>In the compilation variant for Reduced Tiny, the bytes of the 16-bit subtrahend 1 are accessed with the <b>operand modifiers</b> lo8 and hi8 that are evaluated by the assembler because 1 is known at assembler-time.</li>
</ul>
<p>data is located in static storage, hence its address is known to the linker and fits <b>constraint</b> &quot;i&quot;.</p>

<p>The sole purpose of operand &quot;+m&quot; (data) is to describe the effect of the asm on data memory: It changes data. Notice that there is no &quot;memory&quot; clobber, because that operand already describes all memory side effects, and it does this in a less intrusive way than a catch-all &quot;memory&quot;. The operand is not used in the asm template; but in principle it would be possible to use it as operand with LDS and STS instead of operand [addr] &quot;i&quot; (&amp; data). However, there are many situations where a memory operand constrained by &quot;m&quot; takes a form that cannot be used with AVR instructions because there are no matching print modifiers, or because it is not known a priori what specific form the memory operand takes. In such cases, one would take the address of the operand and supply it as address in a pointer register to the inline asm. The compiler generates the required instructions for address computation, and the inline asm knows that it can use LD and ST.</p> <h3>Jumping and Branching</h3>
<p>When an inline asm contains jumps, then it also requires labels. When the label is inside the asm, then care must be taken that the label is unique in the compilation unit even when the inline asm is used multiple times, e.g. when the code is located in an unrolled loop or a function has multiple incarnations due to cloning, or simply because a macro or inline function that contains an asm statement is used more than once. <br/> There are two kinds of labels that can be used:</p>

<dl> 
<dt>•</dt> 
<dd>Local labels of the form <i>n</i>:<i> where </i><i>n</i><i> is some (small, non-negative) number. They can be targeted by means of </i><i>n</i>b<i> or </i><i>n</i>f<i>, depending on whether the jump direction is </i><b>b</b><i>ackwards or </i><b>f</b><i>orwards. Such a numeric labels may be present more than once. The taken label is the first one with the specified number in the respective direction:</i></dd>
</dl>

<pre>// Loop until bit PORTB.7 is set.
asm volatile (&quot;1: sbrs %i[sfr], %[bitno]&quot;  &quot;\n\t&quot;
              &quot;rjmp 1b&quot;
              :: [sfr] &quot;I&quot; (&amp; PORTB), [bitno] &quot;n&quot; (PB7));
</pre>
<dl> 
<dt>•</dt> 
<dd>Local labels that contain the <b>sequence</b> %= which yields some number that's unique amongst all asm incarnations in the respective compilation unit:</dd>
</dl>

<pre>// Loop until bit PORTB.7 is set.
asm volatile (&quot;.Loop.%=: sbrs %i[sfr], %[bitno]&quot;  &quot;\n\t&quot;
              &quot;rjmp .Loop.%=&quot;
              :: [sfr] &quot;I&quot; (&amp; PORTB), [bitno] &quot;n&quot; (PB7));
</pre>
<p>Which form is used is a matter of taste. In practice, the first variant is often preferred in short sequences, whereas the second form is usually seen in longer algorithms.</p>

<p>For labels that are defined in the surrounding C/C++ code, asm goto has to be used. The <b>print modifier</b> %x0 prints panic as a raw label, not as gs(panic) like it would be the case with %0.</p>

<pre>int main (void)
{
    asm goto (&quot;tst __zero_reg__&quot; &quot;\n\t&quot;
              &quot;brne %x0&quot;
              :::: panic);
    /* ...Application code here... */
    return 0;
panic:
    // __zero_reg__ is supposed to contain 0, but doesn't.
    return 1;
}
</pre>
<p>This assumes that the jump offset can be encoded in the brne instruction in all situations. When static analysis cannot prove that the jump offset fits, then a jumpity jump has to be used:</p>

<pre>asm goto (&quot;tst   __zero_reg__&quot; &quot;\n\t&quot;
          &quot;breq  1f&quot;           &quot;\n\t&quot;
          &quot;%~jmp %x0&quot;          &quot;\n&quot;
          &quot;1: ;; all fine&quot;
          :::: panic);
</pre>
<p>Sequence &quot;%~jmp&quot; yields &quot;rjmp&quot; or &quot;jmp&quot; depending on the architecture. Notice that a jmp can be relaxed to an rjmp with option -mrelax provided the jump offset fits.</p> <h2>Binding local Variables to Registers</h2>
<p>One use of GCC's asm keyword is to bind local register variables to hardware registers. <br/> <b>Such bindings of local variables to registers are only guaranteed during inline asm which has these variables as operands.</b></p> <h3>Interfacing non-ABI Functions</h3>
<p>Suppose we want to interface a non-ABI assembly function mul_8_16 that multiplies R24 with R27:R26, clobbers R0, R1 and R25, and returns the 24-bit result in R20:R19:R18. One way to implement such an interface would be to provide an assembly function that performs the required copying and call to mul_8_16. Such a function would destroy some of the performance gain obtained by using assembly for mul_8_16: Additional copying back and forth and extra CALL and RET instructions.</p>

<p>The compiler comes to the rescue. We can bind local variables to the required registers:</p>

<pre>extern void mul_8_16 (void); // Non-ABI function. Don't call in C/C++!
static inline __attribute__((__always_inline__))
__uint24 mul_8_16_gccabi (uint8_t val8, uint16_t val16)
{
    register uint8_t r24 __asm(&quot;r24&quot;) = val8;
    register __uint24 r18 __asm(&quot;r18&quot;);
    asm (&quot;%~call %x[func]&quot;  &quot;\n\t&quot;
         &quot;clr    __zero_reg__&quot;
         : &quot;=r&quot; (r18)
         : &quot;r&quot; (r24), &quot;x&quot; (val16), [func] &quot;i&quot; (mul_8_16)
         : &quot;r25&quot;, &quot;r0&quot;);
    return r18;
}
</pre>
<ul> <li>The 8-bit parameter is bound to R24, and the 24-bit return value is bound to R18...R20.</li> <li>The register keyword is mandatory.</li> <li>The hard register is specified as a string literal for the lower case register name or register number, like &quot;18&quot; or &quot;r18&quot;. Specifications like &quot;R18&quot;, 18 or &quot;Z&quot; are not supported.</li> <li>The 16-bit parameter of mul_8_16 happens to be required in R27:R26, which is the X register for which there is <b>register constraint</b> &quot;x&quot;. Therefore, no register binding is required for val16.</li> <li>As mul_8_16 clobbers the zero register R1, it has to be restored by means of</li>
</ul>

<pre>clr __zero_reg__
</pre>
<dl> 
<dt>•</dt> 
<dd>The asm is pure arithmetic and hence not volatile. (It might be advisable to make it volatile anyway, so that it won't be reorderd across <b>sei()</b><b> or </b><b>cli()</b><b> instructions.)</b></dd>
</dl>
<p>Let's have a look at how this performs in a test case:</p>

<pre>void use_mul_8_16_gccabi (uint8_t val, uint8_t a, uint8_t b)
{
    if (mul_8_16_gccabi (val, a * b) &gt;= 0x2010)
        __builtin_abort();
}
</pre>
<p> <br/> For ATmega8 we get the following assembly:</p>

<pre>use_mul_8_16_gccabi:
    mul  r22,r20
    movw r26,r0
    clr  __zero_reg__
/* #APP */
    rcall mul_8_16
    clr   __zero_reg__
/* #NOAPP */
    cpi  r18,16
    sbci r19,32
    cpc  r20,__zero_reg__
    brlo .L1
    rcall abort
.L1:
    ret
</pre>
<p>No superfluous register moves. Great!</p> <h2>Specifying the Assembly Name of Static Objects</h2>
<p>Sometimes, it is desirable to use a different name for an object or function rather than the (mangled) name from the C/C++ implementation. Just add an asm specifier with the desired name as a string literal at the end of the declaration.</p>

<p>For example, this is how <b>avr/eeprom.h</b><b> implements the </b><b>eeprom_read_double()</b><b> function:</b></p>

<pre>#if __SIZEOF_DOUBLE__ == 4
double eeprom_read_double (const double*) __asm(&quot;eeprom_read_dword&quot;);
#elif __SIZEOF_DOUBLE__ == 8
double eeprom_read_double (const double*) __asm(&quot;eeprom_read_qword&quot;);
#endif
</pre>
<ul> <li>It uses the implementation of eeprom_read_dword for eeprom_read_double, provided double is a 32-bit type.</li> <li>It uses the implementation of eeprom_read_qword for 64-bit doubles.</li>
</ul> <h2>What won't work</h2>
<p>GCC inline asm has some limitations.</p> <h3>Setting a Register on one asm and using it in a different one</h3>
<p>Sequences like the following are not supposed to work:</p>

<pre>char var;
void set_var (char c)
{
    __asm (&quot;inc r24&quot;);
    __asm (&quot;sts var, r24&quot;);
}
</pre>
<ul> <li>There is no guarantee whatsoever that the value in R24 will survive from one asm to the next. Such code might work in many situations, but it is still wrong and the compiler may very well put instructions bewtween the asm statements that change R24 prior to the first asm and also between the asm statements.</li> <li>R24 is changed without noticing the compiler. When R24 contains other data, then that data will be trashed.</li>
</ul>
<p>A correct code would be</p>

<pre>__asm (&quot;inc %0&quot;    &quot;\n\t&quot;
       &quot;sts var, %0&quot;
       :: &quot;r&quot; (c) : &quot;memory&quot;);
</pre>
<p> <br/> or</p>

<pre>__asm (&quot;inc %1&quot;    &quot;\n\t&quot;
       &quot;sts %0, %1&quot;
       : &quot;=m&quot; (var) : &quot;r&quot; (c));
</pre> <h3>Letting an Operand cross the Boundaries of the Y Register</h3>
<p>It is not possible to bind a value to a local register variable that crosses the boundaries of the Y register. For example, trying to bind a 32-bit value to R31:R28 by means of</p>

<pre>register uint32_t r28 __asm (&quot;28&quot;);
</pre>
<p> <br/> will result in an error message like</p>

<pre>error: register specified for 'r28' isn't suitable for data type
</pre>
<p>Similarly, an operand described by a constraint will be located either completely below the Y register, as part of Y register, or above it.</p> <h3>Using Matching Constraints =0&quot;...&quot;=9&quot; with Output Operands&quot;</h3>
<p>Suppose we want an inline asm that returns the low byte of a 16-bit value val16:</p>

<pre>asm (&quot;&quot; : &quot;=1&quot; (lo8) : &quot;r&quot; (val16));
</pre>
<p> <br/> The diagnostic will be:</p>

<pre>error: matching constraint not valid in output operand
</pre>
