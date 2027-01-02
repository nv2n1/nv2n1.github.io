---
title: "eu-readelf(1)"
name: "eu-readelf"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eu-readelf/"
description: "eu-readelf – Displays information about ELF files."
---

<p>eu-readelf – Displays information about ELF files.</p> <h2>SYNOPSIS</h2>
<pre><code>eu-readelf [-a|--all]
[-h|--file-header]
[-l|--program-headers|--segments]
[-S|--section-headers|--sections]
[-g|--section-groups]
[-e|--exception]
[--syms|-s|--symbols [section name] ]
[--dyn-syms]
[-n|--notes [section name] ]
[-r|--relocs]
[-d|--dynamic]
[-V|--version-info]
[-A|--arch-specific]
[-x &lt;number or name&gt;|--hex-dump=&lt;number or name&gt;]
[-p &lt;number or name&gt;|--string-dump=&lt;number or name&gt;]
[-z|--decompress]
[-c|--archive-index]
[--dwarf-skeleton &lt;file&gt; ]
[--elf-section [section] ]
[-w|
--debug-dump[=line,=decodedline,=info,=info+,=abbrev,=pubnames,=aranges,=macro,=frames,=str,=loc,=ranges,=gdb_index,=addr]]
[-I|--histogram]
[-v|--version]
[-W|--wide]
[-H|--help]
elffile...</code></pre><h2>DESCRIPTION</h2>
<p><b>eu-readelf</b> displays information about one or more ELF format object files. The options control what particular information to display.</p>
<p><i>elffile</i>... are the object files to be examined. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.</p>
<p>This program performs a similar function to <b>objdump</b> but it goes into more detail and it exists independently of the BFD library, so if there is a bug in BFD then readelf will not be affected.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent. At least one option in addition to <b>-v</b> or <b>-H</b> must be given.</p> <h3>ELF Input Selection</h3>
<dl> 
<dt><b>--dwarf-skeleton &lt;file&gt;</b></dt> 
<dd>Used with -w to find the skeleton Compile Units in FILE associated with the Split Compile units in a .dwo input file.</dd> 
<dt><b>--elf-section [section]</b></dt> 
<dd>Use the named SECTION (default .gnu_debugdata) as (compressed) ELF input data</dd>
</dl> <h3>ELF Output Selection</h3>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all</b></dt> 
<dd>Equivalent to specifying <b>--file-header</b>, <b>--program-headers</b>, <b>--sections</b>, <b>--symbols</b>, <b>--relocs</b>, <b>--dynamic</b>, <b>--notes</b>, <b>--version-info</b>, <b>--arch-specific</b>, <b>--section-groups</b> and <b>--histogram</b>.  </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--file-header</b></dt> 
<dd>Displays the information contained in the ELF header at the start of the file.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--program-headers</b></dt> 
 
<dt><b>--segments</b></dt> 
<dd>Displays the information contained in the file's segment headers, if it has any.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--sections</b></dt> 
 
<dt><b>--section-headers</b></dt> 
<dd>Displays the information contained in the file's section headers, if it has any.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--section-groups</b></dt> 
<dd>Displays the information contained in the file's section groups, if it has any.</dd> 
<dt><b>-I</b></dt> 
 
<dt><b>--histogram</b></dt> 
<dd>Display a histogram of bucket list lengths when displaying the contents of the symbol tables.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--syms</b></dt> 
 
<dt><b>--symbols</b> [section name]</dt> 
<dd>Displays the entries in symbol table section of the file, if it has one. If a symbol has version information associated with it then this is displayed as well. The version string is displayed as a suffix to the symbol name, preceded by an @ character. For example <b>foo@VER_1</b>. If the version is the default version to be used when resolving unversioned references to the symbol then it is displayed as a suffix preceded by two @ characters. For example <b>foo@@VER_2</b>.</dd> 
<dt><b>--dyn-syms</b></dt> 
<dd>Display (only) the dynamic symbol table.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--exception</b></dt> 
<dd>Display sections for exception handling.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--notes [section name]</b></dt> 
<dd>Displays the contents of the NOTE segments and/or sections, if any.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--relocs</b></dt> 
<dd>Displays the contents of the file's relocation section, if it has one.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--dynamic</b></dt> 
<dd>Displays the contents of the file's dynamic section, if it has one.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version-info</b></dt> 
<dd>Displays the contents of the version sections in the file, it they exist.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--arch-specific</b></dt> 
<dd>Displays architecture-specific information in the file, if there is any.</dd>
</dl> <h3>Additional output selection</h3>
<dl> 
<dt><b>-x &lt;name&gt;</b></dt> 
 
<dt><b>--hex-dump=&lt;name&gt;</b></dt> 
<dd>Displays the contents of the indicated section name as a hexadecimal bytes.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--debug-dump[=decodedline,=info,=info+,=abbrev,=pubnames,=aranges,=macro,=frames,=str,=loc,=ranges,=gdb_index,=addr]</b></dt> 
<dd>Displays the contents of the DWARF debug sections in the file, if any are present. Compressed debug sections are automatically decompressed (temporarily) before they are displayed. If one or more of the optional letters or words follows the switch then only those type(s) of data will be dumped. The letters and words refer to the following information:</dd>
</dl> <dl> 
<dt>&quot;=abbrev&quot;</dt> 
<dd>Displays the contents of the <b>.debug_abbrev</b> section.</dd> 
<dt>&quot;=addr&quot;</dt> 
<dd>Displays the contents of the <b>.debug_addr</b> section.</dd> 
<dt>&quot;=frames&quot;</dt> 
<dd>Display the raw contents of a <b>.debug_frame</b> section.</dd> 
<dt>&quot;=gdb_index&quot;</dt> 
<dd>Displays the contents of the <b>.gdb_index</b> and/or <b>.debug_names</b> sections.</dd> 
<dt>&quot;=info&quot;</dt> 
<dd>Displays the contents of the <b>.debug_info</b> section.</dd> 
<dt>&quot;=info+&quot;</dt> 
<dd>Displays the contents of the <b>.debug_info</b> section, plus any skeleton unit will be immediately followed by the corresponding split compile unit (from the .dwo file). To show the difference between &quot;regular&quot; CUs and split CUs print offsets and references between { and } instead of [ and ].</dd> 
<dt>&quot;=decodedline&quot;</dt> 
<dd>Displays the interpreted contents of the <b>.debug_line</b> section.</dd> 
<dt>&quot;=macro&quot;</dt> 
<dd>Displays the contents of the <b>.debug_macro</b> and/or <b>.debug_macinfo</b> sections.</dd> 
<dt>&quot;=loc&quot;</dt> 
<dd>Displays the contents of the <b>.debug_loc</b> and/or <b>.debug_loclists</b> sections.</dd> 
<dt>&quot;=pubnames&quot;</dt> 
<dd>Displays the contents of the <b>.debug_pubnames</b> and/or <b>.debug_gnu_pubnames</b> sections.</dd> 
<dt>&quot;=aranges&quot;</dt> 
<dd>Displays the contents of the <b>.debug_aranges</b> section.</dd> 
<dt>&quot;=ranges&quot;</dt> 
<dd>Displays the contents of the <b>.debug_ranges</b> and/or <b>.debug_rnglists</b> sections.</dd> 
<dt>&quot;=str&quot;</dt> 
<dd>Displays the contents of the <b>.debug_str</b>, <b>.debug_line_str</b> and/or <b>.debug_str_offsets</b> sections.</dd>
</dl> <p>Note: displaying the contents of <b>.debug_static_funcs</b>, <b>.debug_static_vars</b> and <b>debug_weaknames</b> sections is not currently supported.</p> <dl> 
<dt><b>-p &lt;number or name&gt;</b></dt> 
 
<dt><b>--string-dump=&lt;number or name&gt;</b></dt> 
<dd>Displays the contents of the indicated section as printable strings. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--archive-index</b></dt> 
<dd>Displays the file symbol index information contained in the header part of binary archives. Performs the same function as the <b>t</b> command to <b>ar</b>, but without using the BFD library.</dd>
</dl> <h3>Output control</h3>
<dl> 
<dt><b>-z</b></dt> 
 
<dt><b>--decompress</b></dt> 
<dd>Requests that the section(s) being dumped by <b>x</b>, <b>R</b> or <b>p</b> options are decompressed before being displayed. If the section(s) are not compressed then they are displayed as is.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number of eu-readelf.</dd> 
<dt><b>-W</b></dt> 
 
<dt><b>--wide</b></dt> 
<dd>Ignored for compatibility (lines always wide).</dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display the command line options understood by <b>eu-readelf</b>.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1) and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2018 Free Software Foundation, Inc.</p>
<p>Copyright (c) 2019 Red Hat Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
