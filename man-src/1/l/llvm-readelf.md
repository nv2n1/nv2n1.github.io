---
title: "llvm-readelf(1)"
name: "llvm-readelf"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-readelf/"
description: "llvm-readelf – GNU-style LLVM Object Reader"
---

<p>llvm-readelf – GNU-style LLVM Object Reader</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-readelf [options] [input…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-readelf</b> tool displays low-level format-specific information about one or more object files.</p>
<p>If <b>input</b> is “<b>-</b>”, <b>llvm-readelf</b> reads from standard input. Otherwise, it will read from the specified <b>filenames</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--all, -a</b></dt> 
<dd>Equivalent to specifying all the main display options relevant to the file format.</dd>
</dl><dl> 
<dt><b>--addrsig</b></dt> 
<dd>Display the address-significance table.</dd>
</dl><dl> 
<dt><b>--arch-specific, -A</b></dt> 
<dd>Display architecture-specific information, e.g. the ARM attributes section on ARM.</dd>
</dl><dl> 
<dt><b>--bb-addr-map</b></dt> 
<dd>Display the contents of the basic block address map section(s), which contain the address of each function, along with the relative offset of each basic block.</dd>
</dl><dl> 
<dt><b>--decompress, -z</b></dt> 
<dd>Dump decompressed section content when used with <b>-x</b> or <b>-p</b>. If the section(s) are not compressed, they are displayed as is.</dd>
</dl><dl> 
<dt><b>--demangle, -C</b></dt> 
<dd>Display demangled symbol names in the output.</dd>
</dl><dl> 
<dt><b>--dependent-libraries</b></dt> 
<dd>Display the dependent libraries section.</dd>
</dl><dl> 
<dt><b>--dyn-relocations</b></dt> 
<dd>Display the dynamic relocation entries.</dd>
</dl><dl> 
<dt><b>--dyn-symbols, --dyn-syms</b></dt> 
<dd>Display the dynamic symbol table.</dd>
</dl><dl> 
<dt><b>--dynamic-table, --dynamic, -d</b></dt> 
<dd>Display the dynamic table.</dd>
</dl><dl> 
<dt><b>--cg-profile</b></dt> 
<dd>Display the callgraph profile section.</dd>
</dl><dl> 
<dt><b>--histogram, -I</b></dt> 
<dd>Display a bucket list histogram for dynamic symbol hash tables.</dd>
</dl><dl> 
<dt><b>--elf-linker-options</b></dt> 
<dd>Display the linker options section.</dd>
</dl><dl> 
<dt><b>--elf-output-style=&lt;value&gt;</b></dt> 
<dd>Format ELF information in the specified style. Valid options are <b>LLVM</b>, <b>GNU</b>, and <b>JSON</b>. <b>LLVM</b> output is an expanded and structured format. <b>GNU</b> (the default) output mimics the equivalent GNU <b>readelf</b> output. <b>JSON</b> is JSON formatted output intended for machine consumption.</dd>
</dl><dl> 
<dt><b>--extra-sym-info</b></dt> 
<dd>Display extra information (section name) when showing symbols.</dd>
</dl><dl> 
<dt><b>--section-groups, -g</b></dt> 
<dd>Display section groups.</dd>
</dl><dl> 
<dt><b>--expand-relocs</b></dt> 
<dd>When used with <b>--relocations</b>, display each relocation in an expanded multi-line format.</dd>
</dl><dl> 
<dt><b>--file-header, -h</b></dt> 
<dd>Display file headers.</dd>
</dl><dl> 
<dt><b>--gnu-hash-table</b></dt> 
<dd>Display the GNU hash table for dynamic symbols.</dd>
</dl><dl> 
<dt><b>--hash-symbols</b></dt> 
<dd>Display the expanded hash table with dynamic symbol data.</dd>
</dl><dl> 
<dt><b>--hash-table</b></dt> 
<dd>Display the hash table for dynamic symbols.</dd>
</dl><dl> 
<dt><b>--headers, -e</b></dt> 
<dd>Equivalent to setting: <b>--file-header</b>, <b>--program-headers</b>, and <b>--sections</b>.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Display a summary of command line options.</dd>
</dl><dl> 
<dt><b>--hex-dump=&lt;section[,section,...]&gt;, -x</b></dt> 
<dd>Display the specified section(s) as hexadecimal bytes. <b>section</b> may be a section index or section name.</dd>
</dl><dl> 
<dt><b>--memtag</b></dt> 
<dd>Display information about memory tagging present in the binary. This includes various memtag-specific dynamic entries, decoded global descriptor sections, and decoded Android-specific ELF notes.</dd>
</dl><dl> 
<dt><b>--needed-libs</b></dt> 
<dd>Display the needed libraries.</dd>
</dl><dl> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not display demangled symbol names in the output. On by default.</dd>
</dl><dl> 
<dt><b>--notes, -n</b></dt> 
<dd>Display all notes.</dd>
</dl><dl> 
<dt><b>--offloading</b></dt> 
<dd>Display list of HIP offload bundles.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>When used with <b>--elf-output-style</b>, JSON output will be formatted in a more readable format.</dd>
</dl><dl> 
<dt><b>--program-headers, --segments, -l</b></dt> 
<dd>Display the program headers.</dd>
</dl><dl> 
<dt><b>--relocations, --relocs, -r</b></dt> 
<dd>Display the relocation entries in the file.</dd>
</dl><dl> 
<dt><b>--sections, --section-headers, -S</b></dt> 
<dd>Display all sections.</dd>
</dl><dl> 
<dt><b>--section-data</b></dt> 
<dd>When used with <b>--sections</b>, display section data for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--section-details, -t</b></dt> 
<dd>Display all section details. Used as an alternative to <b>--sections</b>.</dd>
</dl><dl> 
<dt><b>--section-mapping</b></dt> 
<dd>Display the section to segment mapping.</dd>
</dl><dl> 
<dt><b>--section-relocations</b></dt> 
<dd>When used with <b>--sections</b>, display relocations for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--section-symbols</b></dt> 
<dd>When used with <b>--sections</b>, display symbols for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--stackmap</b></dt> 
<dd>Display contents of the stackmap section.</dd>
</dl><dl> 
<dt><b>--stack-sizes</b></dt> 
<dd>Display the contents of the stack sizes section(s), i.e. pairs of function names and the size of their stack frames. Currently only implemented for GNU style output.</dd>
</dl><dl> 
<dt><b>--string-dump=&lt;section[,section,...]&gt;, -p</b></dt> 
<dd>Display the specified section(s) as a list of strings. <b>section</b> may be a section index or section name.</dd>
</dl><dl> 
<dt><b>--symbols, --syms, -s</b></dt> 
<dd>Display the symbol table. Also display the dynamic symbol table when using GNU output style for ELF.</dd>
</dl><dl> 
<dt><b>--unwind, -u</b></dt> 
<dd>Display unwind information.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-readelf</b> executable.</dd>
</dl><dl> 
<dt><b>--version-info, -V</b></dt> 
<dd>Display version sections.</dd>
</dl><dl> 
<dt><b>--wide, -W</b></dt> 
<dd>Ignored for GNU readelf compatibility. The output is already similar to when using -W with GNU readelf.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-readelf</b> returns 0 under normal operation. It returns a non-zero exit code if there were any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-nm/">llvm-nm</a>(1) &lt;llvm-nm.html&gt;</b>, <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b>, <b>llvm-readobj(1) &lt;llvm-readobj.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
