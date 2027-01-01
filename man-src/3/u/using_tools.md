---
title: "using_tools(3)"
name: "using_tools"
section: "3"
letter: "u"
url: "/docs/linux/man/3-using_tools/"
description: "using_tools – Using the GNU tools"
---

<p>using_tools – Using the GNU tools</p>
<p>This is a short summary of the AVR-specific aspects of using the GNU tools. Normally, the generic documentation of these tools is fairly large and maintained in texinfo files. Command-line options are explained in detail in the manual page.</p> <h2>Options for the C compiler avr-gcc</h2> <h3>Machine-specific options for the AVR</h3>
<p>The following machine-specific options are recognized by the C compiler frontend. The preprocessor will define the macros __AVR and __AVR__ (to the value 1) when compiling for an AVR target. The macro AVR will be defined as well, except in strict ANSI mode.</p>

<p>There are many options supported by avr-gcc, which also depend on the compiler version. For a complete overview, please see the documentation of avr-gcc's command line options. Here are links to supported options of the respective release series:</p>

<ul> <li>Current development (work in progress)</li> <li>v14</li> <li>v13.2, v13.3</li> <li>v12.3, v12.4</li> <li>v11</li> <li>v10</li> <li>v9</li> <li>v8</li> <li>v7</li> <li>v6</li> <li>v5</li> <li>v4.9</li> <li>v4.8</li> <li>v4.7</li>
</ul>
<p>Apart from the documentation of command line options, the linked pages also contain:</p>

<ul> <li>The documentation of built-in macros like __AVR_ARCH__, __AVR_ATmega328P__ and __AVR_HAVE_MUL__, just to mention a few.</li> <li>How the compiler treats the RAMPX, RAMPY, RAMPZ and RAMPD special function registers on devices that have (one of) them.</li> <li>How the compiler treats the EIND special function register on devices with more than 128 KiB of program memory, and how indirect calls are realized on such devices.</li>
</ul>
<dl> 
<dt><b></b>-mmcu=<i>arch</i><i> </i></dt> 
 
 
 
<dt><b></b>-mmcu=<i>mcu</i><i> </i></dt> 
 
 
<dd>Compile code for architecture <i>arch</i><i> resp. AVR device </i><i>mcu</i><i>.</i>  </dd>
</dl>
<p>Since GCC v5, the compiler no more supports indivitual devices, instead the compiler comes with device specs files that describe which options to use with each sub-processes like pre-processor, compiler proper, assembler and linker.</p>

<p>The purpose of these specs files is to add support for AVR devices that the compiler does not yet support.</p>

<p>The easiest way to add support for an unsupported device is to use device support from an atpack archive as provided by the hardware manufacturer. Apart from the <i>mcu</i><i> specific specs file, it provides device headers </i>io*.h<i>, startup code </i>crt<i>mcu</i>.o<i> and device library </i>lib<i>mcu</i>.a<i>.</i></p>
 <h3>Selected general compiler options</h3>
<p>The following general gcc options might be of some interest to AVR users.</p>

<dl> 
<dt><b></b>-O<i>n</i><i> </i></dt> 
 
 
<dd>Optimization level <i>n</i>. Increasing <i>n</i> is meant to optimize more.  </dd>
</dl>
<p><b></b>-O0<b></b> reduces compilation time and makes debugging produce the expected results. This is the default. <br/> Turning off all optimizations will prevent some warnings from being issued since the generation of those warnings depends on code analysis steps that are only performed when optimizing (unreachable code, unused variables). Moreover, the delay routines in &lt;<b>util/delay.h</b>&gt;<b> require optimization to be turned on.</b></p>

<p><b></b>-O2<b></b> optimizes for speed, but without enabling very expensive optimizations like -O3 does.</p>

<p><b></b>-Os<b></b> turns on all -O2 optimizations except those that often increase code size. In most cases, this is the preferred optimization level for AVR programs.</p>

<p><b></b>-Og<b></b> optimizes debugging experience. This should be the optimization level of choice for the standard edit-compile-debug cycle, offering a reasonable level of optimization while maintaining fast compilation and a good debugging experience.</p>

<p><b></b>-O3<b></b> attempts to inline all &quot;simple&quot; functions and might unroll some loops. For the AVR target, this will normally constitute a large pessimization due to the code increasement.</p>

<p><b></b>-O<b></b> is equivalent to <b></b>-O1<b></b>. The compiler tries to reduce code size and execution time, without performing any optimizations that take a great deal of compilation time.</p>

<p>See also the <b>appropriate FAQ entry</b> for issues regarding debugging optimized code.</p>

<dl> 
<dt><b></b>-Wp,<i>preprocessor-options</i><i> </i></dt> 
 
 
 
<dt><b></b>-Wa,<i>assembler-options</i><i> </i></dt> 
 
 
 
<dt><b></b>-Wl,<i>linker-options</i><i> </i></dt> 
 
 
<dd>Pass the listed options to the C preprocessor, the assembler or the linker, respectively. Several options can be passed at once when they are separated by a , (comma).  </dd> 
<dt><b></b>-g<b> </b></dt> 
 
 
<dd>Generate debugging information that can be used by avr-gdb. GCC v12 changed the default from STABS to DWARF. Different DWARF levels can be selected by -g2 or -gdwarf-3. <br/> The compiler may use GNU extensions to the DWARF format. When a debugger has problems with that, try -gstrict-dwarf.  </dd> 
<dt><b></b>-x <i>lang</i><i> </i></dt> 
 
 
 
<dt><b></b>-x none<b> </b></dt> 
 
 
<dd>Compile the following files in language <i>lang</i>. Values for <i>lang</i> are: c, c++, assembler, assembler-with-cpp and none.  </dd>
</dl>
<p>For example, GCC does not recognize the .asm file extension as assembly source. With -x assembler-with-cpp file.asm, the compiler first runs the C preprocessor on file.asm (so that #include &lt;<b>avr/io.h</b>&gt;<b> can be used in assembly), and then calls the assembler.</b></p>

<p>Another use case is to compile a C file that's read from standard input, which is specified as - (dash) instead of the name of a source file. As no source file name is specified, the compiler must be told which language to use: The command</p>

<pre>$ echo '#include &lt;avr/io.h&gt;' | avr-gcc -xc - -mmcu=atmega8 -E -dM | grep _VECTOR
</pre>
<p> <br/> pre-processes the C file #include &lt;<b>avr/io.h</b>&gt;<b> and writes all macro definitions to stdout. The output is then filtered by </b>grep<b> to show all possible </b><b>ISR</b><b> vector names for ATmega8.</b></p>

<p>-x none returns to the default for the following inputs, i.e. infer the respective source languages from the file extensions.</p>

<dl> 
<dt><b></b>-save-temps<b> </b></dt> 
 
 
 
<dt><b></b>-save-temps=obj<b> </b></dt> 
 
 
 
<dt><b></b>-save-temps=cwd<b> </b></dt> 
 
 
 
<dt><b></b>-fverbose-asm<b> </b></dt> 
 
 
 
<dt><b></b>-dumpbase <i>base</i><i> </i></dt> 
 
 
 
<dt><b></b>-dumpdir <i>dir</i><i> </i></dt> 
 
 
<dd>Don't remove temporary, intermediate files like C preprocessor output and assembly code generated by the compiler. The intermediate files have file extension .i (preprocessed C), .ii (preprocessed C++) and .s (preprocessed assembly, compiler-generated assembly).  </dd>
</dl>
<p>-dumpbase and -dumpdir can be used to adjust file names and locations.</p>

<p>With -fverbose-asm, the compiler adds the high level source code to the assembly output. Compiling without debugging information (-g0) improves legibility of the generated assembly.</p>

<p>The preprocessed files can be used to check if macro expansions work as expected. With -g3 or higher, the preprocessed files will also contain all macro definitions and indications where they are defined: Built-in, on the command line, or in some header file as indicated by #line notes.</p>

<dl> 
<dt><b></b>-l<i>name</i><i> </i></dt> 
 
 
<dd>Locate the archive library named lib<i>name</i>.a, and use it to resolve currently unresolved symbols from it. The library is searched along a path that consists of builtin pathname entries that have been specified at configure time (e. g. /usr/local/avr/lib on Unix systems), possibly extended by pathname entries as specified by -L options (that must precede the -l options on the command-line).  </dd> 
<dt><b></b>-L<i>path</i><i> </i></dt> 
 
 
<dd>Additional directory <i>path</i> to look for archive libraries requested by -l options.  </dd> 
<dt><b></b>-ffunction-sections<b> </b></dt> 
 
 
 
<dt><b></b>-fdata-sections<b> </b></dt> 
 
 
<dd>Put each function resp. object in static storage in its own <b>input section</b>. This is used with -Wl,--gc-sections so the linker can better garbage-collect unused sections, which are sections that are neither referenced by other sections, nor are marked as KEEP, nor are referenced by an entry symbol.  </dd> 
<dt><b></b>-mrelax<b> </b></dt> 
 
 
<dd>Replace JMP and CALL instructions with the faster and shorter RJMP and RCALL instructions if possible. That optimization is performed by the linker, and the assembler must not resolve some expressions, which is all arranged by -mrelax.  </dd> 
<dt><b></b>-Tbss <i>org</i><i> </i></dt> 
 
 
 
<dt><b></b>-Tdata <i>org</i><i> </i></dt> 
 
 
 
<dt><b></b>-Ttext <i>org</i><i> </i></dt> 
 
 
<dd>Start the .bss, .data, or .text section at VMA address <i>org</i>, respectively.  </dd> 
<dt><b></b>-T <i>scriptfile</i><i> </i></dt> 
 
 
<dd>Use <i>scriptfile</i> as the linker script, replacing or augmenting the default linker script.  </dd>
</dl>
<p>Default linker scripts are stored in a system-specific location (e. g. under /usr/local/avr/lib/ldscripts on Unix systems), and consist of the AVR architecture name (avr2 through avrxmega7) with the suffix .x appended. They describe how the various <b>memory sections</b> will be linked together and which input sections go into them. Notice that the default linker scripts are part of the linker binary, changing them on file will have no effect.</p>

<p>For a simple linker script augmentation, see the avr-gcc Wiki on named address spaces.</p>

<dl> 
<dt><b></b>-nostdlib<b> </b></dt> 
 
 
<dd>Don't link against standard libraries.  </dd> 
<dt><b></b>-nodefaultlibs<b> </b></dt> 
 
 
<dd>Don't link against default libraries.  </dd> 
<dt><b></b>-nodevicelib<b> </b></dt> 
 
 
<dd>Don't link against AVR-LibC's lib<i>mcu</i>.a<i> that contains EEPROM support and other stuff. This can be used when no such library is available.</i>  </dd> 
<dt><b></b>-nostartfiles<b> </b></dt> 
 
 
<dd>Don't link against AVR-LibC's <b>startup code</b> crt<i>mcu</i>.o<i>.</i>  </dd>
</dl>
<p>Notice that parts of the startup code are provided by libgcc.a. To get rid of that, one can -nostdlib or -nodefaultlibs; however that also removes other code like functions required for arithmetic. To just get rid of the startup bits, define the respective symbols, for example <br/> -Wl,--defsym,__do_clear_bss=0 and similar for __do_copy_data, __do_global_ctors and __do_global_dtors.</p>

<dl> 
<dt><b></b>-funsigned-char<b> </b></dt> 
 
 
<dd>This option changes the binary interface! <br/> Make any unqualfied char type an unsigned char. Without this option, they default to a signed char.  </dd> 
<dt><b></b>-funsigned-bitfields<b> </b></dt> 
 
 
<dd>This option changes the binary interface! <br/> Make any unqualified bitfield type unsigned. By default, they are signed.  </dd> 
<dt><b></b>-fshort-enums<b> </b></dt> 
 
 
<dd>This option changes the binary interface! <br/> Allocate to an enum type only as many bytes as it needs for the declared range of possible values. Specifically, the enum type will be equivalent to the smallest integer type which has enough room.  </dd> 
<dt><b></b>-fpack-struct<b> </b></dt> 
 
 
<dd>This option changes the binary interface! <br/> Pack all structure members together without holes.  </dd> 
<dt><b></b>-fno-jump-tables<b> </b></dt> 
 
 
<dd>Do not generate tablejump instructions. By default, jump tables can be used to optimize switch statements. When turned off, sequences of compare statements are used instead. Jump tables are usually faster to execute on average, but in particular for switch statements, where most of the jumps would go to the default label, they might waste a bit of flash memory.  </dd>
</dl>
<p>Note: Sinve GCC v4.9.2, tablejump code uses the ELPM instruction to read from jump tables. In older version, use the -fno-jump-tables switch when compiling a bootloader for devices with more than 64 KiB of code memory.</p>

<dl> 
<dt><b></b>-ffreestanding<b> </b></dt> 
 
 
<dd>Assume a &quot;freestanding&quot; environment as per the C standard. This turns off automatic builtin functions (though they can still be reached by prepending __builtin_ to the actual function name). It also makes the compiler not complain when main() is declared with a void return type. (In most cases, main() won't even return anyway, and hence using a return type of int has no downsides at all).  </dd>
</dl>
<p>However, this option also turns off all optimizations normally done by the compiler which assume that functions known by a certain name behave as described by the standard. For example, applying the function <b>strlen()</b> to a literal string will normally cause the compiler to immediately replace that call by the actual length of the string, while with -ffreestanding, it will always call <b>strlen()</b> at run-time.</p>
 <h2>Options for the assembler avr-as</h2>
<p><b>Note</b></p>
<p>The preferred way to assemble a file is by means of using avr-gcc:</p><ul> <li>avr-gcc, which is a driver program to call sub-programs like the compiler proper or the assembler, knows which options it has to add to the assembler's command line, like: -mmcu=<i>arch</i><i>, </i>-mno-skip-bug<i>, etc.</i></li> <li>avr-gcc will call the C preprocessor on the assembler input for sources with extensions .S and .sx. For other extensions, use</li>
</ul>

<pre>$ avr-gcc -x assembler-with-cpp file.asm ...
</pre>
<p> <br/> This allows to use C preprocessor directives like</p>

<pre>#include &lt;avr/io.h&gt;
</pre>
<p> <br/> in assembly sources.</p> <h3>Machine-specific assembler options</h3>
<dl> 
<dt><b></b>-mmcu=<b></b><i>architecture</i><b> </b></dt> 
 
 
 
<dt><b></b>-mmcu=<b></b><i>mcu</i><b> </b></dt> 
 
 
<dd>avr-as does not support all <i>mcu</i>s supported by the compiler. As explained in the note above, the preferred way to run the assembler is by using the compiler driver avr-gcc.  </dd> 
<dt><b></b>-mall-opcodes<b> </b></dt> 
 
 
<dd>Turns off opcode checking, and allows any possible AVR opcode to be assembled.  </dd> 
<dt><b></b>-mno-skip-bug<b> </b></dt> 
 
 
<dd>Don't emit a warning when trying to skip a 2-word instruction with a CPSE/SBIC/SBIS/SBRC/SBRS instruction. Early AVR devices suffered from a hardware bug where these instructions could not be properly skipped.  </dd> 
<dt><b></b>-mno-wrap<b> </b></dt> 
 
 
<dd>For RJMP/RCALL instructions, don't allow the target address to wrap around for devices that have more than 8 KiB of memory.  </dd> 
<dt><b></b>--gstabs<b> </b></dt> 
 
 
<dd>Generate .stabs debugging symbols for assembler source lines. This enables avr-gdb to trace through assembler source files. This option <i>must not</i> be used when assembling sources that have been generated by the C compiler; these files already contain the appropriate line number information from the C source files.  </dd> 
<dt><b></b>-a[cdhlmns=<i>file</i>]<i> </i></dt> 
 
 
<dd>Turn on the assembler listing. The sub-options are:</dd> 
<dt> •</dt> 
<dd>c omit false conditionals</dd> 
<dt> •</dt> 
<dd>d omit debugging directives</dd> 
<dt> •</dt> 
<dd>h include high-level source</dd> 
<dt> •</dt> 
<dd>l include assembly</dd> 
<dt> •</dt> 
<dd>m include macro expansions</dd> 
<dt> •</dt> 
<dd>n omit forms processing</dd> 
<dt> •</dt> 
<dd>s include symbols</dd> 
<dt> •</dt> 
<dd>=<i>file</i><i> set the name of the listing file</i></dd>
</dl>
<p>The various sub-options can be combined into a single -a option list; <i>=file</i> must be the last one in that case.</p>
 <h3>Examples for assembler options passed through the C compiler</h3>
<p>Remember that assembler options can be passed from the C compiler frontend using -Wa (see <b>gcc_minusW</b> above), so in order to include the C source code into the assembler listing in file foo.lss, when compiling foo.c, the following compiler command-line can be used:</p>

<pre>$ avr-gcc -mmcu=atmega8 -c foo.c -o foo.o -Wa,-ahls=foo.lss</pre>
<p>In order to pass an assembler file through the C preprocessor first, and have the assembler generate line number debugging information for it, the following command can be used:</p>

<pre>$ avr-gcc -c -x assembler-with-cpp -o foo.o foo.asm -Wa,--gstabs</pre>
<p>Note that on Unix systems that have case-distinguishing file systems, specifying a file name with the suffix .S (upper-case letter S) will make the compiler automatically assume -x assembler-with-cpp, while using .s would pass the file directly to the assembler (no preprocessing done).</p> <h2>Controlling the linker avr-ld</h2>
<p><b>Note</b></p>
<p>It is highly recommended to use the compiler driver avr-gcc or avr-g++ for linking.</p><ul> <li>The driver knows which options to pass down to the linker. This includes the correct multilib path, support libraries like libc.a, libm.a, libgcc.a and lib<i>mcu</i>.a<i>, as well as options for LTO (link-time optimization) and options for plugins (that call back the compiler to compile LTO byte code), startup code and many more.</i></li> <li>The driver program understands options like -l<i>lib</i><i>, </i>-L<i>path</i><i>, </i>Ttext<i>, </i>Tdata<i>, </i>Tbss<i> and </i>-T <i>script</i><i>, so no </i>-Wl<i> is required for them.</i></li>
</ul> <h3>Selected linker options</h3>
<p>A number of the standard options might be of interest to AVR users.</p>

<dl> 
<dt><b></b>--defsym <i>symbol=expr</i><i> </i></dt> 
 
 
<dd>Define a global symbol <i>symbol</i> using <i>expr</i> as the value.  </dd> 
<dt><b></b>-M<b> </b></dt> 
 
 
<dd>Print a linker map to stdout.  </dd> 
<dt><b></b>-Map <i>mapfile</i><i> </i></dt> 
 
 
<dd>Print a linker map to <i>mapfile</i>.  </dd> 
<dt><b></b>--cref<b> </b></dt> 
 
 
<dd>Output a cross reference table to the map file (in case -Map is also present), or to stdout.  </dd> 
<dt><b></b>--gc-sections<b> </b></dt> 
 
 
<dd>Only keep input sections that are referenced (by other sections or the entry symbol), and that are not marked as KEEP in the linker script. This is used to reduce code size, usually together with compiler option -ffunction-sections so that input section granularity is on function level rather than on the level of compilation units.  </dd> 
<dt><b></b>--section-start <i>sectionname=org</i><i> </i></dt> 
 
 
<dd>Start section <i>sectionname</i> at absolute address <i>org</i>.  </dd> 
<dt><b></b>--relax<b> </b></dt> 
 
 
<dd>Don't use this option directly or per -Wl,--relax. Instead, link with avr-gcc ... -mrelax.  </dd>
</dl> <h3>Passing linker options from the C compiler</h3>
<p>By default, all unknown non-option arguments on the avr-gcc command-line (i. e., all filename arguments that don't have a suffix that is handled by avr-gcc) are passed straight to the linker. Thus, all files ending in .o (object files) and .a (object libraries) are provided to the linker.</p>

<p>System libraries are usually not passed by their explicit filename but rather using the -l option which uses an abbreviated form of the archive filename (see above). AVR-LibC ships system libraries, libc.a, libm.a and lib<i>mcu</i>.a<i>. While the standard library </i>libc.a<i> will always be searched for unresolved references when the linker is started using the C compiler frontend (i. e., there's always at least one implied </i>-lc<i> option), the mathematics library </i>libm.a<i> is only automatically added in GCC v4.7 and above. On older versions, it needs to be explicitly requested using </i>-lm<i>.</i></p>

<p>Conventionally, Makefiles use the make macro LDLIBS to keep track of -l (and possibly -L) options that should only be appended to the C compiler command-line when linking the final binary. In contrast, the macro LDFLAGS is used to store other command-line options to the C compiler that should be passed as options during the linking stage. The difference is that options are placed early on the command-line, while libraries are put at the end since they are to be used to resolve global symbols that are still unresolved at this point.</p>

<p>Specific linker flags can be passed from the C compiler command-line using the -Wl compiler option, see <b>gcc_minusW</b> above. This option requires that there be no spaces in the appended linker option, while some of the linker options above (like -Map or --defsym) would require a space. In these situations, the space can be replaced by an equal sign as well. For example, the following command-line can be used to compile foo.c into an executable, and also produce a link map that contains a cross-reference list in the file foo.map:</p>

<pre>$ avr-gcc -mmcu=atmega8 foo.c -o foo.elf -Wl,-Map,foo.map -Wl,--cref</pre>
<p>Alternatively, a comma as a placeholder will be replaced by a space before passing the option to the linker. So for a device with external SRAM, the following command-line would cause the linker to place the data segment at address 0x2000 in the SRAM:</p>

<pre>$ avr-gcc -mmcu=atmega128 foo.c -o foo.elf -Wl,-Tdata,0x802000</pre>
<p>See the explanation of the <b>data section</b> for why 0x800000 needs to be added to the actual value. Note that the stack will still remain in internal RAM, through the symbol __stack that is provided by the run-time startup code. This is probably a good idea anyway (since internal RAM access is faster), and even required for some early devices that had hardware bugs preventing them from using a stack in external RAM. Note also that the heap for malloc() will still be placed after all the variables in the data section, so in this situation, no stack/heap collision can occur.</p>

<p>In order to relocate the stack from its default location at the top of interns RAM, the value of the symbol __stack can be changed on the linker command-line. As the linker is typically called from the compiler frontend, this can be achieved using a compiler option like</p>

<pre>-Wl,--defsym=__stack=0x8003ff</pre>
<p>The above will make the code use stack space from RAM address 0x3ff downwards. The amount of stack space available then depends on the bottom address of internal RAM for a particular device. It is the responsibility of the application to ensure the stack does not grow out of bounds, as well as to arrange for the stack to not collide with variable allocations made by the compiler (sections .data and .bss).</p>
