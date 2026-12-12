---

title: "cross-objdump(1)"
name: "cross-objdump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cross-objdump/"
description: "objdump – display information from object files."
---

<p> objdump &#8211; display information from object files. </p>
<h2>SYNOPSIS</h2>
<p> objdump [<code>-a</code>|<code>--archive-headers</code>]<br/>
&nbsp;&nbsp;[<code>-b</code>&nbsp;<i>bfdname</i>|<code>--target=</code><i>bfdname</i>]<br/>
&nbsp;&nbsp;[<code>-C</code>|<code>--demangle</code>[=<i>style</i>]&nbsp;]<br/>
&nbsp;&nbsp;[<code>-d</code>|<code>--disassemble</code>]<br/>
&nbsp;&nbsp;[<code>-D</code>|<code>--disassemble-all</code>]<br/>
&nbsp;&nbsp;[<code>-z</code>|<code>--disassemble-zeroes</code>]<br/>
&nbsp;&nbsp;[<code>-EB</code>|<code>-EL</code>|<code>--endian=</code>{big | little&nbsp;}]<br/>
&nbsp;&nbsp;[<code>-f</code>|<code>--file-headers</code>]<br/>
&nbsp;&nbsp;[<code>-F</code>|<code>--file-offsets</code>]<br/>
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
&nbsp;&nbsp;[<code>-P</code>&nbsp;<i>options</i>|<code>--private=</code><i>options</i>]<br/>
&nbsp;&nbsp;[<code>-r</code>|<code>--reloc</code>]<br/>
&nbsp;&nbsp;[<code>-R</code>|<code>--dynamic-reloc</code>]<br/>
&nbsp;&nbsp;[<code>-s</code>|<code>--full-contents</code>]<br/>
&nbsp;&nbsp;[<code>-W[lLiaprmfFsoRt]</code>|<br/>
&nbsp;&nbsp;&nbsp;<code>--dwarf</code>[=rawline,=decodedline,=info,=abbrev,=pubnames]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[=aranges,=macro,=frames,=frames-interp,=str,=loc]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[=Ranges,=pubtypes,=trace_info,=trace_abbrev]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[=trace_aranges,=gdb_index]<br/>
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
&nbsp;&nbsp;[<code>--prefix=</code><i>prefix</i>]<br/>
&nbsp;&nbsp;[<code>--prefix-strip=</code><i>level</i>]<br/>
&nbsp;&nbsp;[<code>--insn-width=</code><i>width</i>]<br/>
&nbsp;&nbsp;[<code>-V</code>|<code>--version</code>]<br/>
&nbsp;&nbsp;[<code>-H</code>|<code>--help</code>]<br/>
&nbsp;&nbsp;<i>objfile</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> <code>objdump</code> displays information about one or more object files. The options control what particular information to display. This information is mostly useful to programmers who are working on the compilation tools, as opposed to programmers who just want their program to compile and work. </p>
<p> <i>objfile</i>&#8230; are the object files to be examined. When you specify archives, <code>objdump</code> shows information on each of the member object files.</p>
<h2>OPTIONS</h2>
<p> The long and short forms of options, shown here as alternatives, are equivalent. At least one option from the list <code>-a,-d,-D,-e,-f,-g,-G,-h,-H,-p,-P,-r,-R,-s,-S,-t,-T,-V,-x</code> must be given.</p>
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
<dd> Display debugging information. This attempts to parse STABS and IEEE debugging format information stored in the file and print it out using a C like syntax. If neither of these formats are found this option falls back on the <code>-W</code> option to print any DWARF information in the file.</dd>
<dt><code>-e</code></dt>
<dt><code>--debugging-tags</code></dt>
<dd> Like <code>-g</code>, but the information is generated in a format compatible with ctags tool.</dd>
<dt><code>-d</code></dt>
<dt><code>--disassemble</code></dt>
<dd> Display the assembler mnemonics for the machine instructions from <i>objfile</i>. This option only disassembles those sections which are expected to contain instructions.</dd>
<dt><code>-D</code></dt>
<dt><code>--disassemble-all</code></dt>
<dd> Like <code>-d</code>, but disassemble the contents of all sections, not just those expected to contain instructions. </dd>
<p> This option also has a subtle effect on the disassembly of instructions in code sections. When option <code>-d</code> is in effect objdump will assume that any symbols present in a code section occur on the boundary between instructions and it will refuse to disassemble across such a boundary. When option <code>-D</code> is in effect however this assumption is supressed. This means that it is possible for the output of <code>-d</code> and <code>-D</code> to differ if, for example, data is stored in code sections. </p>
<p> If the target is an ARM architecture this switch also has the effect of forcing the disassembler to decode pieces of data found in code sections as if they were instructions.</p>
<dt><code>--prefix-addresses</code></dt>
<dd> When disassembling, print the complete address on each line. This is the older disassembly format.</dd>
<dt><code>-EB</code></dt>
<dt><code>-EL</code></dt>
<dt><code>--endian={big|little}</code></dt>
<dd> Specify the endianness of the object files. This only affects disassembly. This can be useful when disassembling a file format which does not describe endianness information, such as S-records.</dd>
<dt><code>-f</code></dt>
<dt><code>--file-headers</code></dt>
<dd> Display summary information from the overall header of each of the <i>objfile</i> files.</dd>
<dt><code>-F</code></dt>
<dt><code>--file-offsets</code></dt>
<dd> When disassembling sections, whenever a symbol is displayed, also display the file offset of the region of data that is about to be dumped. If zeroes are being skipped, then when disassembly resumes, tell the user how many zeroes were skipped and the file offset of the location from where the disassembly resumes. When dumping sections, display the file offset of the location from where the dump starts.</dd>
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
<dd> Specify the architecture to use when disassembling object files. This can be useful when disassembling object files which do not describe architecture information, such as S-records. You can list the available architectures with the <code>-i</code> option. </dd>
<p> If the target is an ARM architecture then this switch has an additional effect. It restricts the disassembly to only those instructions supported by the architecture specified by <i>machine</i>. If it is necessary to use this switch because the input file does not contain any architecture information, but it is also desired to disassemble all the instructions use <code>-marm</code>.</p>
<dt><code>-M</code> <i>options</i></dt>
<dt><code>--disassembler-options=</code><i>options</i></dt>
<dd> Pass target specific information to the disassembler. Only supported on some targets. If it is necessary to specify more than one disassembler option then multiple <code>-M</code> options can be used or can be placed together into a comma separated list. </dd>
<p> If the target is an ARM architecture then this switch can be used to select which register name set is used during disassembler. Specifying <code>-M reg-names-std</code> (the default) will select the register names as used in ARM&#8216;s instruction set documentation, but with register 13 called &#8216;sp&#8217;, register 14 called &#8216;lr&#8217; and register 15 called &#8216;pc&#8217;. Specifying <code>-M reg-names-apcs</code> will select the name set used by the ARM Procedure Call Standard, whilst specifying <code>-M reg-names-raw</code> will just use <code>r</code> followed by the register number. </p>
<p> There are also two variants on the APCS register naming scheme enabled by <code>-M reg-names-atpcs</code> and <code>-M reg-names-special-atpcs</code> which use the ARM/Thumb Procedure Call Standard naming conventions. (Either with the normal register names or the special register names). </p>
<p> This option can also be used for ARM architectures to force the disassembler to interpret all instructions as Thumb instructions by using the switch <code>--disassembler-options=force-thumb</code>. This can be useful when attempting to disassemble thumb code produced by other compilers. </p>
<p> For the x86, some of the options duplicate functions of the <code>-m</code> switch, but allow finer grained control. Multiple selections from the following may be specified as a comma separated string.</p>
<dl>
<dl>
<dt>&quot;x86-64&quot;</dt>
<dt>&quot;i386&quot;</dt>
<dt>&quot;i8086&quot;</dt>
<dd> Select disassembly for the given architecture.</dd>
<dt>&quot;intel&quot;</dt>
<dt>&quot;att&quot;</dt>
<dd> Select between intel syntax mode and AT&amp;T syntax mode.</dd>
<dt>&quot;amd64&quot;</dt>
<dt>&quot;intel64&quot;</dt>
<dd> Select between AMD64 ISA and Intel64 ISA.</dd>
<dt>&quot;intel-mnemonic&quot;</dt>
<dt>&quot;att-mnemonic&quot;</dt>
<dd> Select between intel mnemonic mode and AT&amp;T mnemonic mode. Note: <tt>&quot;intel-mnemonic&quot;</tt> implies <tt>&quot;intel&quot;</tt> and <tt>&quot;att-mnemonic&quot;</tt> implies <tt>&quot;att&quot;</tt>.</dd>
<dt>&quot;addr64&quot;</dt>
<dt>&quot;addr32&quot;</dt>
<dt>&quot;addr16&quot;</dt>
<dt>&quot;data32&quot;</dt>
<dt>&quot;data16&quot;</dt>
<dd> Specify the default address size and operand size. These four options will be overridden if <tt>&quot;x86-64&quot;</tt>, <tt>&quot;i386&quot;</tt> or <tt>&quot;i8086&quot;</tt> appear later in the option string.</dd>
<dt>&quot;suffix&quot;</dt>
<dd> When in AT&amp;T mode, instructs the disassembler to print a mnemonic suffix even when the suffix could be inferred by the operands.</dd></dl>
</dl>
<dl>
<dd>
<p> For PowerPC, <code>booke</code> controls the disassembly of BookE instructions. <code>32</code> and <code>64</code> select PowerPC and PowerPC64 disassembly, respectively. <code>e300</code> selects disassembly for the e300 family. <code>440</code> selects disassembly for the PowerPC 440. <code>ppcps</code> selects disassembly for the paired single instructions of the PPC750CL. </p>
<p> For MIPS, this option controls the printing of instruction mnemonic names and register names in disassembled instructions. Multiple selections from the following may be specified as a comma separated string, and invalid options are ignored:</p>
</dd><dl>
<dt>&quot;no-aliases&quot;</dt>
<dd> Print the &#8216;raw&#8217; instruction mnemonic instead of some pseudo instruction mnemonic. I.e., print &#8216;daddu&#8217; or &#8216;or&#8217; instead of &#8216;move&#8217;, &#8216;sll&#8217; instead of &#8216;nop&#8217;, etc.</dd>
<dt>&quot;msa&quot;</dt>
<dd> Disassemble MSA instructions.</dd>
<dt>&quot;virt&quot;</dt>
<dd> Disassemble the virtualization ASE instructions.</dd>
<dt>&quot;xpa&quot;</dt>
<dd> Disassemble the eXtended Physical Address (XPA) ASE instructions.</dd>
<dt>&quot;gpr-names=ABI<tt>&quot;</dt>
<dd> Print </tt><tt>GPR </tt><tt>(general-purpose register) names as appropriate for the specified </tt><tt>ABI. </tt><tt> By default, </tt><tt>GPR</tt><tt> names are selected according to the </tt><tt>ABI</tt><tt> of the binary being disassembled.</dd>
<dt>&quot;fpr-names=</tt>ABI<tt>&quot;</dt>
<dd> Print </tt><tt>FPR </tt><tt>(floating-point register) names as appropriate for the specified </tt><tt>ABI. </tt><tt> By default, </tt><tt>FPR</tt><tt> numbers are printed rather than names.</dd>
<dt>&quot;cp0-names=</tt>ARCH<tt>&quot;</dt>
<dd> Print </tt><tt>CP0 </tt><tt>(system control coprocessor; coprocessor 0) register names as appropriate for the </tt><tt>CPU</tt><tt> or architecture specified by </tt><i></i><i>ARCH</i><i></i>. By default, CP0 register names are selected according to the architecture and CPU of the binary being disassembled.</dd>
<dt>&quot;hwr-names=ARCH<tt>&quot;</dt>
<dd> Print </tt><tt>HWR </tt><tt>(hardware register, used by the &quot;rdhwr&quot;</tt> instruction) names as appropriate for the CPU or architecture specified by <i></i><i>ARCH</i><i></i>. By default, HWR names are selected according to the architecture and CPU of the binary being disassembled.</dd>
<dt>&quot;reg-names=ABI<tt>&quot;</dt>
<dd> Print </tt><tt>GPR</tt><tt> and </tt><tt>FPR</tt><tt> names as appropriate for the selected </tt><tt>ABI.</tt><tt></dd>
<dt>&quot;reg-names=</tt>ARCH<tt>&quot;</dt>
<dd> Print CPU-specific register names (</tt><tt>CP0</tt><tt> register and </tt><tt>HWR</tt><tt> names) as appropriate for the selected </tt><tt>CPU</tt><tt> or architecture.</dd></dl>
</dl>
<dl>
<dd>
<p> For any of the options listed above, </tt><i></i><i>ABI</i><i></i> or <i></i><i>ARCH</i><i></i> may be specified as <code>numeric</code> to have numbers printed rather than names, for the selected types of registers. You can list the available values of <i></i><i>ABI</i><i></i> and <i></i><i>ARCH</i><i></i> using the <code>--help</code> option. </p>
<p> For VAX, you can specify function entry addresses with <code>-M entry:0xf00ba</code>. You can use this multiple times to properly disassemble VAX binary files that don&#8217;t contain symbol tables (like ROM dumps). In these cases, the function entry mask would otherwise be decoded as VAX instructions, which would probably lead the rest of the function being wrongly disassembled.</dd></dl>
<dt><code>-p</code></dt>
<dt><code>--private-headers</code></dt>
<dd> Print information that is specific to the object file format. The exact information printed depends upon the object file format. For some object file formats, no additional information is printed.</dd>
<dt><code>-P</code> <i>options</i></dt>
<dt><code>--private=</code><i>options</i></dt>
<dd> Print information that is specific to the object file format. The argument <i>options</i> is a comma separated list that depends on the format (the lists of options is displayed with the help). </dd>
<p> For XCOFF, the available options are:</p>
<dl>
<dl>
<dt>&quot;header&quot;</dt>
<dt>&quot;aout&quot;</dt>
<dt>&quot;sections&quot;</dt>
<dt>&quot;syms&quot;</dt>
<dt>&quot;relocs&quot;</dt>
<dt>&quot;lineno,&quot;</dt>
<dt>&quot;loader&quot;</dt>
<dt>&quot;except&quot;</dt>
<dt>&quot;typchk&quot;</dt>
<dt>&quot;traceback&quot;</dt>
<dt>&quot;toc&quot;</dt>
<dt>&quot;ldinfo&quot;</dt>
</dl>
</dl>
<dl>
<dd>
<p> Not all object formats support this option. In particular the ELF format does not use it.</dd></dl>
<dt><code>-r</code></dt>
<dt><code>--reloc</code></dt>
<dd> Print the relocation entries of the file. If used with <code>-d</code> or <code>-D</code>, the relocations are printed interspersed with the disassembly.</dd>
<dt><code>-R</code></dt>
<dt><code>--dynamic-reloc</code></dt>
<dd> Print the dynamic relocation entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries. As for <code>-r</code>, if used with <code>-d</code> or <code>-D</code>, the relocations are printed interspersed with the disassembly.</dd>
<dt><code>-s</code></dt>
<dt><code>--full-contents</code></dt>
<dd> Display the full contents of any sections requested. By default all non-empty sections are displayed.</dd>
<dt><code>-S</code></dt>
<dt><code>--source</code></dt>
<dd> Display source code intermixed with disassembly, if possible. Implies <code>-d</code>.</dd>
<dt><code>--prefix=</code><i>prefix</i></dt>
<dd> Specify <i>prefix</i> to add to the absolute paths when used with <code>-S</code>.</dd>
<dt><code>--prefix-strip=</code><i>level</i></dt>
<dd> Indicate how many initial directory names to strip off the hardwired absolute paths. It has no effect without <code>--prefix=</code><i>prefix</i>.</dd>
<dt><code>--show-raw-insn</code></dt>
<dd> When disassembling instructions, print the instruction in hex as well as in symbolic form. This is the default except when <code>--prefix-addresses</code> is used.</dd>
<dt><code>--no-show-raw-insn</code></dt>
<dd> When disassembling instructions, do not print the instruction bytes. This is the default when <code>--prefix-addresses</code> is used.</dd>
<dt><code>--insn-width=</code><i>width</i></dt>
<dd> Display <i>width</i> bytes on a single line when disassembling instructions.</dd>
<dt><code>-W[lLiaprmfFsoRt]</code></dt>
<dt><code>--dwarf[=rawline,=decodedline,=info,=abbrev,=pubnames]</code></dt>
<dt><code>--dwarf[=aranges,=macro,=frames,=frames-interp,=str,=loc]</code></dt>
<dt><code>--dwarf[=Ranges,=pubtypes,=trace_info,=trace_abbrev]</code></dt>
<dt><code>--dwarf[=trace_aranges,=gdb_index]</code></dt>
<dd> Displays the contents of the debug sections in the file, if any are present. If one of the optional letters or words follows the switch then only data found in those specific sections will be dumped. </dd>
<p> Note that there is no single letter option to display the content of trace sections or .gdb_index. </p>
<p> Note: the output from the <code>=info</code> option can also be affected by the options <code>--dwarf-depth</code>, the <code>--dwarf-start</code> and the <code>--dwarf-check</code>.</p>
<dt><code>--dwarf-depth=</code><i>n</i></dt>
<dd> Limit the dump of the <tt>&quot;.debug_info&quot;</tt> section to <i>n</i> children. This is only useful with <code>--dwarf=info</code>. The default is to print all DIEs; the special value 0 for <i>n</i> will also have this effect. </dd>
<p> With a non-zero value for <i>n</i>, DIEs at or deeper than <i>n</i> levels will not be printed. The range for <i>n</i> is zero-based.</p>
<dt><code>--dwarf-start=</code><i>n</i></dt>
<dd> Print only DIEs beginning with the DIE numbered <i>n</i>. This is only useful with <code>--dwarf=info</code>. </dd>
<p> If specified, this option will suppress printing of any header information and all DIEs before the DIE numbered <i>n</i>. Only siblings and children of the specified DIE will be printed. </p>
<p> This can be used in conjunction with <code>--dwarf-depth</code>.</p>
<dt><code>--dwarf-check</code></dt>
<dd> Enable additional checks for consistency of Dwarf information.</dd>
<dt><code>-G</code></dt>
<dt><code>--stabs</code></dt>
<dd> Display the full contents of any sections requested. Display the contents of the .stab and .stab.index and .stab.excl sections from an ELF file. This is only useful on systems (such as Solaris 2.0) in which <tt>&quot;.stab&quot;</tt> debugging symbol-table entries are carried in an ELF section. In most other file formats, debugging symbol-table entries are interleaved with linkage symbols, and are visible in the <code>--syms</code> output.</dd>
<dt><code>--start-address=</code><i>address</i></dt>
<dd> Start displaying data at the specified address. This affects the output of the <code>-d</code>, <code>-r</code> and <code>-s</code> options.</dd>
<dt><code>--stop-address=</code><i>address</i></dt>
<dd> Stop displaying data at the specified address. This affects the output of the <code>-d</code>, <code>-r</code> and <code>-s</code> options.</dd>
<dt><code>-t</code></dt>
<dt><code>--syms</code></dt>
<dd> Print the symbol table entries of the file. This is similar to the information provided by the <code>nm</code> program, although the display format is different. The format of the output depends upon the format of the file being dumped, but there are two main types. One looks like this: </dd>
<pre><code>
[4](sec 3)(fl 0x00)(ty 0)(scl 3)(nx 1)0x00000000.bss
    [6](sec 1)(fl 0x00)(ty 0)(scl 2)(nx 0)0x00000000 fred
</code></pre>
<p> where the number inside the square brackets is the number of the entry in the symbol table, the <i>sec</i> number is the section number, the <i>fl</i> value are the symbol&#8217;s flag bits, the <i>ty</i> number is the symbol&#8217;s type, the <i>scl</i> number is the symbol&#8217;s storage class and the <i>nx</i> value is the number of auxilary entries associated with the symbol. The last two fields are the symbol&#8217;s value and its name. </p>
<p> The other common output format, usually seen with ELF based files, looks like this: </p>
<pre>
        00000000 l    d  .bss   00000000 .bss
        00000000 g       .text  00000000 fred
</pre>
<p> Here the first number is the symbol&#8217;s value (sometimes refered to as its address). The next field is actually a set of characters and spaces indicating the flag bits that are set on the symbol. These characters are described below. Next is the section with which the symbol is associated or <i>*ABS*</i> if the section is absolute (ie not connected with any section), or <i>*UND*</i> if the section is referenced in the file being dumped, but not defined there. </p>
<p> After the section name comes another field, a number, which for common symbols is the alignment and for other symbol is the size. Finally the symbol&#8217;s name is displayed. </p>
<p> The flag characters are divided into 7 groups as follows:</p>
<dl>
<dl>
<dt>&quot;l&quot;</dt>
<dt>&quot;g&quot;</dt>
<dt>&quot;u&quot;</dt>
<dt>&quot;!&quot;</dt>
<dd> The symbol is a local (l), global (g), unique global (u), neither global nor local (a space) or both global and local (!). A symbol can be neither local or global for a variety of reasons, e.g., because it is used for debugging, but it is probably an indication of a bug if it is ever both local and global. Unique global symbols are a GNU extension to the standard set of ELF symbol bindings. For such a symbol the dynamic linker will make sure that in the entire process there is just one symbol with this name and type in use.</dd>
<dt>&quot;w&quot;</dt>
<dd> The symbol is weak (w) or strong (a space).</dd>
<dt>&quot;C&quot;</dt>
<dd> The symbol denotes a constructor (C) or an ordinary symbol (a space).</dd>
<dt>&quot;W&quot;</dt>
<dd> The symbol is a warning (W) or a normal symbol (a space). A warning symbol&#8217;s name is a message to be displayed if the symbol following the warning symbol is ever referenced.</dd>
<dt>&quot;I&quot;</dt>
<dt>&quot;i&quot;</dt>
<dd> The symbol is an indirect reference to another symbol (I), a function to be evaluated during reloc processing (i) or a normal symbol (a space).</dd>
<dt>&quot;d&quot;</dt>
<dt>&quot;D&quot;</dt>
<dd> The symbol is a debugging symbol (d) or a dynamic symbol (D) or a normal symbol (a space).</dd>
<dt>&quot;F&quot;</dt>
<dt>&quot;f&quot;</dt>
<dt>&quot;O&quot;</dt>
<dd> The symbol is the name of a function (F) or a file (f) or an object (O) or just a normal symbol (a space).</dd></dl>
</dl>
<dl>
</dl>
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
<dd> Normally the disassembly output will skip blocks of zeroes. This option directs the disassembler to disassemble those blocks, just like any other data.</dd>
<dt><code>@</code><i>file</i></dt>
<dd> Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. </dd>
<p> Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</dl>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1), and the Info entries for <i>binutils</i>.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (c) 1991-2015 Free Software Foundation, Inc. </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &#8220;GNU Free Documentation License&#8221;. </p>
