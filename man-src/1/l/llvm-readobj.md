---
title: "llvm-readobj(1)"
name: "llvm-readobj"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-readobj/"
description: "llvm-readobj – LLVM Object Reader"
---

<p>llvm-readobj – LLVM Object Reader</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-readobj [options] [input…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-readobj</b> tool displays low-level format-specific information about one or more object files.</p>
<p>If <b>input</b> is “<b>-</b>”, <b>llvm-readobj</b> reads from standard input. Otherwise, it will read from the specified <b>filenames</b>.</p> <h2>DIFFERENCES TO LLVM-READELF</h2>
<p><b>llvm-readelf</b> is an alias for the <b>llvm-readobj &lt;llvm-readobj.html&gt;</b> tool with a slightly different command-line interface and output that is GNU compatible. Following is a list of differences between <b>llvm-readelf</b> and <b>llvm-readobj</b>:</p> <ul> <li><b>llvm-readelf</b> uses <i>GNU</i> for the <b>--elf-output-style</b> option by default. <b>llvm-readobj</b> uses <i>LLVM</i>.</li> <li><b>llvm-readelf</b> allows single-letter grouped flags (e.g. <b>llvm-readelf -SW</b> is the same as <b>llvm-readelf -S -W</b>). <b>llvm-readobj</b> does not allow grouping.</li> <li><b>llvm-readelf</b> provides <b>-s</b> as an alias for <b>--symbols</b>, for GNU <b>readelf</b> compatibility, whereas it is an alias for <b>--section-headers</b> in <b>llvm-readobj</b>.</li> <li><b>llvm-readobj</b> provides <b>-t</b> as an alias for <b>--symbols</b>. <b>llvm-readelf</b> does not.</li> <li><b>llvm-readobj</b> provides <b>--sr</b>, <b>--sd</b>, <b>--st</b> and <b>--dt</b> as aliases for <b>--section-relocations</b>, <b>--section-data</b>, <b>--section-symbols</b> and <b>--dyn-symbols</b> respectively. <b>llvm-readelf</b> does not provide these aliases, to avoid conflicting with grouped flags.</li>
</ul><h2>GENERAL AND MULTI-FORMAT OPTIONS</h2>
<p>These options are applicable to more than one file format, or are unrelated to file formats.</p> <dl> 
<dt><b>--all</b></dt> 
<dd>Equivalent to specifying all the main display options relevant to the file format.</dd>
</dl><dl> 
<dt><b>--addrsig</b></dt> 
<dd>Display the address-significance table.</dd>
</dl><dl> 
<dt><b>--decompress, -z</b></dt> 
<dd>Dump decompressed section content when used with <b>-x</b> or <b>-p</b>. If the section(s) are not compressed, they are displayed as is.</dd>
</dl><dl> 
<dt><b>--demangle, -C</b></dt> 
<dd>Display demangled symbol names in the output. This option is only for ELF and XCOFF file formats.</dd>
</dl><dl> 
<dt><b>--expand-relocs</b></dt> 
<dd>When used with <b>--relocs</b>, display each relocation in an expanded multi-line format.</dd>
</dl><dl> 
<dt><b>--file-header, -h</b></dt> 
<dd>Display file headers.</dd>
</dl><dl> 
<dt><b>--headers, -e</b></dt> 
<dd>Equivalent to setting: <b>--file-header</b>, <b>--program-headers</b>, and <b>--sections</b>.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Display a summary of command line options.</dd>
</dl><dl> 
<dt><b>--hex-dump=&lt;section[,section,...]&gt;, -x</b></dt> 
<dd>Display the specified section(s) as hexadecimal bytes. <b>section</b> may be a section index or section name.</dd>
</dl> <dl> 
<dt><b>--memtag</b></dt> 

</dl>
<p>Display information about memory tagging present in the binary. This includes various memtag-specific dynamic entries, decoded global descriptor sections, and decoded Android-specific ELF notes.</p><dl> 
<dt><b>--needed-libs</b></dt> 
<dd>Display the needed libraries.</dd>
</dl><dl> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle symbol names in the output. This option is only for ELF and XCOFF file formats. The option is enabled by default.</dd>
</dl><dl> 
<dt><b>--offloading</b></dt> 
<dd>Display list of HIP offload bundles.</dd>
</dl><dl> 
<dt><b>--relocations, --relocs, -r</b></dt> 
<dd>Display the relocation entries in the file.</dd>
</dl><dl> 
<dt><b>--sections, --section-headers, -S</b></dt> 
<dd>Display all sections.</dd>
</dl><dl> 
<dt><b>--section-data, --sd</b></dt> 
<dd>When used with <b>--sections</b>, display section data for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--section-relocations, --sr</b></dt> 
<dd>When used with <b>--sections</b>, display relocations for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--section-symbols, --st</b></dt> 
<dd>When used with <b>--sections</b>, display symbols for each section shown. This option has no effect for GNU style output.</dd>
</dl><dl> 
<dt><b>--sort-symbols=&lt;sort_key[,sort_key]&gt;</b></dt> 
<dd>Specify the keys to sort symbols before displaying symtab. Valid values for sort_key are <b>name</b> and <b>type</b>.</dd>
</dl><dl> 
<dt><b>--stackmap</b></dt> 
<dd>Display contents of the stackmap section.</dd>
</dl><dl> 
<dt><b>--string-dump=&lt;section[,section,...]&gt;, -p</b></dt> 
<dd>Display the specified section(s) as a list of strings. <b>section</b> may be a section index or section name.</dd>
</dl><dl> 
<dt><b>--string-table</b></dt> 
<dd>Display contents of the string table.</dd>
</dl><dl> 
<dt><b>--symbols, --syms, -s</b></dt> 
<dd>Display the symbol table.</dd>
</dl><dl> 
<dt><b>--unwind, -u</b></dt> 
<dd>Display unwind information.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-readobj</b> executable.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>ELF SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for the ELF file format.</p> <dl> 
<dt><b>--arch-specific, -A</b></dt> 
<dd>Display architecture-specific information, e.g. the ARM attributes section on ARM.</dd>
</dl><dl> 
<dt><b>--bb-addr-map</b></dt> 
<dd>Display the contents of the basic block address map section(s), which contain the address of each function, along with the relative offset of each basic block. <p>When pgo analysis maps are present, all analyses are printed as their raw value.</p> </dd>
</dl><dl> 
<dt><b>--pretty-pgo-analysis-map</b></dt> 
<dd>When pgo analysis maps are present in the basic block address map section(s), analyses with special formats (i.e. BlockFrequency, BranchProbability, etc) are printed using the same format as their respective analysis pass. <p>Requires <b>--bb-addr-map</b> to have an effect.</p> </dd>
</dl><dl> 
<dt><b>--dependent-libraries</b></dt> 
<dd>Display the dependent libraries section.</dd>
</dl><dl> 
<dt><b>--dyn-relocations</b></dt> 
<dd>Display the dynamic relocation entries.</dd>
</dl><dl> 
<dt><b>--dyn-symbols, --dyn-syms, --dt</b></dt> 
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
<dd>Format ELF information in the specified style. Valid options are <b>LLVM</b>, <b>GNU</b>, and <b>JSON</b>. <b>LLVM</b> output (the default) is an expanded and structured format. <b>GNU</b> output mimics the equivalent GNU <b>readelf</b> output. <b>JSON</b> is JSON formatted output intended for machine consumption.</dd>
</dl><dl> 
<dt><b>--section-groups, -g</b></dt> 
<dd>Display section groups.</dd>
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
<dt><b>--memtag</b></dt> 
<dd>Display information about memory tagging present in the binary. This includes various dynamic entries, decoded global descriptor sections, and decoded Android-specific ELF notes.</dd>
</dl><dl> 
<dt><b>--notes, -n</b></dt> 
<dd>Display all notes.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>When used with <b>--elf-output-style</b>, JSON output will be formatted in a more readable format.</dd>
</dl><dl> 
<dt><b>--program-headers, --segments, -l</b></dt> 
<dd>Display the program headers.</dd>
</dl><dl> 
<dt><b>--section-mapping</b></dt> 
<dd>Display the section to segment mapping.</dd>
</dl><dl> 
<dt><b>--stack-sizes</b></dt> 
<dd>Display the contents of the stack sizes section(s), i.e. pairs of function names and the size of their stack frames. Currently only implemented for GNU style output.</dd>
</dl><dl> 
<dt><b>--version-info, -V</b></dt> 
<dd>Display version sections.</dd>
</dl><h2>MACH-O SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for the Mach-O file format.</p> <dl> 
<dt><b>--macho-data-in-code</b></dt> 
<dd>Display the Data in Code command.</dd>
</dl><dl> 
<dt><b>--macho-dsymtab</b></dt> 
<dd>Display the Dsymtab command.</dd>
</dl><dl> 
<dt><b>--macho-indirect-symbols</b></dt> 
<dd>Display indirect symbols.</dd>
</dl><dl> 
<dt><b>--macho-linker-options</b></dt> 
<dd>Display the Mach-O-specific linker options.</dd>
</dl><dl> 
<dt><b>--macho-segment</b></dt> 
<dd>Display the Segment command.</dd>
</dl><dl> 
<dt><b>--macho-version-min</b></dt> 
<dd>Display the version min command.</dd>
</dl><h2>PE/COFF SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for the PE/COFF file format.</p> <dl> 
<dt><b>--codeview</b></dt> 
<dd>Display CodeView debug information.</dd>
</dl><dl> 
<dt><b>--codeview-ghash</b></dt> 
<dd>Enable global hashing for CodeView type stream de-duplication.</dd>
</dl><dl> 
<dt><b>--codeview-merged-types</b></dt> 
<dd>Display the merged CodeView type stream.</dd>
</dl><dl> 
<dt><b>--codeview-subsection-bytes</b></dt> 
<dd>Dump raw contents of CodeView debug sections and records.</dd>
</dl><dl> 
<dt><b>--coff-basereloc</b></dt> 
<dd>Display the .reloc section.</dd>
</dl><dl> 
<dt><b>--coff-debug-directory</b></dt> 
<dd>Display the debug directory.</dd>
</dl><dl> 
<dt><b>--coff-tls-directory</b></dt> 
<dd>Display the TLS directory.</dd>
</dl><dl> 
<dt><b>--coff-directives</b></dt> 
<dd>Display the .drectve section.</dd>
</dl><dl> 
<dt><b>--coff-exports</b></dt> 
<dd>Display the export table.</dd>
</dl><dl> 
<dt><b>--coff-imports</b></dt> 
<dd>Display the import table.</dd>
</dl><dl> 
<dt><b>--coff-load-config</b></dt> 
<dd>Display the load config.</dd>
</dl><dl> 
<dt><b>--coff-resources</b></dt> 
<dd>Display the .rsrc section.</dd>
</dl><h2>XCOFF SPECIFIC OPTIONS</h2>
<p>The following options are implemented only for the XCOFF file format.</p> <dl> 
<dt><b>--auxiliary-header</b></dt> 
<dd>Display XCOFF Auxiliary header.</dd>
</dl><dl> 
<dt><b>--exception-section</b></dt> 
<dd>Display XCOFF exception section entries.</dd>
</dl><dl> 
<dt><b>--loader-section-header</b></dt> 
<dd>Display XCOFF loader section header.</dd>
</dl><dl> 
<dt><b>--loader-section-symbols</b></dt> 
<dd>Display symbol table of loader section.</dd>
</dl><dl> 
<dt><b>--loader-section-relocations</b></dt> 
<dd>Display relocation entries of loader section.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-readobj</b> returns 0 under normal operation. It returns a non-zero exit code if there were any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-nm/">llvm-nm</a>(1) &lt;llvm-nm.html&gt;</b>, <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b>, <b>llvm-readelf(1) &lt;llvm-readelf.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
