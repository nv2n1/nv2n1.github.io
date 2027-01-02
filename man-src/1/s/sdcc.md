---
title: "sdcc(1)"
name: "sdcc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdcc/"
description: "sdcc – Small Device C Compiler"
---

<p>sdcc – Small Device C Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>sdcc [options] filename</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of SDCC, and is limited to the meaning of the options.</p>
<p>For complete and current documentation, refer to the <b>SDCC Compiler User Guide.</b></p>
 <h2>DESCRIPTION</h2>
<p><b>SDCC</b> is free open source, retargettable, optimizing ANSI-C compiler designed for 8 bit Microprocessors. The current version targets Intel MCS51 based Microprocessors (8031, 8032, 8051, 8052, etc.), Dallas DS80C390 variants, Freescale (formerly Motorola) HC08 and Zilog Z80 based MCUs (z80, z180, gbz80, Rabbit 2000/3000). It can be retargeted for other microprocessors, support for Microchip PIC is under development.</p>
<p><b>SDCC</b> uses a modified version of ASXXXX &amp; ASLINK, free open source retargetable assembler &amp; linker.</p>
<p><b>SDCC</b> has extensive language extensions suitable for utilizing various microcontrollers and underlying hardware effectively.</p>
<p><b>SDCC</b> uses <b>ASXXXX</b> &amp; <b>ASLINK</b>, a Freeware, retargettable assembler &amp; linker. <b>SDCC</b> has extensive language extensions suitable for utilizing various microcontrollers and underlying hardware effectively.</p>
<p>The compiler also allows inline assembler code to be embedded anywhere in a function. In addition, routines developed in assembly can also be called.</p>
 <h2>PROCESSOR SELECTION OPTIONS</h2>
<dl> 
<dt><b>-mmcs51</b></dt> 
<dd>Generate code for the MCS51 (8051) family of processors. This is the default processor target.</dd> 
<dt><b>-mds390</b></dt> 
<dd>Generate code for the DS80C390 processor.</dd> 
<dt><b>-mds400</b></dt> 
<dd>Generate code for the DS80C400 processor.</dd> 
<dt><b>-mz80</b></dt> 
<dd>Generate code for the Z80 family of processors.</dd> 
<dt><b>-mhc08</b></dt> 
<dd>Generate code for the GameBoy Z80 processor.</dd> 
<dt><b>-mz80</b></dt> 
<dd>Generate code for the Zilog Z80 family of processors.</dd> 
<dt><b>-mz180</b></dt> 
<dd>Generate code for the Zilog Z180 family of processors.</dd> 
<dt><b>-mr2k</b></dt> 
<dd>Generate code for the Rabbit 2000 / Rabbit 3000 family of processors.&quot;</dd> 
<dt><b>-mr3ka</b></dt> 
<dd>Generate code for the Rabbit 2000 / Rabbit 3000 family of processors. Check XXXXX&quot;</dd> 
<dt><b>-mgbz80</b></dt> 
<dd>Generate code for the GameBoy Z80 processor (Not actively maintained).</dd> 
<dt><b>-mpic14</b></dt> 
<dd>Generate code for the Microchip PIC 14-bit processors (p16f84 and variants. In development, not complete).</dd> 
<dt><b>-mpic16</b></dt> 
<dd>Generate code for the Microchip PIC 16-bit processors (p18f452 and variants. In development, not complete).</dd> 
<dt><b>-mtlcs900h</b></dt> 
<dd>Generate code for the Toshiba TLCS-900H processor (Not maintained, not complete).</dd> 
<dt><b>-mxa51</b></dt> 
<dd>Generate code for the Phillips XA51 processor (Not maintained, not complete).</dd> 
<dt><b>-mstm8</b></dt> 
<dd>Generate code for the STM8 processor.</dd>
</dl> <h2>PREPROCESSOR OPTIONS</h2>
<dl> 
<dt><b>-I</b><i>&lt;path&gt;</i></dt> 
<dd>The additional location where the pre processor will look for `&lt;..h&gt;' or `..h' files.</dd> 
<dt><b>-D </b><i>&lt;macro[=value]&gt;</i></dt> 
<dd>Command line definition of macros. Passed to the pre processor.</dd> 
<dt><b>-M</b></dt> 
<dd>Tell the preprocessor to output a rule suitable for make describing the dependencies of each object file. For each source file, the preprocessor outputs one make-rule whose target is the object file name for that source file and whose dependencies are all the files `#include'd in it. This rule may be a single line or may be continued with `\'-newline if it is long. The list of rules is printed on standard output instead of the preprocessed C program. <b>`-M'</b> implies <b>`-E'</b>.</dd> 
<dt><b>-C</b></dt> 
<dd>Tell the preprocessor not to discard comments. Used with the <b>`-E'</b> option.</dd> 
<dt><b>-MM</b></dt> 
<dd>Like <b>`-M'</b> but the output mentions only the user header files included with `#include &quot;file&quot;'. System header files included with `#include &lt;file&gt;' are omitted.</dd> 
<dt><b>-A </b><i>question(answer)</i></dt> 
<dd>Assert the answer answer for question, in case it is tested with a preprocessor conditional such as `#if #question(answer)'. <b>`-A-'</b> disables the standard assertions that normally describe the target machine.</dd> 
<dt><b>-A </b><i>question</i></dt> 
<dd>(answer) Assert the answer answer for question, in case it is tested with a preprocessor conditional such as `#if #question(answer)'. <b>`-A-'</b> disables the standard assertions that normally describe the target machine.</dd> 
<dt><b>-Umacro</b></dt> 
<dd>Undefine macro macro. <b>`-U'</b> options are evaluated after all <b>`-D'</b> options, but before any <b>`-include'</b> and <b>`-imacros'</b> options.</dd> 
<dt><b>-dM</b></dt> 
<dd>Tell the preprocessor to output only a list of the macro definitions that are in effect at the end of preprocessing. Used with the <b>'-E'</b> option.</dd> 
<dt><b>-dD</b></dt> 
<dd>Tell the preprocessor to pass all macro definitions into the output, in their proper sequence in the rest of the output.</dd> 
<dt><b>-dN</b></dt> 
<dd>Like <b>`-dD'</b>except that the macro arguments and contents are omitted. Only `#define name' is included in the output.  </dd>
</dl> <h2>LINKER OPTIONS</h2>
<dl> 
<dt><b>-L, -lib-path</b><i>&lt;absolute path to additional libraries&gt;</i></dt> 
<dd>This option is passed to the linkage editor's additional libraries search path. The path name must be absolute. Additional library files may be specified in the command line. See section Compiling programs for more details.</dd> 
<dt><b>--xram-loc </b><i>&lt;Value&gt;</i></dt> 
<dd>The start location of the external ram, default value is 0. The value entered can be in Hexadecimal or Decimal format, e.g.: <b>--xram-loc 0x8000</b> or <b>--xram-loc 32768</b>.</dd> 
<dt><b>--code-loc </b><i>&lt;Value&gt;</i></dt> 
<dd>The start location of the code segment, default value 0. Note when this option is used the interrupt vector table is also relocated to the given address. The value entered can be in Hexadecimal or Decimal format, e.g.: <b>--code-loc 0x8000</b> or <b>--code-loc 32768</b>.</dd> 
<dt><b>--stack-loc </b><i>&lt;Value&gt;</i></dt> 
<dd>The initial value of the stack pointer. The default value of the stack pointer is <b>0x07</b> if only register bank 0 is used, if other register banks are used then the stack pointer is initialized to the location above the highest register bank used. eg. if register banks 1 &amp; 2 are used the stack pointer will default to location <b>0x18</b>. The value entered can be in Hexadecimal or Decimal format, eg. <b>--stack-loc 0x20</b> or <b>--stack-loc 32</b>. If all four register banks are used the stack will be placed after the data segment (equivalent to <b>--stack-after-data</b>)</dd> 
<dt><b>--stack-after-data</b></dt> 
<dd>This option will cause the stack to be located in the internal ram after the data segment.</dd> 
<dt><b>--data-loc </b><i>&lt;Value&gt;</i></dt> 
<dd>The start location of the internal ram data segment, the default value is <b>0x30</b>. The value entered can be in Hexadecimal or Decimal format, eg. <b>--data-loc 0x20</b> or <b>--data-loc 32</b>.</dd> 
<dt><b>--idata-loc </b><i>&lt;Value&gt;</i></dt> 
<dd>The start location of the indirectly addressable internal ram, default value is <b>0x80</b>. The value entered can be in Hexadecimal or Decimal format, eg. <b>--idata-loc 0x88</b> or <b>--idata-loc 136</b>.</dd> 
<dt><b>--out-fmt-ihx</b></dt> 
<dd>The linker output (final object code) is in Intel Hex format. (This is the default option).</dd> 
<dt><b>--out-fmt-s19</b></dt> 
<dd>The linker output (final object code) is in Motorola S19 format.  </dd>
</dl> <h2>MCS51 OPTIONS</h2>
<dl> 
<dt><b>--model-large</b></dt> 
<dd>Generate code for Large model programs see section Memory Models for more details. If this option is used all source files in the project should be compiled with this option. In addition the standard library routines are compiled with small model, they will need to be recompiled.</dd> 
<dt><b>--model-small</b></dt> 
<dd>Generate code for Small Model programs see section Memory Models for more details. This is the default model.  </dd>
</dl> <h2>DS390 / DS400 OPTIONS</h2>
<dl> 
<dt><b>--model-flat24</b></dt> 
<dd>Generate 24-bit flat mode code. This is the one and only that the ds390 code generator supports right now and is default when using <b>-mds390</b>.</dd> 
<dt><b>--protect-sp-update</b></dt> 
<dd>Disable interrupts during ESP:SP updates.</dd> 
<dt><b>_--stack-10bit</b></dt> 
<dd>Generate code for the 10 bit stack mode of the Dallas DS80C390 part. This is the one and only that the ds390 code generator supports right now and is default when using <b>-mds390</b>. In this mode, the stack is located in the lower 1K of the internal RAM, which is mapped to <b>0x400000</b> . Note that the support is incomplete, since it still uses a single byte as the stack pointer. This means that only the lower 256 bytes of the potential 1K stack space will actually be used. However, this does allow you to reclaim the precious 256 bytes of low RAM for use for the DATA and IDATA segments. The compiler will not generate any code to put the processor into 10 bit stack mode. It is important to ensure that the processor is in this mode before calling any re-entrant functions compiled with this option. In principle, this should work with the <b>--stack-auto option</b>, but that has not been tested. It is incompatible with the <b>--xstack</b> option. It also only makes sense if the processor is in 24 bit contiguous addressing mode (see the <b>--model-flat24</b> option).</dd>
</dl> <h2>Z80 Options</h2>
<dl> 
<dt><b>--callee-saves-bc</b></dt> 
<dd>Force a called function to always save BC.</dd> 
<dt><b>--no-std-crt0</b></dt> 
<dd>When linking, skip the standard crt0.o object file. You must provide your own crt0.o for your system when linking.  </dd>
</dl> <h2>OPTIMIZATIONS OPTIONS</h2>
<dl> 
<dt><b>--nogcse</b></dt> 
<dd>Will not do global subexpression elimination, this option may be used when the compiler creates undesirably large stack/data spaces to store compiler temporaries. A warning message will be generated when this happens and the compiler will indicate the number of extra bytes it allocated. It recommended that this option NOT be used, <b>#pragma NOGCSE</b> can be used to turn off global subexpression elimination for a given function only.</dd> 
<dt><b>--noinvariant</b></dt> 
<dd>Will not do loop invariant optimizations, this may be turned off for reasons explained for the previous option. For more details of loop optimizations performed see section Loop Invariants.It recommended that this option NOT be used, <b>#pragma NOINVARIANT</b> can be used to turn off invariant optimizations for a given function only.</dd> 
<dt><b>--noinduction</b></dt> 
<dd>Will not do loop induction optimizations, see section strength reduction for more details. It is recommended that this option is NOT used, <b>#pragma NOINDUCTION</b> can be used to turn off induction optimizations for a given function only.</dd> 
<dt><b>--nojtbound</b></dt> 
<dd>Will not generate boundary condition check when switch statements are implemented using jump-tables. It is recommended that this option is NOT used, <b>#pragma NOJTBOUND</b> can be used to turn off boundary checking for jump tables for a given function only.</dd> 
<dt><b>--noloopreverse</b></dt> 
<dd>Will not do loop reversal optimization.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-c, --compile-only</b></dt> 
<dd>will compile and assemble the source, but will not call the linkage editor.</dd> 
<dt><b>-E</b></dt> 
<dd>Run only the C preprocessor. Preprocess all the C source files specified and output the results to standard output.</dd> 
<dt><b>--stack-auto</b></dt> 
<dd>All functions in the source file will be compiled as reentrant, i.e. the parameters and local variables will be allocated on the stack. If this option is used all source files in the project should be compiled with this option.</dd> 
<dt><b>--xstack</b></dt> 
<dd>Uses a pseudo stack in the first 256 bytes in the external ram for allocating variables and passing parameters.</dd> 
<dt><b>--callee-saves </b><i>function1[,function2][,function3]....</i></dt> 
<dd>The compiler by default uses a caller saves convention for register saving across function calls, however this can cause unnecessary register pushing &amp; popping when calling small functions from larger functions. This option can be used to switch the register saving convention for the function names specified. The compiler will not save registers when calling these functions, no extra code will be generated at the entry &amp; exit for these functions to save &amp; restore the registers used by these functions, this can <i>SUBSTANTIALLY</i> reduce code &amp; improve run time performance of the generated code. In the future the compiler (with interprocedural analysis) will be able to determine the appropriate scheme to use for each function call. <i>DO NOT</i> use this option for built-in functions such as <b>_muluint</b>..., if this option is used for a library function the appropriate library function needs to be recompiled with the same option. If the project consists of multiple source files then all the source file should be compiled with the same <b>--callee-saves</b> option string.</dd> 
<dt><b>--debug</b></dt> 
<dd>When this option is used the compiler will generate debug information, that can be used with the <b>SDCDB</b>. The debug information is collected in a file with .cdb extension.</dd> 
<dt><b>--regextend</b></dt> 
<dd>This option is obsolete and isn't supported anymore.</dd> 
<dt><b>--noregparms</b></dt> 
<dd>This option is obsolete and isn't supported anymore.</dd> 
<dt><b>--peep-file</b><i>&lt;filename&gt;</i></dt> 
<dd>This option can be used to use additional rules to be used by the peep hole optimizer.</dd> 
<dt><b>-S</b></dt> 
<dd>Stop after the stage of compilation proper; do not assemble. The output is an assembler code file for the input file specified.</dd> 
<dt><b>-Wa_</b><i>asmOption[,asmOption]...]</i></dt> 
<dd>Pass the asmOption to the assembler.</dd> 
<dt><b>-Wl_</b><i>linkOption[,linkOption]...]</i></dt> 
<dd>Pass the linkOption to the linker.</dd> 
<dt><b>--int-long-reent</b></dt> 
<dd>Integer (16 bit) and long (32 bit) libraries have been compiled as reentrant. Note by default these libraries are compiled as non-reentrant.</dd> 
<dt><b>--cyclomatic</b></dt> 
<dd>This option will cause the compiler to generate an information message for each function in the source file. The message contains some important information about the function. The number of edges and nodes the compiler detected in the control flow graph of the function, and most importantly the cyclomatic complexity.</dd> 
<dt><b>--float-reent</b></dt> 
<dd>Floating point library is compiled as reentrant.</dd> 
<dt><b>--nooverlay</b></dt> 
<dd>The compiler will not overlay parameters and local variables of any function, see section Parameters and local variables for more details.</dd> 
<dt><b>--main-return</b></dt> 
<dd>This option can be used when the code generated is called by a monitor program. The compiler will generate a 'ret' upon return from the 'main' function. The default option is to lock up i.e. generate a 'ljmp '.</dd> 
<dt><b>--no-peep</b></dt> 
<dd>Disable peep-hole optimization.</dd> 
<dt><b>--peep-asm</b></dt> 
<dd>Pass the inline assembler code through the peep hole optimizer. This can cause unexpected changes to inline assembler code, please go through the peephole optimizer rules defined in the source file tree '&lt;target&gt;/peeph.def' before using this option.</dd> 
<dt><b>--iram-size </b><i>&lt;Value&gt;</i></dt> 
<dd>Causes the linker to check if the internal ram usage is within limits of the given value.</dd> 
<dt><b>--nostdincl</b></dt> 
<dd>This will prevent the compiler from passing on the default include path to the preprocessor.</dd> 
<dt><b>--nostdlib</b></dt> 
<dd>This will prevent the compiler from passing on the default library path to the linker.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Shows the various actions the compiler is performing.</dd> 
<dt><b>-V</b></dt> 
<dd>Shows the actual commands the compiler is executing.  </dd>
</dl> <h2>INTERMEDIATE DUMP OPTIONS</h2>
<p>The following options are provided for the purpose of retargetting and debugging the compiler. These provided a means to dump the intermediate code (iCode) generated by the compiler in human readable form at various stages of the compilation process.</p>
<dl> 
<dt><b>--dumpraw</b></dt> 
<dd>This option will cause the compiler to dump the intermediate code into a file of named &lt;source filename&gt;. <b>dumpraw</b> just after the intermediate code has been generated for a function, i.e. before any optimizations are done. The basic blocks at this stage ordered in the depth first number, so they may not be in sequence of execution.</dd> 
<dt><b>--dumpgcse</b></dt> 
<dd>Will create a dump of iCode's, after global subexpression elimination, into a file named &lt;source filename&gt;.dumpgcse.</dd> 
<dt><b>--dumpdeadcode</b></dt> 
<dd>Will create a dump of iCode's, after deadcode elimination, into a file named &lt;source filename&gt;.dumpdeadcode.</dd> 
<dt><b>--dumploop</b></dt> 
<dd>Will create a dump of iCode's, after loop optimizations, into a file named &lt;source filename&gt;.dumploop.</dd> 
<dt><b>--dumprange</b></dt> 
<dd>Will create a dump of iCode's, after live range analysis, into a file named &lt;source filename&gt;.dumprange.</dd> 
<dt><b>--dumlrange</b></dt> 
<dd>Will dump the life ranges for all symbols.</dd> 
<dt><b>--dumpregassign</b></dt> 
<dd>Will create a dump of iCode's, after register assignment, into a file named &lt;source filename&gt;.dumprassgn.</dd> 
<dt><b>--dumplrange</b></dt> 
<dd>Will create a dump of the live ranges of iTemp's</dd> 
<dt><b>--dumpall</b></dt> 
<dd>Will cause all the above mentioned dumps to be created.  </dd>
</dl> <h2>COPYING</h2>
<p>The entire source code for the compiler is distributed under GNU General Public License.</p>
 <h2>SEE ALSO</h2>
<p>sdcpp(1), asxxxx(1), aslink(1).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
