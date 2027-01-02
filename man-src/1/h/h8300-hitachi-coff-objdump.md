---
title: "h8300-hitachi-coff-objdump(1)"
name: "h8300-hitachi-coff-objdump"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-objdump/"
description: "objdump – display information from object files."
---

<p>objdump – display information from object files.</p> <h2>SYNOPSIS</h2>
<pre><code>objdump [-a⎪--archive-headers]
[-b bfdname⎪--target=bfdname]
[-C⎪--demangle[=style] ]
[-d⎪--disassemble]
[-D⎪--disassemble-all]
[-z⎪--disassemble-zeroes]
[-EB⎪-EL⎪--endian={big ⎪ little }]
[-f⎪--file-headers]
[--file-start-context]
[-g⎪--debugging]
[-e⎪--debugging-tags]
[-h⎪--section-headers⎪--headers]
[-i⎪--info]
[-j section⎪--section=section]
[-l⎪--line-numbers]
[-S⎪--source]
[-m machine⎪--architecture=machine]
[-M options⎪--disassembler-options=options]
[-p⎪--private-headers]
[-r⎪--reloc]
[-R⎪--dynamic-reloc]
[-s⎪--full-contents]
[-G⎪--stabs]
[-t⎪--syms]
[-T⎪--dynamic-syms]
[-x⎪--all-headers]
[-w⎪--wide]
[--start-address=address]
[--stop-address=address]
[--prefix-addresses]
[--[no-]show-raw-insn]
[--adjust-vma=offset]
[--special-syms]
[-V⎪--version]
[-H⎪--help]
objfile...</code></pre><h2>DESCRIPTION</h2>
<p><b>objdump</b> displays information about one or more object files. The options control what particular information to display. This information is mostly useful to programmers who are working on the compilation tools, as opposed to programmers who just want their program to compile and work.</p>
<p><i>objfile</i>... are the object files to be examined. When you specify archives, <b>objdump</b> shows information on each of the member object files.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one option from the list <b>-a,-d,-D,-e,-f,-g,-G,-h,-H,-p,-r,-R,-s,-S,-t,-T,-V,-x</b> must be given.</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--archive-header</b></dt> 
<dd>If any of the <i>objfile</i> files are archives, display the archive header information (in a format similar to <b>ls -l</b>). Besides the information you could list with <b>ar tv</b>, <b>objdump -a</b> shows the object file format of each archive member.</dd> 
<dt><b>--adjust-vma=</b><i>offset</i></dt> 
<dd>When dumping information, first add <i>offset</i> to all the section addresses. This is useful if the section addresses do not correspond to the symbol table, which can happen when putting sections at particular addresses when using a format which can not represent section addresses, such as a.out.</dd> 
<dt><b>-b</b> <i>bfdname</i></dt> 
 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify that the object-code format for the object files is <i>bfdname</i>. This option may not be necessary; <i>objdump</i> can automatically recognize many formats. <p>For example,</p>  <pre>        objdump -b oasys -m vax -h fu.o
    </pre> <p>displays summary information from the section headers (<b>-h</b>) of <i>fu.o</i>, which is explicitly identified (<b>-m</b>) as a VAX object file in the format produced by Oasys compilers. You can list the formats available with the <b>-i</b> option.</p> </dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--demangle[=</b><i>style</i><b>]</b></dt> 
<dd>Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--debugging</b></dt> 
<dd>Display debugging information. This attempts to parse debugging information stored in the file and print it out using a C like syntax. Only certain types of debugging information have been implemented. Some other types are supported by <b>readelf -w</b>.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--debugging-tags</b></dt> 
<dd>Like <b>-g</b>, but the information is generated in a format compatible with ctags tool.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--disassemble</b></dt> 
<dd>Display the assembler mnemonics for the machine instructions from <i>objfile</i>. This option only disassembles those sections which are expected to contain instructions.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--disassemble-all</b></dt> 
<dd>Like <b>-d</b>, but disassemble the contents of all sections, not just those expected to contain instructions.</dd> 
<dt><b>--prefix-addresses</b></dt> 
<dd>When disassembling, print the complete address on each line. This is the older disassembly format.</dd> 
<dt><b>-EB</b></dt> 
 
<dt><b>-EL</b></dt> 
 
<dt><b>--endian={big⎪little}</b></dt> 
<dd>Specify the endianness of the object files. This only affects disassembly. This can be useful when disassembling a file format which does not describe endianness information, such as S-records.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--file-headers</b></dt> 
<dd>Display summary information from the overall header of each of the <i>objfile</i> files.</dd> 
<dt><b>--file-start-context</b></dt> 
<dd>Specify that when displaying interlisted source code/disassembly (assumes <b>-S</b>) from a file that has not yet been displayed, extend the context to the start of the file.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--section-headers</b></dt> 
 
<dt><b>--headers</b></dt> 
<dd>Display summary information from the section headers of the object file. <p>File segments may be relocated to nonstandard addresses, for example by using the <b>-Ttext</b>, <b>-Tdata</b>, or <b>-Tbss</b> options to <b>ld</b>. However, some object file formats, such as a.out, do not store the starting address of the file segments. In those situations, although <b>ld</b> relocates the sections correctly, using <b>objdump</b> <b>-h</b> to list the file section headers cannot show the correct addresses. Instead, it shows the usual addresses, which are implicit for the target.</p> </dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Print a summary of the options to <b>objdump</b> and exit.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--info</b></dt> 
<dd>Display a list showing all architectures and object formats available for specification with <b>-b</b> or <b>-m</b>.</dd> 
<dt><b>-j</b> <i>name</i></dt> 
 
<dt><b>--section=</b><i>name</i></dt> 
<dd>Display information only for section <i>name</i>.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--line-numbers</b></dt> 
<dd>Label the display (using debugging information) with the filename and source line numbers corresponding to the object code or relocs shown. Only useful with <b>-d</b>, <b>-D</b>, or <b>-r</b>.</dd> 
<dt><b>-m</b> <i>machine</i></dt> 
 
<dt><b>--architecture=</b><i>machine</i></dt> 
<dd>Specify the architecture to use when disassembling object files. This can be useful when disassembling object files which do not describe architecture information, such as S-records. You can list the available architectures with the <b>-i</b> option.</dd> 
<dt><b>-M</b> <i>options</i></dt> 
 
<dt><b>--disassembler-options=</b><i>options</i></dt> 
<dd>Pass target specific information to the disassembler. Only supported on some targets. If it is necessary to specify more than one disassembler option then multiple <b>-M</b> options can be used or can be placed together into a comma separated list. <p>If the target is an ARM architecture then this switch can be used to select which register name set is used during disassembler. Specifying <b>-M reg-name-std</b> (the default) will select the register names as used in ARM's instruction set documentation, but with register 13 called 'sp', register 14 called 'lr' and register 15 called 'pc'. Specifying <b>-M reg-names-apcs</b> will select the name set used by the ARM Procedure Call Standard, whilst specifying <b>-M reg-names-raw</b> will just use <b>r</b> followed by the register number.</p> <p>There are also two variants on the APCS register naming scheme enabled by <b>-M reg-names-atpcs</b> and <b>-M reg-names-special-atpcs</b> which use the ARM/Thumb Procedure Call Standard naming conventions. (Either with the normal register names or the special register names).</p> <p>This option can also be used for ARM architectures to force the disassembler to interpret all instructions as Thumb instructions by using the switch <b>--disassembler-options=force-thumb</b>. This can be useful when attempting to disassemble thumb code produced by other compilers.</p> <p>For the x86, some of the options duplicate functions of the <b>-m</b> switch, but allow finer grained control. Multiple selections from the following may be specified as a comma separated string. <b>x86-64</b>, <b>i386</b> and <b>i8086</b> select disassembly for the given architecture. <b>intel</b> and <b>att</b> select between intel syntax mode and AT&amp;T syntax mode. <b>addr32</b>, <b>addr16</b>, <b>data32</b> and <b>data16</b> specify the default address size and operand size. These four options will be overridden if <b>x86-64</b>, <b>i386</b> or <b>i8086</b> appear later in the option string. Lastly, <b>suffix</b>, when in AT&amp;T mode, instructs the disassembler to print a mnemonic suffix even when the suffix could be inferred by the operands.</p> <p>For PPC, <b>booke</b>, <b>booke32</b> and <b>booke64</b> select disassembly of BookE instructions. <b>32</b> and <b>64</b> select PowerPC and PowerPC64 disassembly, respectively.</p> <p>For MIPS, this option controls the printing of instruction mneumonic names and register names in disassembled instructions. Multiple selections from the following may be specified as a comma separated string, and invalid options are ignored:</p> </dd>
</dl> <dl> 
<dt>&quot;no-aliases&quot;</dt> 
<dd>Print the 'raw' instruction mneumonic instead of some pseudo instruction mneumonic. I.E. print 'daddu' or 'or' instead of 'move', 'sll' instead of 'nop', etc.</dd> 
<dt>&quot;gpr-names=<i>ABI</i>&quot;</dt> 
<dd>Print GPR (general-purpose register) names as appropriate for the specified ABI. By default, GPR names are selected according to the ABI of the binary being disassembled.</dd> 
<dt>&quot;fpr-names=<i>ABI</i>&quot;</dt> 
<dd>Print FPR (floating-point register) names as appropriate for the specified ABI. By default, FPR numbers are printed rather than names.</dd> 
<dt>&quot;cp0-names=<i>ARCH</i>&quot;</dt> 
<dd>Print CP0 (system control coprocessor; coprocessor 0) register names as appropriate for the CPU or architecture specified by <i>ARCH</i>. By default, CP0 register names are selected according to the architecture and CPU of the binary being disassembled.</dd> 
<dt>&quot;hwr-names=<i>ARCH</i>&quot;</dt> 
<dd>Print HWR (hardware register, used by the &quot;rdhwr&quot; instruction) names as appropriate for the CPU or architecture specified by <i>ARCH</i>. By default, HWR names are selected according to the architecture and CPU of the binary being disassembled.</dd> 
<dt>&quot;reg-names=<i>ABI</i>&quot;</dt> 
<dd>Print GPR and FPR names as appropriate for the selected ABI.</dd> 
<dt>&quot;reg-names=<i>ARCH</i>&quot;</dt> 
<dd>Print CPU-specific register names (CP0 register and HWR names) as appropriate for the selected CPU or architecture.</dd>
</dl> <p>For any of the options listed above, <i>ABI</i> or <i>ARCH</i> may be specified as <b>numeric</b> to have numbers printed rather than names, for the selected types of registers. You can list the available values of <i>ABI</i> and <i>ARCH</i> using the <b>--help</b> option.</p> <dl> 
<dt><b>-p</b></dt> 
 
<dt><b>--private-headers</b></dt> 
<dd>Print information that is specific to the object file format. The exact information printed depends upon the object file format. For some object file formats, no additional information is printed.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--reloc</b></dt> 
<dd>Print the relocation entries of the file. If used with <b>-d</b> or <b>-D</b>, the relocations are printed interspersed with the disassembly.</dd> 
<dt><b>-R</b></dt> 
 
<dt><b>--dynamic-reloc</b></dt> 
<dd>Print the dynamic relocation entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--full-contents</b></dt> 
<dd>Display the full contents of any sections requested. By default all non-empty sections are displayed.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--source</b></dt> 
<dd>Display source code intermixed with disassembly, if possible. Implies <b>-d</b>.</dd> 
<dt><b>--show-raw-insn</b></dt> 
<dd>When disassembling instructions, print the instruction in hex as well as in symbolic form. This is the default except when <b>--prefix-addresses</b> is used.</dd> 
<dt><b>--no-show-raw-insn</b></dt> 
<dd>When disassembling instructions, do not print the instruction bytes. This is the default when <b>--prefix-addresses</b> is used.</dd> 
<dt><b>-G</b></dt> 
 
<dt><b>--stabs</b></dt> 
<dd>Display the full contents of any sections requested. Display the contents of the .stab and .stab.index and .stab.excl sections from an ELF file. This is only useful on systems (such as Solaris 2.0) in which &quot;.stab&quot; debugging symbol-table entries are carried in an ELF section. In most other file formats, debugging symbol-table entries are interleaved with linkage symbols, and are visible in the <b>--syms</b> output.</dd> 
<dt><b>--start-address=</b><i>address</i></dt> 
<dd>Start displaying data at the specified address. This affects the output of the <b>-d</b>, <b>-r</b> and <b>-s</b> options.</dd> 
<dt><b>--stop-address=</b><i>address</i></dt> 
<dd>Stop displaying data at the specified address. This affects the output of the <b>-d</b>, <b>-r</b> and <b>-s</b> options.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--syms</b></dt> 
<dd>Print the symbol table entries of the file. This is similar to the information provided by the <b>nm</b> program.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--dynamic-syms</b></dt> 
<dd>Print the dynamic symbol table entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries. This is similar to the information provided by the <b>nm</b> program when given the <b>-D</b> (<b>--dynamic</b>) option.</dd> 
<dt><b>--special-syms</b></dt> 
<dd>When displaying symbols include those which the target considers to be special in some way and which would not normally be of interest to the user.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>objdump</b> and exit.</dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--all-headers</b></dt> 
<dd>Display all available header information, including the symbol table and relocation entries. Using <b>-x</b> is equivalent to specifying all of <b>-a -f -h -p -r -t</b>.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--wide</b></dt> 
<dd>Format some lines for output devices that have more than 80 columns. Also do not truncate symbol names when they are displayed.</dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--disassemble-zeroes</b></dt> 
<dd>Normally the disassembly output will skip blocks of zeroes. This option directs the disassembler to disassemble those blocks, just like any other data.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
