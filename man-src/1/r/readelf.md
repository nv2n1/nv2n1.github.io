---

title: "readelf(1)"
name: "readelf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readelf/"
description: "readelf – display information about ELF files"
---

<p>readelf – display information about ELF files</p> <h2>SYNOPSIS</h2>
<pre><code>readelf [-a|--all]
  
   [-h|--file-header]
  
   [-l|--program-headers|--segments]
  
   [-S|--section-headers|--sections]
  
   [-g|--section-groups]
  
   [-t|--section-details]
  
   [-e|--headers]
  
   [-s|--syms|--symbols]
  
   [--dyn-syms|--lto-syms]
  
   [--sym-base=[0|8|10|16]]
  
   [--demangle=style|--no-demangle]
  
   [--quiet]
  
   [--recurse-limit|--no-recurse-limit]
  
   [-U method|--unicode=method]
  
   [-X|--extra-sym-info|--no-extra-sym-info]
  
   [-n|--notes]
  
   [-r|--relocs]
  
   [-u|--unwind]
  
   [-d|--dynamic]
  
   [-V|--version-info]
  
   [-A|--arch-specific]
  
   [-D|--use-dynamic]
  
   [-L|--lint|--enable-checks]
  
   [-x &lt;number or name&gt;|--hex-dump=&lt;number or name&gt;]
  
   [-p &lt;number or name&gt;|--string-dump=&lt;number or
    name&gt;]
  
   [-R &lt;number or name&gt;|--relocated-dump=&lt;number or
    name&gt;]
  
   [-j &lt;number or name&gt;|--display-section=&lt;number or
    name&gt;]
  
   [-z|--decompress]
  
   [-c|--archive-index]
  
   [-w|--debug-dump]
  
   [-wa|--debug-dump=abbrev]
  
   [-wA|--debug-dump=addr]
  
   [-wr|--debug-dump=aranges]
  
   [-wc|--debug-dump=cu_index]
  
   [-wL|--debug-dump=decodedline]
  
   [-wf|--debug-dump=frames]
  
   [-wF|--debug-dump=frames-interp]
  
   [-wg|--debug-dump=gdb_index]
  
   [-wi|--debug-dump=info]
  
   [-wk|--debug-dump=links]
  
   [-wo|--debug-dump=loc]
  
   [-wm|--debug-dump=macro]
  
   [-wp|--debug-dump=pubnames]
  
   [-wt|--debug-dump=pubtypes]
  
   [-wR|--debug-dump=Ranges]
  
   [-wl|--debug-dump=rawline]
  
   [-ws|--debug-dump=str]
  
   [-wO|--debug-dump=str-offsets]
  
   [-wu|--debug-dump=trace_abbrev]
  
   [-wT|--debug-dump=trace_aranges]
  
   [-wU|--debug-dump=trace_info]
  
   [-wK|--debug-dump=follow-links]
  
   [-wN|--debug-dump=no-follow-links]
  
   [-wD|--debug-dump=use-debuginfod]
  
   [-wE|--debug-dump=do-not-use-debuginfod]
  
   [--debug-dir=dir]
  
   [-P|--process-links]
  
   [--dwarf-depth=n]
  
   [--dwarf-start=n]
  
   [--ctf=section]
  
   [--ctf-parent=section]
  
   [--ctf-symbols=section]
  
   [--ctf-strings=section]
  
   [--sframe=section]
  
   [-I|--histogram]
  
   [--got-contents]
  
   [-v|--version]
  
   [-W|--wide]
  
   [-T|--silent-truncation]
  
   [-H|--help]
  
   elffile...</code></pre><h2>DESCRIPTION</h2>
<p><b>readelf</b> displays information about one or more ELF format object files. The options control what particular information to display.</p>
<p><i>elffile</i>... are the object files to be examined. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.</p>
<p>This program performs a similar function to <b>objdump</b> but it goes into more detail and it exists independently of the BFD library, so if there is a bug in BFD then readelf will not be affected.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one option besides <b>-v</b> or <b>-H</b> must be given.</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all</b></dt> 
<dd>Equivalent to specifying <b>--file-header</b>, <b>--program-headers</b>, <b>--sections</b>, <b>--symbols</b>, <b>--relocs</b>, <b>--dynamic</b>, <b>--notes</b>, <b>--got-contents</b>, <b>--version-info</b>, <b>--arch-specific</b>, <b>--unwind</b>, <b>--section-groups</b> and <b>--histogram</b>. <p>Note - this option does not enable <b>--use-dynamic</b> itself, so if that option is not present on the command line then dynamic symbols and dynamic relocs will not be displayed.</p> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--file-header</b></dt> 
<dd>Displays the information contained in the ELF header at the start of the file.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--program-headers</b></dt> 
 
<dt><b>--segments</b></dt> 
<dd>Displays the information contained in the file's segment headers, if it has any.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress &quot;no symbols&quot; diagnostic.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--sections</b></dt> 
 
<dt><b>--section-headers</b></dt> 
<dd>Displays the information contained in the file's section headers, if it has any.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--section-groups</b></dt> 
<dd>Displays the information contained in the file's section groups, if it has any.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--section-details</b></dt> 
<dd>Displays the detailed section information. Implies <b>-S</b>.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--symbols</b></dt> 
 
<dt><b>--syms</b></dt> 
<dd>Displays the entries in symbol table section of the file, if it has one. If a symbol has version information associated with it then this is displayed as well. The version string is displayed as a suffix to the symbol name, preceded by an @ character. For example <b>foo@VER_1</b>. If the version is the default version to be used when resolving unversioned references to the symbol then it is displayed as a suffix preceded by two @ characters. For example <b>foo@@VER_2</b>.</dd> 
<dt><b>--dyn-syms</b></dt> 
<dd>Displays the entries in dynamic symbol table section of the file, if it has one. The output format is the same as the format used by the <b>--syms</b> option.</dd> 
<dt><b>--lto-syms</b></dt> 
<dd>Displays the contents of any LTO symbol tables in the file.</dd> 
<dt><b>--sym-base=[0|8|10|16]</b></dt> 
<dd>Forces the size field of the symbol table to use the given base. Any unrecognized options will be treated as <b>0</b>. <b>--sym-base=0</b> represents the default and legacy behaviour. This will output sizes as decimal for numbers less than 100000. For sizes 100000 and greater hexadecimal notation will be used with a 0x prefix. <b>--sym-base=8</b> will give the symbol sizes in octal. <b>--sym-base=10</b> will always give the symbol sizes in decimal. <b>--sym-base=16</b> will always give the symbol sizes in hexadecimal with a 0x prefix.</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--demangle[=</b><i>style</i><b>]</b></dt> 
<dd>Decode (<i>demangle</i>) low-level symbol names into user-level names. This makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle low-level symbol names. This is the default.</dd> 
<dt><b>--recurse-limit</b></dt> 
 
<dt><b>--no-recurse-limit</b></dt> 
 
<dt><b>--recursion-limit</b></dt> 
 
<dt><b>--no-recursion-limit</b></dt> 
<dd>Enables or disables a limit on the amount of recursion performed whilst demangling strings. Since the name mangling formats allow for an infinite level of recursion it is possible to create strings whose decoding will exhaust the amount of stack space available on the host machine, triggering a memory fault. The limit tries to prevent this from happening by restricting recursion to 2048 levels of nesting. <p>The default is for this limit to be enabled, but disabling it may be necessary in order to demangle truly complicated names. Note however that if the recursion limit is disabled then stack exhaustion is possible and any bug reports about such an event will be rejected.</p> </dd> 
<dt><b>-U</b> <i>[d|i|l|e|x|h]</i></dt> 
 
<dt><b>--unicode=[default|invalid|locale|escape|hex|highlight]</b></dt> 
<dd>Controls the display of non-ASCII characters in identifier names. The default (<b>--unicode=locale</b> or <b>--unicode=default</b>) is to treat them as multibyte characters and display them in the current locale. All other versions of this option treat the bytes as UTF-8 encoded values and attempt to interpret them. If they cannot be interpreted or if the <b>--unicode=invalid</b> option is used then they are displayed as a sequence of hex bytes, encloses in curly parethesis characters. <p>Using the <b>--unicode=escape</b> option will display the characters as as unicode escape sequences (<i>\uxxxx</i>). Using the <b>--unicode=hex</b> will display the characters as hex byte sequences enclosed between angle brackets.</p> <p>Using the <b>--unicode=highlight</b> will display the characters as unicode escape sequences but it will also highlighted them in red, assuming that colouring is supported by the output device. The colouring is intended to draw attention to the presence of unicode sequences when they might not be expected.</p> </dd> 
<dt><b>-X</b></dt> 
 
<dt><b>--extra-sym-info</b></dt> 
<dd>When displaying details of symbols, include extra information not normally presented. Currently this just adds the name of the section referenced by the symbol's index field, if there is one. In the future more information may be displayed when this option is enabled. <p>Enabling this option effectively enables the <b>--wide</b> option as well, at least when displaying symbol information.</p> </dd> 
<dt><b>--no-extra-sym-info</b></dt> 
<dd>Disables the effect of the <b>--extra-sym-info</b> option. This is the default.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--headers</b></dt> 
<dd>Display all the headers in the file. Equivalent to <b>-h -l -S</b>.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--notes</b></dt> 
<dd>Displays the contents of the NOTE segments and/or sections, if any.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--relocs</b></dt> 
<dd>Displays the contents of the file's relocation section, if it has one.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unwind</b></dt> 
<dd>Displays the contents of the file's unwind section, if it has one. Only the unwind sections for IA64 ELF files, as well as ARM unwind tables (&quot;.ARM.exidx&quot; / &quot;.ARM.extab&quot;) are currently supported. If support is not yet implemented for your architecture you could try dumping the contents of the <i>.eh_frames</i> section using the <b>--debug-dump=frames</b> or <b>--debug-dump=frames-interp</b> options.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--dynamic</b></dt> 
<dd>Displays the contents of the file's dynamic section, if it has one.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version-info</b></dt> 
<dd>Displays the contents of the version sections in the file, if they exist.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--arch-specific</b></dt> 
<dd>Displays architecture-specific information in the file, if there is any.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--use-dynamic</b></dt> 
<dd>When displaying symbols, this option makes <b>readelf</b> use the symbol hash tables in the file's dynamic section, rather than the symbol table sections. <p>When displaying relocations, this option makes <b>readelf</b> display the dynamic relocations rather than the static relocations.</p> </dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--lint</b></dt> 
 
<dt><b>--enable-checks</b></dt> 
<dd>Displays warning messages about possible problems with the file(s) being examined. If used on its own then all of the contents of the file(s) will be examined. If used with one of the dumping options then the warning messages will only be produced for the things being displayed.</dd> 
<dt><b>-x &lt;number or name&gt;</b></dt> 
 
<dt><b>--hex-dump=&lt;number or name&gt;</b></dt> 
<dd>Displays the contents of the indicated section as a hexadecimal bytes. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file. This option can be repeated multiple times on the command line in order to request multiple hex dumps.</dd> 
<dt><b>-R &lt;number or name&gt;</b></dt> 
 
<dt><b>--relocated-dump=&lt;number or name&gt;</b></dt> 
<dd>Displays the contents of the indicated section as a hexadecimal bytes. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file. The contents of the section will be relocated before they are displayed. This option can be repeated multiple times on the command line in order to request multiple relocated dumps.</dd> 
<dt><b>-p &lt;number or name&gt;</b></dt> 
 
<dt><b>--string-dump=&lt;number or name&gt;</b></dt> 
<dd>Displays the contents of the indicated section as printable strings. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file. This option can be repeated multiple times on the command line in order to request multiple string dumps.</dd> 
<dt><b>-j &lt;number or name&gt;</b></dt> 
 
<dt><b>--display-section</b></dt> 
<dd>Displays the contents of the indicated section according to its section header type. Sections containing relocations will be displayed as if the <b>--relocations</b> option had been used, sections contains symbols will be displayed as if the <b>--syms</b> option had been used and so on. <p>A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the input file(s).</p> <p>This option can be repeated multiple times on the command line in order to request multiple section dumps.</p> </dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--decompress</b></dt> 
<dd>Requests that the section(s) being dumped by <b>x</b>, <b>R</b> or <b>p</b> options are decompressed before being displayed. If the section(s) are not compressed then they are displayed as is.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--archive-index</b></dt> 
<dd>Displays the file symbol index information contained in the header part of binary archives. Performs the same function as the <b>t</b> command to <b>ar</b>, but without using the BFD library.</dd> 
<dt><b>-w[lLiaprmfFsOoRtUuTgAckK]</b></dt> 
 
<dt><b>--debug-dump[=rawline,=decodedline,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=str-offsets,=loc,=Ranges,=pubtypes,=trace_info,=trace_abbrev,=trace_aranges,=gdb_index,=addr,=cu_index,=links,=follow-links]</b></dt> 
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
<dt><b>--debug-dir=</b><b><i>dir</i></b></dt> 
<dd>Search <i>dir</i> when looking for separate debug info files.</dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--process-links</b></dt> 
<dd>Display the contents of non-debug sections found in separate debuginfo files that are linked to the main file. This option automatically implies the <b>-wK</b> option, and only sections requested by other command line options will be displayed.</dd> 
<dt><b>--ctf[=</b><i>section</i><b>]</b></dt> 
<dd>Display the contents of the specified CTF section. CTF sections themselves contain many subsections, all of which are displayed in order. <p>By default, display the name of the section named <i>.ctf</i>, which is the name emitted by <b>ld</b>.</p> </dd> 
<dt><b>--ctf-parent=</b><i>member</i></dt> 
<dd>If the CTF section contains ambiguously-defined types, it will consist of an archive of many CTF dictionaries, all inheriting from one dictionary containing unambiguous types. This member is by default named <i>.ctf</i>, like the section containing it, but it is possible to change this name using the &quot;ctf_link_set_memb_name_changer&quot; function at link time. When looking at CTF archives that have been created by a linker that uses the name changer to rename the parent archive member, <b>--ctf-parent</b> can be used to specify the name used for the parent.</dd> 
<dt><b>--ctf-parent-section=</b><i>section</i></dt> 
<dd>This option lets you pick a completely different section for the CTF parent dictionary containing unambiguous types than for the child dictionaries that contain the ambiguous remainder. The linker does not emit ELF objects structured like this, but some third-party linkers may. It's also convenient to inspect CTF written out as multiple raw files to compose them with objcopy, which can put them in different ELF sections but not in different members of a single CTF dict.</dd> 
<dt><b>--ctf-symbols=</b><i>section</i></dt> 
 
<dt><b>--ctf-strings=</b><i>section</i></dt> 
<dd>Specify the name of another section from which the CTF file can inherit strings and symbols. By default, the &quot;.symtab&quot; and its linked string table are used. <p>If either of <b>--ctf-symbols</b> or <b>--ctf-strings</b> is specified, the other must be specified as well.</p> </dd> 
<dt><b>--got-contents</b></dt> 
<dd>Displays the contents of the file's Global Offset Table (GOT) sections, if it has any. For MIPS, this option is similar to <b>--arch-specific</b>, but it only displays the GOT related contents and it is ignored when <b>--arch-specific</b> is used.</dd> 
<dt><b>-I</b></dt> 
 
<dt><b>--histogram</b></dt> 
<dd>Display a histogram of bucket list lengths when displaying the contents of the symbol tables.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of readelf.</dd> 
<dt><b>-W</b></dt> 
 
<dt><b>--wide</b></dt> 
<dd>Don't break output lines to fit into 80 columns. By default <b>readelf</b> breaks section header and segment listing lines for 64-bit ELF files, so that they fit into 80 columns. This option causes <b>readelf</b> to print each section header resp. each segment one a single line, which is far more readable on terminals wider than 80 columns.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--silent-truncation</b></dt> 
<dd>Normally when readelf is displaying a symbol name, and it has to truncate the name to fit into an 80 column display, it will add a suffix of &quot;[...]&quot; to the name. This command line option disables this behaviour, allowing 5 more characters of the name to be displayed and restoring the old behaviour of readelf (prior to release 2.35).</dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display the command-line options understood by <b>readelf</b>.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
