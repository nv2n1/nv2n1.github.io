---

title: "arm-gp2x-linux-objdump(1)"
name: "arm-gp2x-linux-objdump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arm-gp2x-linux-objdump/"
description: "objdump – display information from object files."
---

<p> objdump &#8211; display information from object files.</p>
<h2>SYNOPSIS</h2>
<p> objdump [<code>-a</code>|<code>--archive-headers</code>]<br/>
&nbsp;&nbsp;[<code>-b</code>&nbsp;<i>bfdname</i>|<code>--target=</code><i>bfdname</i>]<br/>
&nbsp;&nbsp;[<code>-C</code>|<code>--demangle</code>[=<i>style</i>]&nbsp;]<br/>
&nbsp;&nbsp;[<code>-d</code>|<code>--disassemble</code>]<br/>
&nbsp;&nbsp;[<code>-D</code>|<code>--disassemble-all</code>]<br/>
&nbsp;&nbsp;[<code>-z</code>|<code>--disassemble-zeroes</code>]<br/>
&nbsp;&nbsp;[<code>-EB</code>|<code>-EL</code>|<code>--endian=</code>{big | little&nbsp;}]<br/>
&nbsp;&nbsp;[<code>-f</code>|<code>--file-headers</code>]<br/>
&nbsp;&nbsp;[<code>--file-start-context</code>]<br/>
&nbsp;&nbsp;[<code>-g</code>|<code>--debugging</code>]<br/>
&nbsp;&nbsp;[<code>-e</code>|<code>--debugging-tags</code>]<br/>
&nbsp;&nbsp;[<code>-h</code>|<code>--section-headers</code>|<code>--headers</code>]<br/>
&nbsp;&nbsp;[<code>-i</code>|<code>--info</code>]<br/>
&nbsp;&nbsp;[<code>-j</code>&nbsp;<i>section</i>|<code>--section=</code><i>section</i>]<br/>
&nbsp;&nbsp;[<code>-l</code>|<code>--line-numbers</code>]<br/>
&nbsp;&nbsp;[<code>-S</code>|<code>--source</code>]<br/>
&nbsp;&nbsp;[<code>-m</code>&nbsp;<i>machine</i>|<code>--architecture=</code><i>machine</i>]<br/>
&nbsp;&nbsp;[<code>-M</code>&nbsp;<i>options</i>|<code>--disassembler-options=</code><i>options</i>]<br/>
&nbsp;&nbsp;[<code>-p</code>|<code>--private-headers</code>]<br/>
&nbsp;&nbsp;[<code>-r</code>|<code>--reloc</code>]<br/>
&nbsp;&nbsp;[<code>-R</code>|<code>--dynamic-reloc</code>]<br/>
&nbsp;&nbsp;[<code>-s</code>|<code>--full-contents</code>]<br/>
&nbsp;&nbsp;[<code>-G</code>|<code>--stabs</code>]<br/>
&nbsp;&nbsp;[<code>-t</code>|<code>--syms</code>]<br/>
&nbsp;&nbsp;[<code>-T</code>|<code>--dynamic-syms</code>]<br/>
&nbsp;&nbsp;[<code>-x</code>|<code>--all-headers</code>]<br/>
&nbsp;&nbsp;[<code>-w</code>|<code>--wide</code>]<br/>
&nbsp;&nbsp;[<code>--start-address=</code><i>address</i>]<br/>
&nbsp;&nbsp;[<code>--stop-address=</code><i>address</i>]<br/>
&nbsp;&nbsp;[<code>--prefix-addresses</code>]<br/>
&nbsp;&nbsp;[<code>--[no-]show-raw-insn</code>]<br/>
&nbsp;&nbsp;[<code>--adjust-vma=</code><i>offset</i>]<br/>
&nbsp;&nbsp;[<code>--special-syms</code>]<br/>
&nbsp;&nbsp;[<code>-V</code>|<code>--version</code>]<br/>
&nbsp;&nbsp;[<code>-H</code>|<code>--help</code>]<br/>
&nbsp;&nbsp;<i>objfile</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> <code>objdump</code> displays information about one or more object files. The options control what particular information to display. This information is mostly useful to programmers who are working on the compilation tools, as opposed to programmers who just want their program to compile and work. </p>
<p> <i>objfile</i>&#8230; are the object files to be examined. When you specify archives, <code>objdump</code> shows information on each of the member object files.</p>
<h2>OPTIONS</h2>
<p> The long and short forms of options, shown here as alternatives, are equivalent. At least one option from the list <code>-a,-d,-D,-e,-f,-g,-G,-h,-H,-p,-r,-R,-s,-S,-t,-T,-V,-x</code> must be given.</p>
<dl>
<dt><code>-a</code></dt>
<dt><code>--archive-header</code></dt>
<dd> If any of the <i>objfile</i> files are archives, display the archive header information (in a format similar to <code>ls -l</code>). Besides the information you could list with <code>ar tv</code>, <code>objdump -a</code> shows the object file format of each archive member.</dd>
<dt><code>--adjust-vma=</code><i>offset</i></dt>
<dd> When dumping information, first add <i>offset</i> to all the section addresses. This is useful if the section addresses do not correspond to the symbol table, which can happen when putting sections at particular addresses when using a format which can not represent section addresses, such as a.out.</dd>
<dt><code>-b</code> <i>bfdname</i></dt>
<dt><code>--target=</code><i>bfdname</i></dt>
<dd> Specify that the object-code format for the object files is <i>bfdname</i>. This option may not be necessary; <i>objdump</i> can automatically recognize many formats. </dd>
<p> For example, </p>
<pre>
        objdump -b oasys -m vax -h fu.o
</pre>
<p> displays summary information from the section headers (<code>-h</code>) of <i>fu.o</i>, which is explicitly identified (<code>-m</code>) as a VAX object file in the format produced by Oasys compilers. You can list the formats available with the <code>-i</code> option.</p>
<dt><code>-C</code></dt>
<dt><code>--demangle[=</code><i>style</i><code>]</code></dt>
<dd> Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd>
<dt><code>-g</code></dt>
<dt><code>--debugging</code></dt>
<dd> Display debugging information. This attempts to parse debugging information stored in the file and print it out using a C like syntax. Only certain types of debugging information have been implemented. Some other types are supported by <code>readelf -w</code>.</dd>
<dt><code>-e</code></dt>
<dt><code>--debugging-tags</code></dt>
<dd> Like <code>-g</code>, but the information is generated in a format compatible with ctags tool.</dd>
<dt><code>-d</code></dt>
<dt><code>--disassemble</code></dt>
<dd> Display the assembler mnemonics for the machine instructions from <i>objfile</i>. This option only disassembles those sections which are expected to contain instructions.</dd>
<dt><code>-D</code></dt>
<dt><code>--disassemble-all</code></dt>
<dd> Like <code>-d</code>, but disassemble the contents of all sections, not just those expected to contain instructions.</dd>
<dt><code>--prefix-addresses</code></dt>
<dd> When disassembling, print the complete address on each line. This is the older disassembly format.</dd>
<dt><code>-EB</code></dt>
<dt><code>-EL</code></dt>
<dt><code>--endian={big|little}</code></dt>
<dd> Specify the endianness of the object files. This only affects disassembly. This can be useful when disassembling a file format which does not describe endianness information, such as S-records.</dd>
<dt><code>-f</code></dt>
<dt><code>--file-headers</code></dt>
<dd> Display summary information from the overall header of each of the <i>objfile</i> files.</dd>
<dt><code>--file-start-context</code></dt>
<dd> Specify that when displaying interlisted source code/disassembly (assumes <code>-S</code>) from a file that has not yet been displayed, extend the context to the start of the file.</dd>
<dt><code>-h</code></dt>
<dt><code>--section-headers</code></dt>
<dt><code>--headers</code></dt>
<dd> Display summary information from the section headers of the object file. </dd>
<p> File segments may be relocated to nonstandard addresses, for example by using the <code>-Ttext</code>, <code>-Tdata</code>, or <code>-Tbss</code> options to <code>ld</code>. However, some object file formats, such as a.out, do not store the starting address of the file segments. In those situations, although <code>ld</code> relocates the sections correctly, using <code>objdump -h</code> to list the file section headers cannot show the correct addresses. Instead, it shows the usual addresses, which are implicit for the target.</p>
<dt><code>-H</code></dt>
<dt><code>--help</code></dt>
<dd> Print a summary of the options to <code>objdump</code> and exit.</dd>
<dt><code>-i</code></dt>
<dt><code>--info</code></dt>
<dd> Display a list showing all architectures and object formats available for specification with <code>-b</code> or <code>-m</code>.</dd>
<dt><code>-j</code> <i>name</i></dt>
<dt><code>--section=</code><i>name</i></dt>
<dd> Display information only for section <i>name</i>.</dd>
<dt><code>-l</code></dt>
<dt><code>--line-numbers</code></dt>
<dd> Label the display (using debugging information) with the filename and source line numbers corresponding to the object code or relocs shown. Only useful with <code>-d</code>, <code>-D</code>, or <code>-r</code>.</dd>
<dt><code>-m</code> <i>machine</i></dt>
<dt><code>--architecture=</code><i>machine</i></dt>
<dd> Specify the architecture to use when disassembling object files. This can be useful when disassembling object files which do not describe architecture information, such as S-records. You can list the available architectures with the <code>-i</code> option.</dd>
<dt><code>-M</code> <i>options</i></dt>
<dt><code>--disassembler-options=</code><i>options</i></dt>
<dd> Pass target specific information to the disassembler. Only supported on some targets. If it is necessary to specify more than one disassembler option then multiple <code>-M</code> options can be used or can be placed together into a comma separated list. </dd>
<p> If the target is an ARM architecture then this switch can be used to select which register name set is used during disassembler. Specifying <code>-M reg-name-std</code> (the default) will select the register names as used in ARM&#8216;s instruction set documentation, but with register 13 called &#8216;sp&#8217;, register 14 called &#8216;lr&#8217; and register 15 called &#8216;pc&#8217;. Specifying <code>-M reg-names-apcs</code> will select the name set used by the ARM Procedure Call Standard, whilst specifying <code>-M reg-names-raw</code> will just use <code>r</code> followed by the register number. </p>
<p> There are also two variants on the APCS register naming scheme enabled by <code>-M reg-names-atpcs</code> and <code>-M reg-names-special-atpcs</code> which use the ARM/Thumb Procedure Call Standard naming conventions. (Either with the normal register names or the special register names). </p>
<p> This option can also be used for ARM architectures to force the disassembler to interpret all instructions as Thumb instructions by using the switch <code>--disassembler-options=force-thumb</code>. This can be useful when attempting to disassemble thumb code produced by other compilers. </p>
<p> For the x86, some of the options duplicate functions of the <code>-m</code> switch, but allow finer grained control. Multiple selections from the following may be specified as a comma separated string. <code>x86-64</code>, <code>i386</code> and <code>i8086</code> select disassembly for the given architecture. <code>intel</code> and <code>att</code> select between intel syntax mode and AT&amp;T syntax mode. <code>addr32</code>, <code>addr16</code>, <code>data32</code> and <code>data16</code> specify the default address size and operand size. These four options will be overridden if <code>x86-64</code>, <code>i386</code> or <code>i8086</code> appear later in the option string. Lastly, <code>suffix</code>, when in AT&amp;T mode, instructs the disassembler to print a mnemonic suffix even when the suffix could be inferred by the operands. </p>
<p> For PPC, <code>booke</code>, <code>booke32</code> and <code>booke64</code> select disassembly of BookE instructions. <code>32</code> and <code>64</code> select PowerPC and PowerPC64 disassembly, respectively. </p>
<p> For MIPS, this option controls the printing of instruction mneumonic names and register names in disassembled instructions. Multiple selections from the following may be specified as a comma separated string, and invalid options are ignored:</p>
<dl>
<dl>
<dt>no-aliases</dt>
<dd> Print the &#8216;raw&#8217; instruction mneumonic instead of some pseudo instruction mneumonic. I.E. print &#8216;daddu&#8217; or &#8216;or&#8217; instead of &#8216;move&#8217;, &#8216;sll&#8217; instead of &#8216;nop&#8217;, etc.</dd>
<dt>gpr-names=ABI<tt></dt>
<dd> Print </tt><tt>GPR</tt><tt> (general-purpose register) names as appropriate for the specified </tt><tt>ABI</tt><tt>. By default, </tt><tt>GPR</tt><tt> names are selected according to the </tt><tt>ABI</tt><tt> of the binary being disassembled.</dd>
<dt>fpr-names=</tt>ABI<tt></dt>
<dd> Print </tt><tt>FPR</tt><tt> (floating-point register) names as appropriate for the specified </tt><tt>ABI</tt><tt>. By default, </tt><tt>FPR</tt><tt> numbers are printed rather than names.</dd>
<dt>cp0-names=</tt>ARCH<tt></dt>
<dd> Print </tt><tt>CP0</tt><tt> (system control coprocessor; coprocessor 0) register names as appropriate for the </tt><tt>CPU</tt><tt> or architecture specified by </tt><i></i><i>ARCH</i><i></i>. By default, CP0 register names are selected according to the architecture and CPU of the binary being disassembled.</dd>
<dt>hwr-names=ARCH<tt></dt>
<dd> Print </tt><tt>HWR</tt><tt> (hardware register, used by the &quot;rdhwr&quot;</tt> instruction) names as appropriate for the CPU or architecture specified by <i></i><i>ARCH</i><i></i>. By default, HWR names are selected according to the architecture and CPU of the binary being disassembled.</dd>
<dt>reg-names=ABI<tt></dt>
<dd> Print </tt><tt>GPR</tt><tt> and </tt><tt>FPR</tt><tt> names as appropriate for the selected </tt><tt>ABI</tt><tt>.</dd>
<dt>reg-names=</tt>ARCH<tt></dt>
<dd> Print CPU-specific register names (</tt><tt>CP0</tt><tt> register and </tt><tt>HWR</tt><tt> names) as appropriate for the selected </tt><tt>CPU</tt><tt> or architecture.</dd></dl>
</dl>
<dl>
<dd>
<p> For any of the options listed above, </tt><i></i><i>ABI</i><i></i> or <i></i><i>ARCH</i><i></i> may be specified as <code>numeric</code> to have numbers printed rather than names, for the selected types of registers. You can list the available values of <i></i><i>ABI</i><i></i> and <i></i><i>ARCH</i><i></i> using the <code>--help</code> option.</dd></dl>
<dt><code>-p</code></dt>
<dt><code>--private-headers</code></dt>
<dd> Print information that is specific to the object file format. The exact information printed depends upon the object file format. For some object file formats, no additional information is printed.</dd>
<dt><code>-r</code></dt>
<dt><code>--reloc</code></dt>
<dd> Print the relocation entries of the file. If used with <code>-d</code> or <code>-D</code>, the relocations are printed interspersed with the disassembly.</dd>
<dt><code>-R</code></dt>
<dt><code>--dynamic-reloc</code></dt>
<dd> Print the dynamic relocation entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries.</dd>
<dt><code>-s</code></dt>
<dt><code>--full-contents</code></dt>
<dd> Display the full contents of any sections requested. By default all non-empty sections are displayed.</dd>
<dt><code>-S</code></dt>
<dt><code>--source</code></dt>
<dd> Display source code intermixed with disassembly, if possible. Implies <code>-d</code>.</dd>
<dt><code>--show-raw-insn</code></dt>
<dd> When disassembling instructions, print the instruction in hex as well as in symbolic form. This is the default except when <code>--prefix-addresses</code> is used.</dd>
<dt><code>--no-show-raw-insn</code></dt>
<dd> When disassembling instructions, do not print the instruction bytes. This is the default when <code>--prefix-addresses</code> is used.</dd>
<dt><code>-G</code></dt>
<dt><code>--stabs</code></dt>
<dd> Display the full contents of any sections requested. Display the contents of the .stab and .stab.index and .stab.excl sections from an ELF file. This is only useful on systems (such as Solaris 2.0) in which <tt>&quot;.stab&quot;</tt> debugging symbol-table entries are carried in an ELF section. In most other file formats, debugging symbol-table entries are interleaved with linkage symbols, and are visible in the <code>--syms</code> output.</dd>
<dt><code>--start-address=</code><i>address</i></dt>
<dd> Start displaying data at the specified address. This affects the output of the <code>-d</code>, <code>-r</code> and <code>-s</code> options.</dd>
<dt><code>--stop-address=</code><i>address</i></dt>
<dd> Stop displaying data at the specified address. This affects the output of the <code>-d</code>, <code>-r</code> and <code>-s</code> options.</dd>
<dt><code>-t</code></dt>
<dt><code>--syms</code></dt>
<dd> Print the symbol table entries of the file. This is similar to the information provided by the <code>nm</code> program.</dd>
<dt><code>-T</code></dt>
<dt><code>--dynamic-syms</code></dt>
<dd> Print the dynamic symbol table entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries. This is similar to the information provided by the <code>nm</code> program when given the <code>-D</code> (<code>--dynamic</code>) option.</dd>
<dt><code>--special-syms</code></dt>
<dd> When displaying symbols include those which the target considers to be special in some way and which would not normally be of interest to the user.</dd>
<dt><code>-V</code></dt>
<dt><code>--version</code></dt>
<dd> Print the version number of <code>objdump</code> and exit.</dd>
<dt><code>-x</code></dt>
<dt><code>--all-headers</code></dt>
<dd> Display all available header information, including the symbol table and relocation entries. Using <code>-x</code> is equivalent to specifying all of <code>-a -f -h -p -r -t</code>.</dd>
<dt><code>-w</code></dt>
<dt><code>--wide</code></dt>
<dd> Format some lines for output devices that have more than 80 columns. Also do not truncate symbol names when they are displayed.</dd>
<dt><code>-z</code></dt>
<dt><code>--disassemble-zeroes</code></dt>
<dd> Normally the disassembly output will skip blocks of zeroes. This option directs the disassembler to disassemble those blocks, just like any other data.</dd></dl>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1), and the Info entries for <i>binutils</i>.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc. </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &#8220;GNU Free Documentation License&#8221;. </p>
