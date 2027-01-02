---
title: "h8300-hitachi-coff-as(1)"
name: "h8300-hitachi-coff-as"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-as/"
description: "AS – the portable GNU assembler."
---

<p>AS – the portable GNU assembler.</p> <h2>SYNOPSIS</h2>
<p>as [-a[cdhlns][=file]] [--alternate] [-D] [--defsym sym=val] [-f] [-g] [--gstabs] [--gstabs+] [--gdwarf-2] [--help] [-I dir] [-J] [-K] [-L] [--listing-lhs-width=NUM] [--listing-lhs-width2=NUM] [--listing-rhs-width=NUM] [--listing-cont-lines=NUM] [--keep-locals] [-o objfile] [-R] [--statistics] [-v] [-version] [--version] [-W] [--warn] [--fatal-warnings] [-w] [-x] [-Z] [--target-help] [target-options] [--|files ...]</p><p>Target Alpha options: [-mcpu] [-mdebug | -no-mdebug] [-relax] [-g] [-Gsize] [-F] [-32addr]</p><p>Target ARC options: [-marc[5|6|7|8]] [-EB|-EL]</p><p>Target ARM options: [-mcpu=processor[+extension...]] [-march=architecture[+extension...]] [-mfpu=floating-point-format] [-mfloat-abi=abi] [-meabi=ver] [-mthumb] [-EB|-EL] [-mapcs-32|-mapcs-26|-mapcs-float| -mapcs-reentrant] [-mthumb-interwork] [-k]</p><p>Target CRIS options: [--underscore | --no-underscore] [--pic] [-N] [--emulation=criself | --emulation=crisaout] [--march=v0_v10 | --march=v10 | --march=v32 | --march=common_v10_v32]</p><p>Target D10V options: [-O]</p><p>Target D30V options: [-O|-n|-N]</p><p>Target i386 options: [--32|--64] [-n]</p><p>Target i960 options: [-ACA|-ACA_A|-ACB|-ACC|-AKA|-AKB| -AKC|-AMC] [-b] [-no-relax]</p><p>Target IA-64 options: [-mconstant-gp|-mauto-pic] [-milp32|-milp64|-mlp64|-mp64] [-mle|mbe] [-munwind-check=warning|-munwind-check=error] [-mhint.b=ok|-mhint.b=warning|-mhint.b=error] [-x|-xexplicit] [-xauto] [-xdebug]</p><p>Target IP2K options: [-mip2022|-mip2022ext]</p><p>Target M32R options: [--m32rx|--[no-]warn-explicit-parallel-conflicts| --W[n]p]</p><p>Target M680X0 options: [-l] [-m68000|-m68010|-m68020|...]</p><p>Target M68HC11 options: [-m68hc11|-m68hc12|-m68hcs12] [-mshort|-mlong] [-mshort-double|-mlong-double] [--force-long-branchs] [--short-branchs] [--strict-direct-mode] [--print-insn-syntax] [--print-opcodes] [--generate-example]</p><p>Target MCORE options: [-jsri2bsr] [-sifilter] [-relax] [-mcpu=[210|340]]</p><p>Target MIPS options: [-nocpp] [-EL] [-EB] [-O[optimization level]] [-g[debug level]] [-G num] [-KPIC] [-call_shared] [-non_shared] [-xgot] [-mabi=ABI] [-32] [-n32] [-64] [-mfp32] [-mgp32] [-march=CPU] [-mtune=CPU] [-mips1] [-mips2] [-mips3] [-mips4] [-mips5] [-mips32] [-mips32r2] [-mips64] [-mips64r2] [-construct-floats] [-no-construct-floats] [-trap] [-no-break] [-break] [-no-trap] [-mfix7000] [-mno-fix7000] [-mips16] [-no-mips16] [-mips3d] [-no-mips3d] [-mdmx] [-no-mdmx] [-mdebug] [-no-mdebug] [-mpdr] [-mno-pdr]</p><p>Target MMIX options: [--fixed-special-register-names] [--globalize-symbols] [--gnu-syntax] [--relax] [--no-predefined-symbols] [--no-expand] [--no-merge-gregs] [-x] [--linker-allocated-gregs]</p><p>Target PDP11 options: [-mpic|-mno-pic] [-mall] [-mno-extensions] [-mextension|-mno-extension] [-mcpu] [-mmachine]</p><p>Target picoJava options: [-mb|-me]</p><p>Target PowerPC options: [-mpwrx|-mpwr2|-mpwr|-m601|-mppc|-mppc32|-m603|-m604| -m403|-m405|-mppc64|-m620|-mppc64bridge|-mbooke| -mbooke32|-mbooke64] [-mcom|-many|-maltivec] [-memb] [-mregnames|-mno-regnames] [-mrelocatable|-mrelocatable-lib] [-mlittle|-mlittle-endian|-mbig|-mbig-endian] [-msolaris|-mno-solaris]</p><p>Target SPARC options: [-Av6|-Av7|-Av8|-Asparclet|-Asparclite -Av8plus|-Av8plusa|-Av9|-Av9a] [-xarch=v8plus|-xarch=v8plusa] [-bump] [-32|-64]</p><p>Target TIC54X options: [-mcpu=54[123589]|-mcpu=54[56]lp] [-mfar-mode|-mf] [-merrors-to-file &lt;filename&gt;|-me &lt;filename&gt;]</p><p>Target Xtensa options: [--[no-]text-section-literals] [--[no-]absolute-literals] [--[no-]target-align] [--[no-]longcalls] [--[no-]transform] [--rename-section oldname=newname]</p><h2>DESCRIPTION</h2>
<p>GNU <b>as</b> is really a family of assemblers. If you use (or have used) the GNU assembler on one architecture, you should find a fairly similar environment when you use it on another architecture. Each version has much in common with the others, including object file formats, most assembler directives (often called <i>pseudo-ops</i>) and assembler syntax.</p>
<p><b>as</b> is primarily intended to assemble the output of the GNU C compiler &quot;gcc&quot; for use by the linker &quot;ld&quot;. Nevertheless, we've tried to make <b>as</b> assemble correctly everything that other assemblers for the same machine would assemble. Any exceptions are documented explicitly. This doesn't mean <b>as</b> always uses the same syntax as another assembler for the same architecture; for example, we know of several incompatible versions of 680x0 assembly language syntax.</p>
<p>Each time you run <b>as</b> it assembles exactly one source program. The source program is made up of one or more files. (The standard input is also a file.)</p>
<p>You give <b>as</b> a command line that has zero or more input file names. The input files are read (from left file name to right). A command line argument (in any position) that has no special meaning is taken to be an input file name.</p>
<p>If you give <b>as</b> no file names it attempts to read one input file from the <b>as</b> standard input, which is normally your terminal. You may have to type <b>ctl-D</b> to tell <b>as</b> there is no more program to assemble.</p>
<p>Use <b>--</b> if you need to explicitly name the standard input file in your command line.</p>
<p>If the source is empty, <b>as</b> produces a small, empty object file.</p>
<p><b>as</b> may write warnings and error messages to the standard error file (usually your terminal). This should not happen when a compiler runs <b>as</b> automatically. Warnings report an assumption made so that <b>as</b> could keep assembling a flawed program; errors report a grave problem that stops the assembly.</p>
<p>If you are invoking <b>as</b> via the GNU C compiler, you can use the <b>-Wa</b> option to pass arguments through to the assembler. The assembler arguments must be separated from each other (and the <b>-Wa</b>) by commas. For example:</p>

<pre>        gcc -c -g -O -Wa,-alh,-L file.c
</pre>
<p>This passes two options to the assembler: <b>-alh</b> (emit a listing to standard output with high-level and assembly source) and <b>-L</b> (retain local symbols in the symbol table).</p>
<p>Usually you do not need to use this <b>-Wa</b> mechanism, since many compiler command-line options are automatically passed to the assembler by the compiler. (You can call the GNU compiler driver with the <b>-v</b> option to see precisely what options it passes to each compilation pass, including the assembler.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a[cdhlmns]</b></dt> 
<dd>Turn on listings, in any of a variety of ways:</dd>
</dl> <dl> 
<dt><b>-ac</b></dt> 
<dd>omit false conditionals</dd> 
<dt><b>-ad</b></dt> 
<dd>omit debugging directives</dd> 
<dt><b>-ah</b></dt> 
<dd>include high-level source</dd> 
<dt><b>-al</b></dt> 
<dd>include assembly</dd> 
<dt><b>-am</b></dt> 
<dd>include macro expansions</dd> 
<dt><b>-an</b></dt> 
<dd>omit forms processing</dd> 
<dt><b>-as</b></dt> 
<dd>include symbols</dd> 
<dt><b>=file</b></dt> 
<dd>set the name of the listing file</dd>
</dl> <p>You may combine these options; for example, use <b>-aln</b> for assembly listing without forms processing. The <b>=file</b> option, if used, must be the last one. By itself, <b>-a</b> defaults to <b>-ahls</b>.</p> <dl> 
<dt><b>--alternate</b></dt> 
<dd>Begin in alternate macro mode, see @ref{Altmacro,,&quot;.altmacro&quot;}.</dd> 
<dt><b>-D</b></dt> 
<dd>Ignored. This option is accepted for script compatibility with calls to other assemblers.</dd> 
<dt><b>--defsym</b> <i>sym</i><b>=</b><i>value</i></dt> 
<dd>Define the symbol <i>sym</i> to be <i>value</i> before assembling the input file. <i>value</i> must be an integer constant. As in C, a leading <b>0x</b> indicates a hexadecimal value, and a leading <b>0</b> indicates an octal value.</dd> 
<dt><b>-f</b></dt> 
<dd>``fast''---skip whitespace and comment preprocessing (assume source is compiler output).</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--gen-debug</b></dt> 
<dd>Generate debugging information for each assembler source line using whichever debug format is preferred by the target. This currently means either STABS, ECOFF or DWARF2.</dd> 
<dt><b>--gstabs</b></dt> 
<dd>Generate stabs debugging information for each assembler line. This may help debugging assembler code, if the debugger can handle it.</dd> 
<dt><b>--gstabs+</b></dt> 
<dd>Generate stabs debugging information for each assembler line, with GNU extensions that probably only gdb can handle, and that could make other debuggers crash or refuse to read your program. This may help debugging assembler code. Currently the only GNU extension is the location of the current working directory at assembling time.</dd> 
<dt><b>--gdwarf-2</b></dt> 
<dd>Generate DWARF2 debugging information for each assembler line. This may help debugging assembler code, if the debugger can handle it. Note---this option is only supported by some targets, not all of them.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the command line options and exit.</dd> 
<dt><b>--target-help</b></dt> 
<dd>Print a summary of all target specific options and exit.</dd> 
<dt><b>-I</b> <i>dir</i></dt> 
<dd>Add directory <i>dir</i> to the search list for &quot;.include&quot; directives.</dd> 
<dt><b>-J</b></dt> 
<dd>Don't warn about signed overflow.</dd> 
<dt><b>-K</b></dt> 
<dd>Issue warnings when difference tables altered for long displacements.</dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--keep-locals</b></dt> 
<dd>Keep (in the symbol table) local symbols. On traditional a.out systems these start with <b>L</b>, but different systems have different local label prefixes.</dd> 
<dt><b>--listing-lhs-width=</b><i>number</i></dt> 
<dd>Set the maximum width, in words, of the output data column for an assembler listing to <i>number</i>.</dd> 
<dt><b>--listing-lhs-width2=</b><i>number</i></dt> 
<dd>Set the maximum width, in words, of the output data column for continuation lines in an assembler listing to <i>number</i>.</dd> 
<dt><b>--listing-rhs-width=</b><i>number</i></dt> 
<dd>Set the maximum width of an input source line, as displayed in a listing, to <i>number</i> bytes.</dd> 
<dt><b>--listing-cont-lines=</b><i>number</i></dt> 
<dd>Set the maximum number of lines printed in a listing for a single line of input to <i>number</i> + 1.</dd> 
<dt><b>-o</b> <i>objfile</i></dt> 
<dd>Name the object-file output from <b>as</b> <i>objfile</i>.</dd> 
<dt><b>-R</b></dt> 
<dd>Fold the data section into the text section.</dd> 
<dt><b>--statistics</b></dt> 
<dd>Print the maximum space (in bytes) and total time (in seconds) used by assembly.</dd> 
<dt><b>--strip-local-absolute</b></dt> 
<dd>Remove local absolute symbols from the outgoing symbol table.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>-version</b></dt> 
<dd>Print the <b>as</b> version.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the <b>as</b> version and exit.</dd> 
<dt><b>-W</b></dt> 
 
<dt><b>--no-warn</b></dt> 
<dd>Suppress warning messages.</dd> 
<dt><b>--fatal-warnings</b></dt> 
<dd>Treat warnings as errors.</dd> 
<dt><b>--warn</b></dt> 
<dd>Don't suppress warning messages or treat them as errors.</dd> 
<dt><b>-w</b></dt> 
<dd>Ignored.</dd> 
<dt><b>-x</b></dt> 
<dd>Ignored.</dd> 
<dt><b>-Z</b></dt> 
<dd>Generate an object file even after errors.</dd> 
<dt><b>-- |</b> <i>files</i> <b>...</b></dt> 
<dd>Standard input, or source files to assemble.</dd>
</dl>
<p>The following options are available when as is configured for an ARC processor.</p>
<dl> 
<dt><b>-marc[5|6|7|8]</b></dt> 
<dd>This option selects the core processor variant.</dd> 
<dt><b>-EB | -EL</b></dt> 
<dd>Select either big-endian (-EB) or little-endian (-EL) output.</dd>
</dl>
<p>The following options are available when as is configured for the ARM processor family.</p>
<dl> 
<dt><b>-mcpu=</b><i>processor</i><b>[+</b><i>extension</i><b>...]</b></dt> 
<dd>Specify which ARM processor variant is the target.</dd> 
<dt><b>-march=</b><i>architecture</i><b>[+</b><i>extension</i><b>...]</b></dt> 
<dd>Specify which ARM architecture variant is used by the target.</dd> 
<dt><b>-mfpu=</b><i>floating-point-format</i></dt> 
<dd>Select which Floating Point architecture is the target.</dd> 
<dt><b>-mfloat-abi=</b><i>abi</i></dt> 
<dd>Select which floating point ABI is in use.</dd> 
<dt><b>-mthumb</b></dt> 
<dd>Enable Thumb only instruction decoding.</dd> 
<dt><b>-mapcs-32 | -mapcs-26 | -mapcs-float | -mapcs-reentrant</b></dt> 
<dd>Select which procedure calling convention is in use.</dd> 
<dt><b>-EB | -EL</b></dt> 
<dd>Select either big-endian (-EB) or little-endian (-EL) output.</dd> 
<dt><b>-mthumb-interwork</b></dt> 
<dd>Specify that the code has been generated with interworking between Thumb and ARM code in mind.</dd> 
<dt><b>-k</b></dt> 
<dd>Specify that PIC code has been generated.</dd>
</dl>
<p>See the info pages for documentation of the CRIS-specific options.</p>
<p>The following options are available when as is configured for a D10V processor.</p>
<dl> 
<dt><b>-O</b></dt> 
<dd>Optimize output by parallelizing instructions.</dd>
</dl>
<p>The following options are available when as is configured for a D30V processor.</p>
<dl> 
<dt><b>-O</b></dt> 
<dd>Optimize output by parallelizing instructions.</dd> 
<dt><b>-n</b></dt> 
<dd>Warn when nops are generated.</dd> 
<dt><b>-N</b></dt> 
<dd>Warn when a nop after a 32-bit multiply instruction is generated.</dd>
</dl>
<p>The following options are available when as is configured for the Intel 80960 processor.</p>
<dl> 
<dt><b>-ACA | -ACA_A | -ACB | -ACC | -AKA | -AKB | -AKC | -AMC</b></dt> 
<dd>Specify which variant of the 960 architecture is the target.</dd> 
<dt><b>-b</b></dt> 
<dd>Add code to collect statistics about branches taken.</dd> 
<dt><b>-no-relax</b></dt> 
<dd>Do not alter compare-and-branch instructions for long displacements; error if necessary.</dd>
</dl>
<p>The following options are available when as is configured for the Ubicom IP2K series.</p>
<dl> 
<dt><b>-mip2022ext</b></dt> 
<dd>Specifies that the extended IP2022 instructions are allowed.</dd> 
<dt><b>-mip2022</b></dt> 
<dd>Restores the default behaviour, which restricts the permitted instructions to just the basic IP2022 ones.</dd>
</dl>
<p>The following options are available when as is configured for the Renesas M32R (formerly Mitsubishi M32R) series.</p>
<dl> 
<dt><b>--m32rx</b></dt> 
<dd>Specify which processor in the M32R family is the target. The default is normally the M32R, but this option changes it to the M32RX.</dd> 
<dt><b>--warn-explicit-parallel-conflicts or --Wp</b></dt> 
<dd>Produce warning messages when questionable parallel constructs are encountered.</dd> 
<dt><b>--no-warn-explicit-parallel-conflicts or --Wnp</b></dt> 
<dd>Do not produce warning messages when questionable parallel constructs are encountered.</dd>
</dl>
<p>The following options are available when as is configured for the Motorola 68000 series.</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Shorten references to undefined symbols, to one word instead of two.</dd> 
<dt><b>-m68000 | -m68008 | -m68010 | -m68020 | -m68030</b></dt> 
 
<dt><b>| -m68040 | -m68060 | -m68302 | -m68331 | -m68332</b></dt> 
 
<dt><b>| -m68333 | -m68340 | -mcpu32 | -m5200</b></dt> 
<dd>Specify what processor in the 68000 family is the target. The default is normally the 68020, but this can be changed at configuration time.</dd> 
<dt><b>-m68881 | -m68882 | -mno-68881 | -mno-68882</b></dt> 
<dd>The target machine does (or does not) have a floating-point coprocessor. The default is to assume a coprocessor for 68020, 68030, and cpu32. Although the basic 68000 is not compatible with the 68881, a combination of the two can be specified, since it's possible to do emulation of the coprocessor instructions with the main processor.</dd> 
<dt><b>-m68851 | -mno-68851</b></dt> 
<dd>The target machine does (or does not) have a memory-management unit coprocessor. The default is to assume an MMU for 68020 and up.</dd>
</dl>
<p>For details about the PDP-11 machine dependent features options, see @ref{PDP-11-Options}.</p>
<dl> 
<dt><b>-mpic | -mno-pic</b></dt> 
<dd>Generate position-independent (or position-dependent) code. The default is <b>-mpic</b>.</dd> 
<dt><b>-mall</b></dt> 
 
<dt><b>-mall-extensions</b></dt> 
<dd>Enable all instruction set extensions. This is the default.</dd> 
<dt><b>-mno-extensions</b></dt> 
<dd>Disable all instruction set extensions.</dd> 
<dt><b>-m</b><i>extension</i> <b>| -mno-</b><i>extension</i></dt> 
<dd>Enable (or disable) a particular instruction set extension.</dd> 
<dt><b>-m</b><i>cpu</i></dt> 
<dd>Enable the instruction set extensions supported by a particular CPU, and disable all other extensions.</dd> 
<dt><b>-m</b><i>machine</i></dt> 
<dd>Enable the instruction set extensions supported by a particular machine model, and disable all other extensions.</dd>
</dl>
<p>The following options are available when as is configured for a picoJava processor.</p>
<dl> 
<dt><b>-mb</b></dt> 
<dd>Generate ``big endian'' format output.</dd> 
<dt><b>-ml</b></dt> 
<dd>Generate ``little endian'' format output.</dd>
</dl>
<p>The following options are available when as is configured for the Motorola 68HC11 or 68HC12 series.</p>
<dl> 
<dt><b>-m68hc11 | -m68hc12 | -m68hcs12</b></dt> 
<dd>Specify what processor is the target. The default is defined by the configuration option when building the assembler.</dd> 
<dt><b>-mshort</b></dt> 
<dd>Specify to use the 16-bit integer ABI.</dd> 
<dt><b>-mlong</b></dt> 
<dd>Specify to use the 32-bit integer ABI.</dd> 
<dt><b>-mshort-double</b></dt> 
<dd>Specify to use the 32-bit double ABI.</dd> 
<dt><b>-mlong-double</b></dt> 
<dd>Specify to use the 64-bit double ABI.</dd> 
<dt><b>--force-long-branchs</b></dt> 
<dd>Relative branches are turned into absolute ones. This concerns conditional branches, unconditional branches and branches to a sub routine.</dd> 
<dt><b>-S | --short-branchs</b></dt> 
<dd>Do not turn relative branchs into absolute ones when the offset is out of range.</dd> 
<dt><b>--strict-direct-mode</b></dt> 
<dd>Do not turn the direct addressing mode into extended addressing mode when the instruction does not support direct addressing mode.</dd> 
<dt><b>--print-insn-syntax</b></dt> 
<dd>Print the syntax of instruction in case of error.</dd> 
<dt><b>--print-opcodes</b></dt> 
<dd>print the list of instructions with syntax and then exit.</dd> 
<dt><b>--generate-example</b></dt> 
<dd>print an example of instruction for each possible instruction and then exit. This option is only useful for testing <b>as</b>.</dd>
</dl>
<p>The following options are available when <b>as</b> is configured for the SPARC architecture:</p>
<dl> 
<dt><b>-Av6 | -Av7 | -Av8 | -Asparclet | -Asparclite</b></dt> 
 
<dt><b>-Av8plus | -Av8plusa | -Av9 | -Av9a</b></dt> 
<dd>Explicitly select a variant of the SPARC architecture. <p><b>-Av8plus</b> and <b>-Av8plusa</b> select a 32 bit environment. <b>-Av9</b> and <b>-Av9a</b> select a 64 bit environment.</p> <p><b>-Av8plusa</b> and <b>-Av9a</b> enable the SPARC V9 instruction set with UltraSPARC extensions.</p> </dd> 
<dt><b>-xarch=v8plus | -xarch=v8plusa</b></dt> 
<dd>For compatibility with the Solaris v9 assembler. These options are equivalent to -Av8plus and -Av8plusa, respectively.</dd> 
<dt><b>-bump</b></dt> 
<dd>Warn when the assembler switches to another architecture.</dd>
</dl>
<p>The following options are available when as is configured for the 'c54x architecture.</p>
<dl> 
<dt><b>-mfar-mode</b></dt> 
<dd>Enable extended addressing mode. All addresses and relocations will assume extended addressing (usually 23 bits).</dd> 
<dt><b>-mcpu=</b><i>CPU_VERSION</i></dt> 
<dd>Sets the CPU version being compiled for.</dd> 
<dt><b>-merrors-to-file</b> <i>FILENAME</i></dt> 
<dd>Redirect error output to a file, for broken systems which don't support such behaviour in the shell.</dd>
</dl>
<p>The following options are available when as is configured for a MIPS processor.</p>
<dl> 
<dt><b>-G</b> <i>num</i></dt> 
<dd>This option sets the largest size of an object that can be referenced implicitly with the &quot;gp&quot; register. It is only accepted for targets that use ECOFF format, such as a DECstation running Ultrix. The default value is 8.</dd> 
<dt><b>-EB</b></dt> 
<dd>Generate ``big endian'' format output.</dd> 
<dt><b>-EL</b></dt> 
<dd>Generate ``little endian'' format output.</dd> 
<dt><b>-mips1</b></dt> 
 
<dt><b>-mips2</b></dt> 
 
<dt><b>-mips3</b></dt> 
 
<dt><b>-mips4</b></dt> 
 
<dt><b>-mips5</b></dt> 
 
<dt><b>-mips32</b></dt> 
 
<dt><b>-mips32r2</b></dt> 
 
<dt><b>-mips64</b></dt> 
 
<dt><b>-mips64r2</b></dt> 
<dd>Generate code for a particular MIPS Instruction Set Architecture level. <b>-mips1</b> is an alias for <b>-march=r3000</b>, <b>-mips2</b> is an alias for <b>-march=r6000</b>, <b>-mips3</b> is an alias for <b>-march=r4000</b> and <b>-mips4</b> is an alias for <b>-march=r8000</b>. <b>-mips5</b>, <b>-mips32</b>, <b>-mips32r2</b>, <b>-mips64</b>, and <b>-mips64r2</b> correspond to generic <b>MIPS V</b>, <b>MIPS32</b>, <b>MIPS32 Release 2</b>, <b>MIPS64</b>, and <b>MIPS64 Release 2</b> ISA processors, respectively.</dd> 
<dt><b>-march=</b><i>CPU</i></dt> 
<dd>Generate code for a particular MIPS cpu.</dd> 
<dt><b>-mtune=</b><i>cpu</i></dt> 
<dd>Schedule and tune for a particular MIPS cpu.</dd> 
<dt><b>-mfix7000</b></dt> 
 
<dt><b>-mno-fix7000</b></dt> 
<dd>Cause nops to be inserted if the read of the destination register of an mfhi or mflo instruction occurs in the following two instructions.</dd> 
<dt><b>-mdebug</b></dt> 
 
<dt><b>-no-mdebug</b></dt> 
<dd>Cause stabs-style debugging output to go into an ECOFF-style .mdebug section instead of the standard ELF .stabs sections.</dd> 
<dt><b>-mpdr</b></dt> 
 
<dt><b>-mno-pdr</b></dt> 
<dd>Control generation of &quot;.pdr&quot; sections.</dd> 
<dt><b>-mgp32</b></dt> 
 
<dt><b>-mfp32</b></dt> 
<dd>The register sizes are normally inferred from the ISA and ABI, but these flags force a certain group of registers to be treated as 32 bits wide at all times. <b>-mgp32</b> controls the size of general-purpose registers and <b>-mfp32</b> controls the size of floating-point registers.</dd> 
<dt><b>-mips16</b></dt> 
 
<dt><b>-no-mips16</b></dt> 
<dd>Generate code for the MIPS 16 processor. This is equivalent to putting &quot;.set mips16&quot; at the start of the assembly file. <b>-no-mips16</b> turns off this option.</dd> 
<dt><b>-mips3d</b></dt> 
 
<dt><b>-no-mips3d</b></dt> 
<dd>Generate code for the MIPS-3D Application Specific Extension. This tells the assembler to accept MIPS-3D instructions. <b>-no-mips3d</b> turns off this option.</dd> 
<dt><b>-mdmx</b></dt> 
 
<dt><b>-no-mdmx</b></dt> 
<dd>Generate code for the MDMX Application Specific Extension. This tells the assembler to accept MDMX instructions. <b>-no-mdmx</b> turns off this option.</dd> 
<dt><b>--construct-floats</b></dt> 
 
<dt><b>--no-construct-floats</b></dt> 
<dd>The <b>--no-construct-floats</b> option disables the construction of double width floating point constants by loading the two halves of the value into the two single width floating point registers that make up the double width register. By default <b>--construct-floats</b> is selected, allowing construction of these floating point constants.</dd> 
<dt><b>--emulation=</b><i>name</i></dt> 
<dd>This option causes <b>as</b> to emulate <b>as</b> configured for some other target, in all respects, including output format (choosing between ELF and ECOFF only), handling of pseudo-opcodes which may generate debugging information or store symbol table information, and default endianness. The available configuration names are: <b>mipsecoff</b>, <b>mipself</b>, <b>mipslecoff</b>, <b>mipsbecoff</b>, <b>mipslelf</b>, <b>mipsbelf</b>. The first two do not alter the default endianness from that of the primary target for which the assembler was configured; the others change the default to little- or big-endian as indicated by the <b>b</b> or <b>l</b> in the name. Using <b>-EB</b> or <b>-EL</b> will override the endianness selection in any case. <p>This option is currently supported only when the primary target <b>as</b> is configured for is a MIPS ELF or ECOFF target. Furthermore, the primary target or others specified with <b>--enable-targets=...</b> at configuration time must include support for the other format, if both are to be available. For example, the Irix 5 configuration includes support for both.</p> <p>Eventually, this option will support more configurations, with more fine-grained control over the assembler's behavior, and will be supported for more processors.</p> </dd> 
<dt><b>-nocpp</b></dt> 
<dd><b>as</b> ignores this option. It is accepted for compatibility with the native tools.</dd> 
<dt><b>--trap</b></dt> 
 
<dt><b>--no-trap</b></dt> 
 
<dt><b>--break</b></dt> 
 
<dt><b>--no-break</b></dt> 
<dd>Control how to deal with multiplication overflow and division by zero. <b>--trap</b> or <b>--no-break</b> (which are synonyms) take a trap exception (and only work for Instruction Set Architecture level 2 and higher); <b>--break</b> or <b>--no-trap</b> (also synonyms, and the default) take a break exception.</dd> 
<dt><b>-n</b></dt> 
<dd>When this option is used, <b>as</b> will issue a warning every time it generates a nop instruction from a macro.</dd>
</dl>
<p>The following options are available when as is configured for an MCore processor.</p>
<dl> 
<dt><b>-jsri2bsr</b></dt> 
 
<dt><b>-nojsri2bsr</b></dt> 
<dd>Enable or disable the JSRI to BSR transformation. By default this is enabled. The command line option <b>-nojsri2bsr</b> can be used to disable it.</dd> 
<dt><b>-sifilter</b></dt> 
 
<dt><b>-nosifilter</b></dt> 
<dd>Enable or disable the silicon filter behaviour. By default this is disabled. The default can be overridden by the <b>-sifilter</b> command line option.</dd> 
<dt><b>-relax</b></dt> 
<dd>Alter jump instructions for long displacements.</dd> 
<dt><b>-mcpu=[210|340]</b></dt> 
<dd>Select the cpu type on the target hardware. This controls which instructions can be assembled.</dd> 
<dt><b>-EB</b></dt> 
<dd>Assemble for a big endian target.</dd> 
<dt><b>-EL</b></dt> 
<dd>Assemble for a little endian target.</dd>
</dl>
<p>See the info pages for documentation of the MMIX-specific options.</p>
<p>The following options are available when as is configured for an Xtensa processor.</p>
<dl> 
<dt><b>--text-section-literals | --no-text-section-literals</b></dt> 
<dd>With <b>--text-section-literals</b>, literal pools are interspersed in the text section. The default is <b>--no-text-section-literals</b>, which places literals in a separate section in the output file. These options only affect literals referenced via PC-relative &quot;L32R&quot; instructions; literals for absolute mode &quot;L32R&quot; instructions are handled separately.</dd> 
<dt><b>--absolute-literals | --no-absolute-literals</b></dt> 
<dd>Indicate to the assembler whether &quot;L32R&quot; instructions use absolute or PC-relative addressing. The default is to assume absolute addressing if the Xtensa processor includes the absolute &quot;L32R&quot; addressing option. Otherwise, only the PC-relative &quot;L32R&quot; mode can be used.</dd> 
<dt><b>--target-align | --no-target-align</b></dt> 
<dd>Enable or disable automatic alignment to reduce branch penalties at the expense of some code density. The default is <b>--target-align</b>.</dd> 
<dt><b>--longcalls | --no-longcalls</b></dt> 
<dd>Enable or disable transformation of call instructions to allow calls across a greater range of addresses. The default is <b>--no-longcalls</b>.</dd> 
<dt><b>--transform | --no-transform</b></dt> 
<dd>Enable or disable all assembler transformations of Xtensa instructions. The default is <b>--transform</b>; <b>--no-transform</b> should be used only in the rare cases when the instructions must be exactly as specified in the assembly source.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), and the Info entries for <i>binutils</i> and <i>ld</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1991, 92, 93, 94, 95, 96, 97, 98, 99, 2000, 2001, 2002 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
