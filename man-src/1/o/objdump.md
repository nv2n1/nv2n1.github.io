---

title: "objdump(1)"
name: "objdump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objdump/"
description: "objdump – display information from object files"
---

<p>objdump – display information from object files</p> <h2>SYNOPSIS</h2>
<pre><code>objdump [-a|--archive-headers]
  
   [-b bfdname|--target=bfdname]
  
   [-C|--demangle[=style] ]
  
   [-d|--disassemble[=symbol]]
  
   [-D|--disassemble-all]
  
   [-z|--disassemble-zeroes]
  
   [-EB|-EL|--endian={big | little }]
  
   [-f|--file-headers]
  
   [-F|--file-offsets]
  
   [--file-start-context]
  
   [-g|--debugging]
  
   [-e|--debugging-tags]
  
   [-h|--section-headers|--headers]
  
   [-i|--info]
  
   [-j section|--section=section]
  
   [-l|--line-numbers]
  
   [-S|--source]
  
   [--source-comment[=text]]
  
   [-m machine|--architecture=machine]
  
   [-M options|--disassembler-options=options]
  
   [-p|--private-headers]
  
   [-P options|--private=options]
  
   [-r|--reloc]
  
   [-R|--dynamic-reloc]
  
   [-s|--full-contents]
  
   [-Z|--decompress]
  
   [-W|--dwarf]
  
   [-Wa|--dwarf=abbrev]
  
   [-WA|--dwarf=addr]
  
   [-Wr|--dwarf=aranges]
  
   [-Wc|--dwarf=cu_index]
  
   [-WL|--dwarf=decodedline]
  
   [-Wf|--dwarf=frames]
  
   [-WF|--dwarf=frames-interp]
  
   [-Wg|--dwarf=gdb_index]
  
   [-Wi|--dwarf=info]
  
   [-Wk|--dwarf=links]
  
   [-Wo|--dwarf=loc]
  
   [-Wm|--dwarf=macro]
  
   [-Wp|--dwarf=pubnames]
  
   [-Wt|--dwarf=pubtypes]
  
   [-WR|--dwarf=Ranges]
  
   [-Wl|--dwarf=rawline]
  
   [-Ws|--dwarf=str]
  
   [-WO|--dwarf=str-offsets]
  
   [-Wu|--dwarf=trace_abbrev]
  
   [-WT|--dwarf=trace_aranges]
  
   [-WU|--dwarf=trace_info]
  
   [-WK|--dwarf=follow-links]
  
   [-WN|--dwarf=no-follow-links]
  
   [-WD|--dwarf=use-debuginfod]
  
   [-WE|--dwarf=do-not-use-debuginfod]
  
   [--debug-dir=dir]
  
   [--map-global-vars]
  
   [-L|--process-links]
  
   [--ctf=section]
  
   [--sframe=section]
  
   [-G|--stabs]
  
   [-t|--syms]
  
   [-T|--dynamic-syms]
  
   [-x|--all-headers]
  
   [-w|--wide]
  
   [--start-address=address]
  
   [--stop-address=address]
  
   [--no-addresses]
  
   [--prefix-addresses]
  
   [--[no-]show-raw-insn]
  
   [--adjust-vma=offset]
  
   [--show-all-symbols]
  
   [--dwarf-depth=n]
  
   [--dwarf-start=n]
  
   [--ctf-parent=section]
  
   [--no-recurse-limit|--recurse-limit]
  
   [--special-syms]
  
   [--prefix=prefix]
  
   [--prefix-strip=level]
  
   [--insn-width=width]
  
   [--visualize-jumps[=color|=extended-color|=off]
  
   [--disassembler-color=[off|terminal|on|extended]
  
   [-U method] [--unicode=method]
  
   [-V|--version]
  
   [-H|--help]
  
   objfile...</code></pre><h2>DESCRIPTION</h2>
<p><b>objdump</b> displays information about one or more object files. The options control what particular information to display. This information is mostly useful to programmers who are working on the compilation tools, as opposed to programmers who just want their program to compile and work.</p>
<p><i>objfile</i>... are the object files to be examined. When you specify archives, <b>objdump</b> shows information on each of the member object files.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one option from the list <b>-a,-d,-D,-e,-f,-g,-G,-h,-H,-p,-P,-r,-R,-s,-S,-t,-T,-V,-x</b> must be given.</p>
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
<dt><b>--recurse-limit</b></dt> 
 
<dt><b>--no-recurse-limit</b></dt> 
 
<dt><b>--recursion-limit</b></dt> 
 
<dt><b>--no-recursion-limit</b></dt> 
<dd>Enables or disables a limit on the amount of recursion performed whilst demangling strings. Since the name mangling formats allow for an infinite level of recursion it is possible to create strings whose decoding will exhaust the amount of stack space available on the host machine, triggering a memory fault. The limit tries to prevent this from happening by restricting recursion to 2048 levels of nesting. <p>The default is for this limit to be enabled, but disabling it may be necessary in order to demangle truly complicated names. Note however that if the recursion limit is disabled then stack exhaustion is possible and any bug reports about such an event will be rejected.</p> </dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--debugging</b></dt> 
<dd>Display debugging information. This attempts to parse STABS debugging format information stored in the file and print it out using a C like syntax. If no STABS debugging was found this option falls back on the <b>-W</b> option to print any DWARF information in the file.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--debugging-tags</b></dt> 
<dd>Like <b>-g</b>, but the information is generated in a format compatible with ctags tool.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--disassemble</b></dt> 
 
<dt><b>--disassemble=</b><i>symbol</i></dt> 
<dd>Display the assembler mnemonics for the machine instructions from the input file. This option only disassembles those sections which are expected to contain instructions. If the optional <i>symbol</i> argument is given (perhaps multiple times), then display the assembler mnemonics starting at (all the) <i>symbol</i>. If <i>symbol</i> is a function name then disassembly will stop at the end of the function, otherwise it will stop when the next symbol is encountered. If there are no matches for any <i>symbol</i> then nothing will be displayed. <p>Note if the <b>--dwarf=follow-links</b> option is enabled then any symbol tables in linked debug info files will be read in and used when disassembling.</p> </dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--disassemble-all</b></dt> 
<dd>Like <b>-d</b>, but disassemble the contents of all non-empty non-bss sections, not just those expected to contain instructions. <b>-j</b> may be used to select specific sections. <p>This option also has a subtle effect on the disassembly of instructions in code sections. When option <b>-d</b> is in effect objdump will assume that any symbols present in a code section occur on the boundary between instructions and it will refuse to disassemble across such a boundary. When option <b>-D</b> is in effect however this assumption is supressed. This means that it is possible for the output of <b>-d</b> and <b>-D</b> to differ if, for example, data is stored in code sections.</p> <p>If the target is an ARM architecture this switch also has the effect of forcing the disassembler to decode pieces of data found in code sections as if they were instructions.</p> <p>Note if the <b>--dwarf=follow-links</b> option is enabled then any symbol tables in linked debug info files will be read in and used when disassembling.</p> </dd> 
<dt><b>--no-addresses</b></dt> 
<dd>When disassembling, don't print addresses on each line or for symbols and relocation offsets. In combination with <b>--no-show-raw-insn</b> this may be useful for comparing compiler output.</dd> 
<dt><b>--prefix-addresses</b></dt> 
<dd>When disassembling, print the complete address on each line. This is the older disassembly format.</dd> 
<dt><b>-EB</b></dt> 
 
<dt><b>-EL</b></dt> 
 
<dt><b>--endian={big|little}</b></dt> 
<dd>Specify the endianness of the object files. This only affects disassembly. This can be useful when disassembling a file format which does not describe endianness information, such as S-records.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--file-headers</b></dt> 
<dd>Display summary information from the overall header of each of the <i>objfile</i> files.</dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--file-offsets</b></dt> 
<dd>When disassembling sections, whenever a symbol is displayed, also display the file offset of the region of data that is about to be dumped. If zeroes are being skipped, then when disassembly resumes, tell the user how many zeroes were skipped and the file offset of the location from where the disassembly resumes. When dumping sections, display the file offset of the location from where the dump starts.</dd> 
<dt><b>--file-start-context</b></dt> 
<dd>Specify that when displaying interlisted source code/disassembly (assumes <b>-S</b>) from a file that has not yet been displayed, extend the context to the start of the file.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--section-headers</b></dt> 
 
<dt><b>--headers</b></dt> 
<dd>Display summary information from the section headers of the object file. <p>File segments may be relocated to nonstandard addresses, for example by using the <b>-Ttext</b>, <b>-Tdata</b>, or <b>-Tbss</b> options to <b>ld</b>. However, some object file formats, such as a.out, do not store the starting address of the file segments. In those situations, although <b>ld</b> relocates the sections correctly, using <b>objdump</b> <b>-h</b> to list the file section headers cannot show the correct addresses. Instead, it shows the usual addresses, which are implicit for the target.</p> <p>Note, in some cases it is possible for a section to have both the READONLY and the NOREAD attributes set. In such cases the NOREAD attribute takes precedence, but <b>objdump</b> will report both since the exact setting of the flag bits might be important.</p> </dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Print a summary of the options to <b>objdump</b> and exit.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--info</b></dt> 
<dd>Display a list showing all architectures and object formats available for specification with <b>-b</b> or <b>-m</b>.</dd> 
<dt><b>-j</b> <i>name</i></dt> 
 
<dt><b>--section=</b><i>name</i></dt> 
<dd>Display information for section <i>name</i>. This option may be specified multiple times.</dd> 
<dt><b>--map-global-vars</b></dt> 
<dd>Display global variable information. This option only works when the object file is compiled with the debug option. More precisely, it relies on DWARF2 debug information entries. It is useful for tracking the location and type of all global variables in the given object file.</dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--process-links</b></dt> 
<dd>Display the contents of non-debug sections found in separate debuginfo files that are linked to the main file. This option automatically implies the <b>-WK</b> option, and only sections requested by other command line options will be displayed.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--line-numbers</b></dt> 
<dd>Label the display (using debugging information) with the filename and source line numbers corresponding to the object code or relocs shown. Only useful with <b>-d</b>, <b>-D</b>, or <b>-r</b>.</dd> 
<dt><b>-m</b> <i>machine</i></dt> 
 
<dt><b>--architecture=</b><i>machine</i></dt> 
<dd>Specify the architecture to use when disassembling object files. This can be useful when disassembling object files which do not describe architecture information, such as S-records. You can list the available architectures with the <b>-i</b> option. <p>For most architectures it is possible to supply an architecture name and a machine name, separated by a colon. For example <b>foo:bar</b> would refer to the <b>bar</b> machine type in the <b>foo</b> architecture. This can be helpful if objdump has been configured to support multiple architectures.</p> <p>If the target is an ARM architecture then this switch has an additional effect. It restricts the disassembly to only those instructions supported by the architecture specified by <i>machine</i>. If it is necessary to use this switch because the input file does not contain any architecture information, but it is also desired to disassemble all the instructions use <b>-marm</b>.</p> </dd> 
<dt><b>-M</b> <i>options</i></dt> 
 
<dt><b>--disassembler-options=</b><i>options</i></dt> 
<dd>Pass target specific information to the disassembler. Only supported on some targets. If it is necessary to specify more than one disassembler option then multiple <b>-M</b> options can be used or can be placed together into a comma separated list. <p>For ARC, <b>dsp</b> controls the printing of DSP instructions, <b>spfp</b> selects the printing of FPX single precision FP instructions, <b>dpfp</b> selects the printing of FPX double precision FP instructions, <b>quarkse_em</b> selects the printing of special QuarkSE-EM instructions, <b>fpuda</b> selects the printing of double precision assist instructions, <b>fpus</b> selects the printing of FPU single precision FP instructions, while <b>fpud</b> selects the printing of FPU double precision FP instructions. Additionally, one can choose to have all the immediates printed in hexadecimal using <b>hex</b>. By default, the short immediates are printed using the decimal representation, while the long immediate values are printed as hexadecimal.</p> <p><b>cpu=...</b> allows one to enforce a particular ISA when disassembling instructions, overriding the <b>-m</b> value or whatever is in the ELF file. This might be useful to select ARC EM or HS ISA, because architecture is same for those and disassembler relies on private ELF header data to decide if code is for EM or HS. This option might be specified multiple times - only the latest value will be used. Valid values are same as for the assembler <b>-mcpu=...</b> option.</p> <p>If the target is an ARM architecture then this switch can be used to select which register name set is used during disassembler. Specifying <b>-M reg-names-std</b> (the default) will select the register names as used in ARM's instruction set documentation, but with register 13 called 'sp', register 14 called 'lr' and register 15 called 'pc'. Specifying <b>-M reg-names-apcs</b> will select the name set used by the ARM Procedure Call Standard, whilst specifying <b>-M reg-names-raw</b> will just use <b>r</b> followed by the register number.</p> <p>There are also two variants on the APCS register naming scheme enabled by <b>-M reg-names-atpcs</b> and <b>-M reg-names-special-atpcs</b> which use the ARM/Thumb Procedure Call Standard naming conventions. (Either with the normal register names or the special register names).</p> <p>This option can also be used for ARM architectures to force the disassembler to interpret all instructions as Thumb instructions by using the switch <b>--disassembler-options=force-thumb</b>. This can be useful when attempting to disassemble thumb code produced by other compilers.</p> <p>For AArch64 targets this switch can be used to set whether instructions are disassembled as the most general instruction using the <b>-M no-aliases</b> option or whether instruction notes should be generated as comments in the disasssembly using <b>-M notes</b>. In addition the <b>-M</b> <b>annotate</b> option can be used to customise the handling of undefined instructions when disassembling executables and shared libraries. Normally the disassembler will just show the hexadecimal value of tge undefined instruction, but if annotation is enabled it will first try to find a symbol whose value matches the instruction's encoding. If there is a match then the symbol name will be displayed instead. This can be useful when disassembling non-code sections which may contain function and data addresses.</p> <p>For the x86, some of the options duplicate functions of the <b>-m</b> switch, but allow finer grained control.</p> </dd>
</dl> <dl> 
<dt>&quot;x86-64&quot;</dt> 
 
<dt>&quot;i386&quot;</dt> 
 
<dt>&quot;i8086&quot;</dt> 
<dd>Select disassembly for the given architecture.</dd> 
<dt>&quot;intel&quot;</dt> 
 
<dt>&quot;att&quot;</dt> 
<dd>Select between intel syntax mode and AT&amp;T syntax mode.</dd> 
<dt>&quot;amd64&quot;</dt> 
 
<dt>&quot;intel64&quot;</dt> 
<dd>Select between AMD64 ISA and Intel64 ISA.</dd> 
<dt>&quot;intel-mnemonic&quot;</dt> 
 
<dt>&quot;att-mnemonic&quot;</dt> 
<dd>Select between intel mnemonic mode and AT&amp;T mnemonic mode. Note: &quot;intel-mnemonic&quot; implies &quot;intel&quot; and &quot;att-mnemonic&quot; implies &quot;att&quot;.</dd> 
<dt>&quot;addr64&quot;</dt> 
 
<dt>&quot;addr32&quot;</dt> 
 
<dt>&quot;addr16&quot;</dt> 
 
<dt>&quot;data32&quot;</dt> 
 
<dt>&quot;data16&quot;</dt> 
<dd>Specify the default address size and operand size. These five options will be overridden if &quot;x86-64&quot;, &quot;i386&quot; or &quot;i8086&quot; appear later in the option string.</dd> 
<dt>&quot;suffix&quot;</dt> 
<dd>When in AT&amp;T mode and also for a limited set of instructions when in Intel mode, instructs the disassembler to print a mnemonic suffix even when the suffix could be inferred by the operands or, for certain instructions, the execution mode's defaults.</dd> 
<dt>&quot;annotate-immediates&quot;</dt> 
<dd>Display the symbol associated with immediate values, should there be one. Only works on executable binaries and shared libraries, not static object files.</dd>
</dl> <p>For PowerPC, the <b>-M</b> argument <b>raw</b> selects disasssembly of hardware insns rather than aliases. For example, you will see &quot;rlwinm&quot; rather than &quot;clrlwi&quot;, and &quot;addi&quot; rather than &quot;li&quot;. All of the <b>-m</b> arguments for <b>gas</b> that select a CPU are supported. These are: <b>403</b>, <b>405</b>, <b>440</b>, <b>464</b>, <b>476</b>, <b>601</b>, <b>603</b>, <b>604</b>, <b>620</b>, <b>7400</b>, <b>7410</b>, <b>7450</b>, <b>7455</b>, <b>750cl</b>, <b>821</b>, <b>850</b>, <b>860</b>, <b>a2</b>, <b>booke</b>, <b>booke32</b>, <b>cell</b>, <b>com</b>, <b>e200z2</b>, <b>e200z4</b>, <b>e300</b>, <b>e500</b>, <b>e500mc</b>, <b>e500mc64</b>, <b>e500x2</b>, <b>e5500</b>, <b>e6500</b>, <b>efs</b>, <b>power4</b>, <b>power5</b>, <b>power6</b>, <b>power7</b>, <b>power8</b>, <b>power9</b>, <b>power10</b>, <b>power11</b>, <b>ppc</b>, <b>ppc32</b>, <b>ppc64</b>, <b>ppc64bridge</b>, <b>ppcps</b>, <b>pwr</b>, <b>pwr2</b>, <b>pwr4</b>, <b>pwr5</b>, <b>pwr5x</b>, <b>pwr6</b>, <b>pwr7</b>, <b>pwr8</b>, <b>pwr9</b>, <b>pwr10</b>, <b>pwr11</b>, <b>pwrx</b>, <b>titan</b>, <b>vle</b>, and <b>future</b>. <b>32</b> and <b>64</b> modify the default or a prior CPU selection, disabling and enabling 64-bit insns respectively. In addition, <b>altivec</b>, <b>any</b>, <b>lsp</b>, <b>htm</b>, <b>vsx</b>, <b>spe</b> and <b>spe2</b> add capabilities to a previous <i>or later</i> CPU selection. <b>any</b> will disassemble any opcode known to binutils, but in cases where an opcode has two different meanings or different arguments, you may not see the disassembly you expect. If you disassemble without giving a CPU selection, a default will be chosen from information gleaned by BFD from the object files headers, but the result again may not be as you expect.</p>
<p>For RISC-V, the following options are supported:</p>
<dl> 
<dt>&quot;max&quot;</dt> 
<dd>Disassemble without checking architecture string. This is a best effort mode, so for overlapping ISA extensions the first match (possibly incorrect in a given context) will be used to decode the instruction. It's useful, if the ELF file doesn't expose ISA string, preventing automatic ISA subset deduction, and the default fallback ISA string (&quot;rv64gc&quot;) doesn't cover all instructions in the binary.</dd> 
<dt>&quot;numeric&quot;</dt> 
<dd>Print numeric register names, rather than ABI names (e.g., print &quot;x2&quot; instead of &quot;sp&quot;).</dd> 
<dt>&quot;no-aliases&quot;</dt> 
<dd>Disassemble only into canonical instructions. For example, compressed instructions will be represented as such (&quot;addi sp,sp,-128&quot; will be &quot;c.addi16sp sp,-128&quot;).</dd> 
<dt>&quot;priv-spec=<i>SPEC</i>&quot;</dt> 
<dd>Print the CSR according to the chosen privilege spec version (e.g., 1.10, 1.11, 1.12, 1.13).</dd>
</dl> <p>For MIPS, this option controls the printing of instruction mnemonic names and register names in disassembled instructions. Multiple selections from the following may be specified as a comma separated string, and invalid options are ignored:</p>
<dl> 
<dt>&quot;no-aliases&quot;</dt> 
<dd>Print the 'raw' instruction mnemonic instead of some pseudo instruction mnemonic. I.e., print 'daddu' or 'or' instead of 'move', 'sll' instead of 'nop', etc.</dd> 
<dt>&quot;msa&quot;</dt> 
<dd>Disassemble MSA instructions.</dd> 
<dt>&quot;virt&quot;</dt> 
<dd>Disassemble the virtualization ASE instructions.</dd> 
<dt>&quot;xpa&quot;</dt> 
<dd>Disassemble the eXtended Physical Address (XPA) ASE instructions.</dd> 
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
</dl> <p>For any of the options listed above, <i>ABI</i> or <i>ARCH</i> may be specified as <b>numeric</b> to have numbers printed rather than names, for the selected types of registers. You can list the available values of <i>ABI</i> and <i>ARCH</i> using the <b>--help</b> option.</p>
<p>For VAX, you can specify function entry addresses with <b>-M</b> <b>entry:0xf00ba</b>. You can use this multiple times to properly disassemble VAX binary files that don't contain symbol tables (like ROM dumps). In these cases, the function entry mask would otherwise be decoded as VAX instructions, which would probably lead the rest of the function being wrongly disassembled.</p> <dl> 
<dt><b>-p</b></dt> 
 
<dt><b>--private-headers</b></dt> 
<dd>Print information that is specific to the object file format. The exact information printed depends upon the object file format. For some object file formats, no additional information is printed.</dd> 
<dt><b>-P</b> <i>options</i></dt> 
 
<dt><b>--private=</b><i>options</i></dt> 
<dd>Print information that is specific to the object file format. The argument <i>options</i> is a comma separated list that depends on the format (the lists of options is displayed with the help). <p>For XCOFF, the available options are:</p> </dd>
</dl> <dl> 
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

</dl> <p>For PE, the available options are:</p>
<dl> 
<dt>&quot;header&quot;</dt> 
 
<dt>&quot;sections&quot;</dt> 

</dl> <p>Not all object formats support this option. In particular the ELF format does not use it.</p> <dl> 
<dt><b>-r</b></dt> 
 
<dt><b>--reloc</b></dt> 
<dd>Print the relocation entries of the file. If used with <b>-d</b> or <b>-D</b>, the relocations are printed interspersed with the disassembly.</dd> 
<dt><b>-R</b></dt> 
 
<dt><b>--dynamic-reloc</b></dt> 
<dd>Print the dynamic relocation entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries. As for <b>-r</b>, if used with <b>-d</b> or <b>-D</b>, the relocations are printed interspersed with the disassembly. <p>Note: <b>objdump</b> does not support displaying RELR type relocations. These can be displayed by the <b>readelf</b> program.</p> </dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--full-contents</b></dt> 
<dd>Display the full contents of sections, often used in combination with <b>-j</b> to request specific sections. By default all non-empty non-bss sections are displayed. By default any compressed section will be displayed in its compressed form. In order to see the contents in a decompressed form add the <b>-Z</b> option to the command line.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--source</b></dt> 
<dd>Display source code intermixed with disassembly, if possible. Implies <b>-d</b>.</dd> 
<dt><b>--show-all-symbols</b></dt> 
<dd>When disassembling, show all the symbols that match a given address, not just the first one.</dd> 
<dt><b>--source-comment[=</b><i>txt</i><b>]</b></dt> 
<dd>Like the <b>-S</b> option, but all source code lines are displayed with a prefix of <i>txt</i>. Typically <i>txt</i> will be a comment string which can be used to distinguish the assembler code from the source code. If <i>txt</i> is not provided then a default string of <i>&quot;# &quot;</i> (hash followed by a space), will be used.</dd> 
<dt><b>--prefix=</b><i>prefix</i></dt> 
<dd>Specify <i>prefix</i> to add to the absolute paths when used with <b>-S</b>.</dd> 
<dt><b>--prefix-strip=</b><i>level</i></dt> 
<dd>Indicate how many initial directory names to strip off the hardwired absolute paths. It has no effect without <b>--prefix=</b><i>prefix</i>.</dd> 
<dt><b>--show-raw-insn</b></dt> 
<dd>When disassembling instructions, print the instruction in hex as well as in symbolic form. This is the default except when <b>--prefix-addresses</b> is used.</dd> 
<dt><b>--no-show-raw-insn</b></dt> 
<dd>When disassembling instructions, do not print the instruction bytes. This is the default when <b>--prefix-addresses</b> is used.</dd> 
<dt><b>--insn-width=</b><i>width</i></dt> 
<dd>Display <i>width</i> bytes on a single line when disassembling instructions.</dd> 
<dt><b>--visualize-jumps[=color|=extended-color|=off]</b></dt> 
<dd>Visualize jumps that stay inside a function by drawing ASCII art between the start and target addresses. The optional <b>=color</b> argument adds color to the output using simple terminal colors. Alternatively the <b>=extended-color</b> argument will add color using 8bit colors, but these might not work on all terminals. <p>If it is necessary to disable the <b>visualize-jumps</b> option after it has previously been enabled then use <b>visualize-jumps=off</b>.</p> </dd> 
<dt><b>--disassembler-color=off</b></dt> 
 
<dt><b>--disassembler-color=terminal</b></dt> 
 
<dt><b>--disassembler-color=on|color|colour</b></dt> 
 
<dt><b>--disassembler-color=extended|extended-color|extended-colour</b></dt> 
<dd>Enables or disables the use of colored syntax highlighting in disassembly output. The default behaviour is determined via a configure time option. Note, not all architectures support colored syntax highlighting, and depending upon the terminal used, colored output may not actually be legible. <p>The <b>on</b> argument adds colors using simple terminal colors.</p> <p>The <b>terminal</b> argument does the same, but only if the output device is a terminal.</p> <p>The <b>extended-color</b> argument is similar to the <b>on</b> argument, but it uses 8-bit colors. These may not work on all terminals.</p> <p>The <b>off</b> argument disables colored disassembly.</p> </dd> 
<dt><b>-W[lLiaprmfFsoORtUuTgAckK]</b></dt> 
 
<dt><b>--dwarf[=rawline,=decodedline,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=str-offsets,=loc,=Ranges,=pubtypes,=trace_info,=trace_abbrev,=trace_aranges,=gdb_index,=addr,=cu_index,=links,=follow-links]</b></dt> 
<dd>Displays the contents of the DWARF debug sections in the file, if any are present. Compressed debug sections are automatically decompressed (temporarily) before they are displayed. If one or more of the optional letters or words follows the switch then only those type(s) of data will be dumped. The letters and words refer to the following information:</dd>
</dl> <dl> 
<dt>&quot;a&quot;</dt> 
 
<dt>&quot;=abbrev&quot;</dt> 
<dd>Displays the contents of the <b>.debug_abbrev</b> section.</dd> 
<dt>&quot;A&quot;</dt> 
 
<dt>&quot;=addr&quot;</dt> 
<dd>Displays the contents of the <b>.debug_addr</b> section.</dd> 
<dt>&quot;c&quot;</dt> 
 
<dt>&quot;=cu_index&quot;</dt> 
<dd>Displays the contents of the <b>.debug_cu_index</b> and/or <b>.debug_tu_index</b> sections.</dd> 
<dt>&quot;f&quot;</dt> 
 
<dt>&quot;=frames&quot;</dt> 
<dd>Display the raw contents of a <b>.debug_frame</b> section.</dd> 
<dt>&quot;F&quot;</dt> 
 
<dt>&quot;=frames-interp&quot;</dt> 
<dd>Display the interpreted contents of a <b>.debug_frame</b> section.</dd> 
<dt>&quot;g&quot;</dt> 
 
<dt>&quot;=gdb_index&quot;</dt> 
<dd>Displays the contents of the <b>.gdb_index</b> and/or <b>.debug_names</b> sections.</dd> 
<dt>&quot;i&quot;</dt> 
 
<dt>&quot;=info&quot;</dt> 
<dd>Displays the contents of the <b>.debug_info</b> section. Note: the output from this option can also be restricted by the use of the <b>--dwarf-depth</b> and <b>--dwarf-start</b> options.</dd> 
<dt>&quot;k&quot;</dt> 
 
<dt>&quot;=links&quot;</dt> 
<dd>Displays the contents of the <b>.gnu_debuglink</b>, <b>.gnu_debugaltlink</b> and <b>.debug_sup</b> sections, if any of them are present. Also displays any links to separate dwarf object files (dwo), if they are specified by the DW_AT_GNU_dwo_name or DW_AT_dwo_name attributes in the <b>.debug_info</b> section.</dd> 
<dt>&quot;K&quot;</dt> 
 
<dt>&quot;=follow-links&quot;</dt> 
<dd>Display the contents of any selected debug sections that are found in linked, separate debug info file(s). This can result in multiple versions of the same debug section being displayed if it exists in more than one file. <p>In addition, when displaying DWARF attributes, if a form is found that references the separate debug info file, then the referenced contents will also be displayed.</p> <p>Note - in some distributions this option is enabled by default. It can be disabled via the <b>N</b> debug option. The default can be chosen when configuring the binutils via the <b>--enable-follow-debug-links=yes</b> or <b>--enable-follow-debug-links=no</b> options. If these are not used then the default is to enable the following of debug links.</p> <p>Note - if support for the debuginfod protocol was enabled when the binutils were built then this option will also include an attempt to contact any debuginfod servers mentioned in the <i>DEBUGINFOD_URLS</i> environment variable. This could take some time to resolve. This behaviour can be disabled via the <b>=do-not-use-debuginfod</b> debug option.</p> </dd> 
<dt>&quot;N&quot;</dt> 
 
<dt>&quot;=no-follow-links&quot;</dt> 
<dd>Disables the following of links to separate debug info files.</dd> 
<dt>&quot;D&quot;</dt> 
 
<dt>&quot;=use-debuginfod&quot;</dt> 
<dd>Enables contacting debuginfod servers if there is a need to follow debug links. This is the default behaviour.</dd> 
<dt>&quot;E&quot;</dt> 
 
<dt>&quot;=do-not-use-debuginfod&quot;</dt> 
<dd>Disables contacting debuginfod servers when there is a need to follow debug links.</dd> 
<dt>&quot;l&quot;</dt> 
 
<dt>&quot;=rawline&quot;</dt> 
<dd>Displays the contents of the <b>.debug_line</b> section in a raw format.</dd> 
<dt>&quot;L&quot;</dt> 
 
<dt>&quot;=decodedline&quot;</dt> 
<dd>Displays the interpreted contents of the <b>.debug_line</b> section.</dd> 
<dt>&quot;m&quot;</dt> 
 
<dt>&quot;=macro&quot;</dt> 
<dd>Displays the contents of the <b>.debug_macro</b> and/or <b>.debug_macinfo</b> sections.</dd> 
<dt>&quot;o&quot;</dt> 
 
<dt>&quot;=loc&quot;</dt> 
<dd>Displays the contents of the <b>.debug_loc</b> and/or <b>.debug_loclists</b> sections.</dd> 
<dt>&quot;O&quot;</dt> 
 
<dt>&quot;=str-offsets&quot;</dt> 
<dd>Displays the contents of the <b>.debug_str_offsets</b> section.</dd> 
<dt>&quot;p&quot;</dt> 
 
<dt>&quot;=pubnames&quot;</dt> 
<dd>Displays the contents of the <b>.debug_pubnames</b> and/or <b>.debug_gnu_pubnames</b> sections.</dd> 
<dt>&quot;r&quot;</dt> 
 
<dt>&quot;=aranges&quot;</dt> 
<dd>Displays the contents of the <b>.debug_aranges</b> section.</dd> 
<dt>&quot;R&quot;</dt> 
 
<dt>&quot;=Ranges&quot;</dt> 
<dd>Displays the contents of the <b>.debug_ranges</b> and/or <b>.debug_rnglists</b> sections.</dd> 
<dt>&quot;s&quot;</dt> 
 
<dt>&quot;=str&quot;</dt> 
<dd>Displays the contents of the <b>.debug_str</b>, <b>.debug_line_str</b> and/or <b>.debug_str_offsets</b> sections.</dd> 
<dt>&quot;t&quot;</dt> 
 
<dt>&quot;=pubtype&quot;</dt> 
<dd>Displays the contents of the <b>.debug_pubtypes</b> and/or <b>.debug_gnu_pubtypes</b> sections.</dd> 
<dt>&quot;T&quot;</dt> 
 
<dt>&quot;=trace_aranges&quot;</dt> 
<dd>Displays the contents of the <b>.trace_aranges</b> section.</dd> 
<dt>&quot;u&quot;</dt> 
 
<dt>&quot;=trace_abbrev&quot;</dt> 
<dd>Displays the contents of the <b>.trace_abbrev</b> section.</dd> 
<dt>&quot;U&quot;</dt> 
 
<dt>&quot;=trace_info&quot;</dt> 
<dd>Displays the contents of the <b>.trace_info</b> section.</dd>
</dl> <p>Note: displaying the contents of <b>.debug_static_funcs</b>, <b>.debug_static_vars</b> and <b>debug_weaknames</b> sections is not currently supported.</p> <dl> 
<dt><b>--dwarf-depth=</b><i>n</i></dt> 
<dd>Limit the dump of the &quot;.debug_info&quot; section to <i>n</i> children. This is only useful with <b>--debug-dump=info</b>. The default is to print all DIEs; the special value 0 for <i>n</i> will also have this effect. <p>With a non-zero value for <i>n</i>, DIEs at or deeper than <i>n</i> levels will not be printed. The range for <i>n</i> is zero-based.</p> </dd> 
<dt><b>--dwarf-start=</b><i>n</i></dt> 
<dd>Print only DIEs beginning with the DIE numbered <i>n</i>. This is only useful with <b>--debug-dump=info</b>. <p>If specified, this option will suppress printing of any header information and all DIEs before the DIE numbered <i>n</i>. Only siblings and children of the specified DIE will be printed.</p> <p>This can be used in conjunction with <b>--dwarf-depth</b>.</p> </dd> 
<dt><b>--dwarf-check</b></dt> 
<dd>Enable additional checks for consistency of Dwarf information.</dd> 
<dt><b>--debug-dir=</b><b><i>dir</i></b></dt> 
<dd>Search <i>dir</i> when looking for separate debug info files.</dd> 
<dt><b>--ctf[=</b><i>section</i><b>]</b></dt> 
<dd>Display the contents of the specified CTF section. CTF sections themselves contain many subsections, all of which are displayed in order. <p>By default, display the name of the section named <i>.ctf</i>, which is the name emitted by <b>ld</b>.</p> </dd> 
<dt><b>--ctf-parent=</b><i>member</i></dt> 
<dd>If the CTF section contains ambiguously-defined types, it will consist of an archive of many CTF dictionaries, all inheriting from one dictionary containing unambiguous types. This member is by default named <i>.ctf</i>, like the section containing it, but it is possible to change this name using the &quot;ctf_link_set_memb_name_changer&quot; function at link time. When looking at CTF archives that have been created by a linker that uses the name changer to rename the parent archive member, <b>--ctf-parent</b> can be used to specify the name used for the parent.</dd> 
<dt><b>--ctf-parent-section=</b><i>section</i></dt> 
<dd>This option lets you pick a completely different section for the CTF parent dictionary containing unambiguous types than for the child dictionaries that contain the ambiguous remainder. The linker does not emit ELF objects structured like this, but some third-party linkers may. It's also convenient to inspect CTF written out as multiple raw files to compose them with objcopy, which can put them in different ELF sections but not in different members of a single CTF dict.</dd> 
<dt><b>--sframe[=</b><i>section</i><b>]</b></dt> 
<dd>Display the contents of the specified SFrame section. <p>By default, display the name of the section named <i>.sframe</i>, which is the name emitted by <b>ld</b>.</p> </dd> 
<dt><b>-G</b></dt> 
 
<dt><b>--stabs</b></dt> 
<dd>Display the full contents of any sections requested. Display the contents of the .stab and .stab.index and .stab.excl sections from an ELF file. This is only useful on systems (such as Solaris 2.0) in which &quot;.stab&quot; debugging symbol-table entries are carried in an ELF section. In most other file formats, debugging symbol-table entries are interleaved with linkage symbols, and are visible in the <b>--syms</b> output.</dd> 
<dt><b>--start-address=</b><i>address</i></dt> 
<dd>Start displaying data at the specified address. This affects the output of the <b>-d</b>, <b>-r</b> and <b>-s</b> options.</dd> 
<dt><b>--stop-address=</b><i>address</i></dt> 
<dd>Stop displaying data at the specified address. This affects the output of the <b>-d</b>, <b>-r</b> and <b>-s</b> options.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--syms</b></dt> 
<dd>Print the symbol table entries of the file. This is similar to the information provided by the <b>nm</b> program, although the display format is different. The format of the output depends upon the format of the file being dumped, but there are two main types. One looks like this:  <pre>        [  4](sec  3)(fl 0x00)(ty   0)(scl   3) (nx 1) 0x00000000 .bss
        [  6](sec  1)(fl 0x00)(ty   0)(scl   2) (nx 0) 0x00000000 fred
    </pre> <p>where the number inside the square brackets is the number of the entry in the symbol table, the <i>sec</i> number is the section number, the <i>fl</i> value are the symbol's flag bits, the <i>ty</i> number is the symbol's type, the <i>scl</i> number is the symbol's storage class and the <i>nx</i> value is the number of auxiliary entries associated with the symbol. The last two fields are the symbol's value and its name.</p> <p>The other common output format, usually seen with ELF based files, looks like this:</p>  <pre>        00000000 l    d  .bss   00000000 .bss
        00000000 g       .text  00000000 fred
    </pre> <p>Here the first number is the symbol's value (sometimes referred to as its address). The next field is actually a set of characters and spaces indicating the flag bits that are set on the symbol. These characters are described below. Next is the section with which the symbol is associated or <i>*ABS*</i> if the section is absolute (ie not connected with any section), or <i>*UND*</i> if the section is referenced in the file being dumped, but not defined there.</p> <p>After the section name comes another field, a number, which for common symbols is the alignment and for other symbol is the size. Finally the symbol's name is displayed.</p> <p>The flag characters are divided into 7 groups as follows:</p> </dd>
</dl> <dl> 
<dt>&quot;l&quot;</dt> 
 
<dt>&quot;g&quot;</dt> 
 
<dt>&quot;u&quot;</dt> 
 
<dt>&quot;!&quot;</dt> 
<dd>The symbol is a local (l), global (g), unique global (u), neither global nor local (a space) or both global and local (!). A symbol can be neither local or global for a variety of reasons, e.g., because it is used for debugging, but it is probably an indication of a bug if it is ever both local and global. Unique global symbols are a GNU extension to the standard set of ELF symbol bindings. For such a symbol the dynamic linker will make sure that in the entire process there is just one symbol with this name and type in use.</dd> 
<dt>&quot;w&quot;</dt> 
<dd>The symbol is weak (w) or strong (a space).</dd> 
<dt>&quot;C&quot;</dt> 
<dd>The symbol denotes a constructor (C) or an ordinary symbol (a space).</dd> 
<dt>&quot;W&quot;</dt> 
<dd>The symbol is a warning (W) or a normal symbol (a space). A warning symbol's name is a message to be displayed if the symbol following the warning symbol is ever referenced.</dd> 
<dt>&quot;I&quot;</dt> 
 
<dt>&quot;i&quot;</dt> 
<dd>The symbol is an indirect reference to another symbol (I), a function to be evaluated during reloc processing (i) or a normal symbol (a space).</dd> 
<dt>&quot;d&quot;</dt> 
 
<dt>&quot;D&quot;</dt> 
<dd>The symbol is a debugging symbol (d) or a dynamic symbol (D) or a normal symbol (a space).</dd> 
<dt>&quot;F&quot;</dt> 
 
<dt>&quot;f&quot;</dt> 
 
<dt>&quot;O&quot;</dt> 
<dd>The symbol is the name of a function (F) or a file (f) or an object (O) or just a normal symbol (a space).</dd>
</dl> 
<dl> 
<dt><b>-T</b></dt> 
 
<dt><b>--dynamic-syms</b></dt> 
<dd>Print the dynamic symbol table entries of the file. This is only meaningful for dynamic objects, such as certain types of shared libraries. This is similar to the information provided by the <b>nm</b> program when given the <b>-D</b> (<b>--dynamic</b>) option. <p>The output format is similar to that produced by the <b>--syms</b> option, except that an extra field is inserted before the symbol's name, giving the version information associated with the symbol. If the version is the default version to be used when resolving unversioned references to the symbol then it's displayed as is, otherwise it's put into parentheses.</p> </dd> 
<dt><b>--special-syms</b></dt> 
<dd>When displaying symbols include those which the target considers to be special in some way and which would not normally be of interest to the user.</dd> 
<dt><b>-U</b> <i>[d|i|l|e|x|h]</i></dt> 
 
<dt><b>--unicode=</b><i>[default|invalid|locale|escape|hex|highlight]</i></dt> 
<dd>Controls the display of UTF-8 encoded multibyte characters in strings. The default (<b>--unicode=default</b>) is to give them no special treatment. The <b>--unicode=locale</b> option displays the sequence in the current locale, which may or may not support them. The options <b>--unicode=hex</b> and <b>--unicode=invalid</b> display them as hex byte sequences enclosed by either angle brackets or curly braces. <p>The <b>--unicode=escape</b> option displays them as escape sequences (<i>\uxxxx</i>) and the <b>--unicode=highlight</b> option displays them as escape sequences highlighted in red (if supported by the output device). The colouring is intended to draw attention to the presence of unicode sequences where they might not be expected.</p> </dd> 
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
<dt><b>-Z</b></dt> 
 
<dt><b>--decompress</b></dt> 
<dd>The <b>-Z</b> option is meant to be used in conunction with the <b>-s</b> option. It instructs <b>objdump</b> to decompress any compressed sections before displaying their contents.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nm/">nm</a></b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
