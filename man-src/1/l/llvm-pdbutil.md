---
title: "llvm-pdbutil(1)"
name: "llvm-pdbutil"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-pdbutil/"
description: "llvm-pdbutil – PDB File forensics and diagnostics"
---

<p>llvm-pdbutil – PDB File forensics and diagnostics</p> <ul> <li>Synopsis</li> <li>Description</li> <li>Subcommands</li>
</ul> <dl> 
<dt>•</dt> 
<dd>pretty</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul> <ul> <li>Filtering and Sorting Options</li> <li>Symbol Type Options</li> <li>Other Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>dump</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul> <ul> <li>MSF Container Options</li> <li>Module &amp; File Options</li> <li>Symbol Options</li> <li>Type Record Options</li> <li>Miscellaneous Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>bytes</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul> <ul> <li>MSF File Options</li> <li>PDB Stream Options</li> <li>DBI Stream Options</li> <li>Module Options</li> <li>Type Record Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>pdb2yaml</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>yaml2pdb</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>merge</dd>
</dl> <ul> <li>Summary</li> <li>Options</li>
</ul>
<h2>SYNOPSIS</h2>
<pre><code>llvm-pdbutil [subcommand] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Display types, symbols, CodeView records, and other information from a PDB file, as well as manipulate and create PDB files. <b>llvm-pdbutil</b> is normally used by FileCheck-based tests to test LLVM’s PDB reading and writing functionality, but can also be used for general PDB file investigation and forensics, or as a replacement for cvdump.</p> <h2>SUBCOMMANDS</h2>
<p><b>llvm-pdbutil</b> is separated into several subcommands each tailored to a different purpose. A brief summary of each command follows, with more detail in the sections that follow.</p> <ul> <li>pretty - Dump symbol and type information in a format that tries to look as much like the original source code as possible.</li> <li>dump - Dump low level types and structures from the PDB file, including CodeView records, hash tables, PDB streams, etc.</li> <li>bytes - Dump data from the PDB file’s streams, records, types, symbols, etc as raw bytes.</li> <li>yaml2pdb - Given a yaml description of a PDB file, produce a valid PDB file that matches that description.</li> <li>pdb2yaml - For a given PDB file, produce a YAML description of some or all of the file in a way that the PDB can be reconstructed.</li> <li>merge - Given two PDBs, produce a third PDB that is the result of merging the two input PDBs.</li>
</ul>
<h3>pretty</h3>
<p><b>Important:</b></p> <p>The <b>pretty</b> subcommand is built on the Windows DIA SDK, and as such is not supported on non-Windows platforms.</p><p>USAGE: <b>llvm-pdbutil</b> pretty [<i>options</i>] &lt;input PDB file&gt;</p> <h3>Summary</h3>
<p>The <i>pretty</i> subcommand displays a very high level representation of your program’s debug info. Since it is built on the Windows DIA SDK which is the standard API that Windows tools and debuggers query debug information, it presents a more authoritative view of how a debugger is going to interpret your debug information than a mode which displays low-level CodeView records.</p> <h3>Options</h3> <h3>Filtering and Sorting Options</h3>
<p><b>Note:</b></p> <p><i>exclude</i> filters take priority over <i>include</i> filters. So if a filter matches both an include and an exclude rule, then it is excluded.</p><dl> 
<dt><b>-exclude-compilands=&lt;string&gt;</b></dt> 
<dd>When dumping compilands, compiland source-file contributions, or per-compiland symbols, this option instructs <b>llvm-pdbutil</b> to omit any compilands that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-exclude-symbols=&lt;string&gt;</b></dt> 
<dd>When dumping global, public, or per-compiland symbols, this option instructs <b>llvm-pdbutil</b> to omit any symbols that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-exclude-types=&lt;string&gt;</b></dt> 
<dd>When dumping types, this option instructs <b>llvm-pdbutil</b> to omit any types that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-include-compilands=&lt;string&gt;</b></dt> 
<dd>When dumping compilands, compiland source-file contributions, or per-compiland symbols, limit the initial search to only those compilands that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-include-symbols=&lt;string&gt;</b></dt> 
<dd>When dumping global, public, or per-compiland symbols, limit the initial search to only those symbols that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-include-types=&lt;string&gt;</b></dt> 
<dd>When dumping types, limit the initial search to only those types that match the specified regular expression.</dd>
</dl><dl> 
<dt><b>-min-class-padding=&lt;uint&gt;</b></dt> 
<dd>Only display types that have at least the specified amount of alignment padding, accounting for padding in base classes and aggregate field members.</dd>
</dl><dl> 
<dt><b>-min-class-padding-imm=&lt;uint&gt;</b></dt> 
<dd>Only display types that have at least the specified amount of alignment padding, ignoring padding in base classes and aggregate field members.</dd>
</dl><dl> 
<dt><b>-min-type-size=&lt;uint&gt;</b></dt> 
<dd>Only display types T where sizeof(T) is greater than or equal to the specified amount.</dd>
</dl><dl> 
<dt><b>-no-compiler-generated</b></dt> 
<dd>Don’t show compiler generated types and symbols</dd>
</dl><dl> 
<dt><b>-no-enum-definitions</b></dt> 
<dd>When dumping an enum, don’t show the full enum (e.g. the individual enumerator values).</dd>
</dl><dl> 
<dt><b>-no-system-libs</b></dt> 
<dd>Don’t show symbols from system libraries</dd>
</dl><h3>Symbol Type Options</h3> <dl> 
<dt><b>-all</b></dt> 
<dd>Implies all other options in this category.</dd>
</dl><dl> 
<dt><b>-class-definitions=&lt;format&gt;</b></dt> 
<dd>Displays class definitions in the specified format.</dd>
</dl> 
<pre>=all      - Display all class members including data, constants, typedefs, functions, etc (default)
=layout   - Only display members that contribute to class size.
=none     - Don't display class definitions (e.g. only display the name and base list)
</pre>
<dl> 
<dt><b>-class-order</b></dt> 
<dd>Displays classes in the specified order.</dd>
</dl> 
<pre>=none            - Undefined / no particular sort order (default)
=name            - Sort classes by name
=size            - Sort classes by size
=padding         - Sort classes by amount of padding
=padding-pct     - Sort classes by percentage of space consumed by padding
=padding-imm     - Sort classes by amount of immediate padding
=padding-pct-imm - Sort classes by percentage of space consumed by immediate padding
</pre>
<dl> 
<dt><b>-class-recurse-depth=&lt;uint&gt;</b></dt> 
<dd>When dumping class definitions, stop after recursing the specified number of times. The default is 0, which is no limit.</dd>
</dl><dl> 
<dt><b>-classes</b></dt> 
<dd>Display classes</dd>
</dl><dl> 
<dt><b>-compilands</b></dt> 
<dd>Display compilands (e.g. object files)</dd>
</dl><dl> 
<dt><b>-enums</b></dt> 
<dd>Display enums</dd>
</dl><dl> 
<dt><b>-externals</b></dt> 
<dd>Dump external (e.g. exported) symbols</dd>
</dl><dl> 
<dt><b>-globals</b></dt> 
<dd>Dump global symbols</dd>
</dl><dl> 
<dt><b>-lines</b></dt> 
<dd>Dump the mappings between source lines and code addresses.</dd>
</dl><dl> 
<dt><b>-module-syms</b></dt> 
<dd>Display symbols (variables, functions, etc) for each compiland</dd>
</dl><dl> 
<dt><b>-sym-types=&lt;types&gt;</b></dt> 
<dd>Type of symbols to dump when -globals, -externals, or -module-syms is specified. (default all)</dd>
</dl> 
<pre>=thunks - Display thunk symbols
=data   - Display data symbols
=funcs  - Display function symbols
=all    - Display all symbols (default)
</pre>
<dl> 
<dt><b>-symbol-order=&lt;order&gt;</b></dt> 
<dd>For symbols dumped via the -module-syms, -globals, or -externals options, sort the results in specified order.</dd>
</dl> 
<pre>=none - Undefined / no particular sort order
=name - Sort symbols by name
=size - Sort symbols by size
</pre>
<dl> 
<dt><b>-typedefs</b></dt> 
<dd>Display typedef types</dd>
</dl><dl> 
<dt><b>-types</b></dt> 
<dd>Display all types (implies -classes, -enums, -typedefs)</dd>
</dl><h3>Other Options</h3> <dl> 
<dt><b>-color-output</b></dt> 
<dd>Force color output on or off. By default, color if used if outputting to a terminal.</dd>
</dl><dl> 
<dt><b>-load-address=&lt;uint&gt;</b></dt> 
<dd>When displaying relative virtual addresses, assume the process is loaded at the given address and display what would be the absolute address.</dd>
</dl><h3>dump</h3>
<p>USAGE: <b>llvm-pdbutil</b> dump [<i>options</i>] &lt;input PDB file&gt;</p> <h3>Summary</h3>
<p>The <b>dump</b> subcommand displays low level information about the structure of a PDB file. It is used heavily by LLVM’s testing infrastructure, but can also be used for PDB forensics. It serves a role similar to that of Microsoft’s <i>cvdump</i> tool.</p>
<p><b>Note:</b></p> <p>The <b>dump</b> subcommand exposes internal details of the file format. As such, the reader should be familiar with The PDB File Format &lt;&gt; before using this command.</p><h3>Options</h3> <h3>MSF Container Options</h3> <dl> 
<dt><b>-streams</b></dt> 
<dd>dump a summary of all of the streams in the PDB file.</dd>
</dl><dl> 
<dt><b>-stream-blocks</b></dt> 
<dd>In conjunction with <b>-streams</b>, add information to the output about what blocks the specified stream occupies.</dd>
</dl><dl> 
<dt><b>-summary</b></dt> 
<dd>Dump MSF and PDB header information.</dd>
</dl><h3>Module &amp; File Options</h3> <dl> 
<dt><b>-modi=&lt;uint&gt;</b></dt> 
<dd>For all options that dump information from each module/compiland, limit to the specified module.</dd>
</dl><dl> 
<dt><b>-files</b></dt> 
<dd>Dump the source files that contribute to each displayed module.</dd>
</dl><dl> 
<dt><b>-il</b></dt> 
<dd>Dump inlinee line information (DEBUG_S_INLINEELINES CodeView subsection)</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Dump line information (DEBUG_S_LINES CodeView subsection)</dd>
</dl><dl> 
<dt><b>-modules</b></dt> 
<dd>Dump compiland information</dd>
</dl><dl> 
<dt><b>-xme</b></dt> 
<dd>Dump cross module exports (DEBUG_S_CROSSSCOPEEXPORTS CodeView subsection)</dd>
</dl><dl> 
<dt><b>-xmi</b></dt> 
<dd>Dump cross module imports (DEBUG_S_CROSSSCOPEIMPORTS CodeView subsection)</dd>
</dl><h3>Symbol Options</h3> <dl> 
<dt><b>-globals</b></dt> 
<dd>dump global symbol records</dd>
</dl><dl> 
<dt><b>-global-extras</b></dt> 
<dd>dump additional information about the globals, such as hash buckets and hash values.</dd>
</dl><dl> 
<dt><b>-publics</b></dt> 
<dd>dump public symbol records</dd>
</dl><dl> 
<dt><b>-public-extras</b></dt> 
<dd>dump additional information about the publics, such as hash buckets and hash values.</dd>
</dl><dl> 
<dt><b>-symbols</b></dt> 
<dd>dump symbols (functions, variables, etc) for each module dumped.</dd>
</dl><dl> 
<dt><b>-sym-data</b></dt> 
<dd>For each symbol record dumped as a result of the <b>-symbols</b> option, display the full bytes of the record in binary as well.</dd>
</dl><h3>Type Record Options</h3> <dl> 
<dt><b>-types</b></dt> 
<dd>Dump CodeView type records from TPI stream</dd>
</dl><dl> 
<dt><b>-type-extras</b></dt> 
<dd>Dump additional information from the TPI stream, such as hashes and the type index offsets array.</dd>
</dl><dl> 
<dt><b>-type-data</b></dt> 
<dd>For each type record dumped, display the full bytes of the record in binary as well.</dd>
</dl><dl> 
<dt><b>-type-index=&lt;uint&gt;</b></dt> 
<dd>Only dump types with the specified type index.</dd>
</dl><dl> 
<dt><b>-ids</b></dt> 
<dd>Dump CodeView type records from IPI stream.</dd>
</dl><dl> 
<dt><b>-id-extras</b></dt> 
<dd>Dump additional information from the IPI stream, such as hashes and the type index offsets array.</dd>
</dl><dl> 
<dt><b>-id-data</b></dt> 
<dd>For each ID record dumped, display the full bytes of the record in binary as well.</dd>
</dl><dl> 
<dt><b>-id-index=&lt;uint&gt;</b></dt> 
<dd>only dump ID records with the specified hexadecimal type index.</dd>
</dl><dl> 
<dt><b>-dependents</b></dt> 
<dd>When used in conjunction with <b>-type-index</b> or <b>-id-index</b>, dumps the entire dependency graph for the specified index instead of just the single record with the specified index. For example, if type index 0x4000 is a function whose return type has index 0x3000, and you specify <i>-dependents=0x4000</i>, then this would dump both records (as well as any other dependents in the tree).</dd>
</dl><h3>Miscellaneous Options</h3> <dl> 
<dt><b>-all</b></dt> 
<dd>Implies most other options.</dd>
</dl><dl> 
<dt><b>-section-contribs</b></dt> 
<dd>Dump section contributions.</dd>
</dl><dl> 
<dt><b>-section-headers</b></dt> 
<dd>Dump image section headers.</dd>
</dl><dl> 
<dt><b>-section-map</b></dt> 
<dd>Dump section map.</dd>
</dl><dl> 
<dt><b>-string-table</b></dt> 
<dd>Dump PDB string table.</dd>
</dl><h3>bytes</h3>
<p>USAGE: <b>llvm-pdbutil</b> bytes [<i>options</i>] &lt;input PDB file&gt;</p> <h3>Summary</h3>
<p>Like the <b>dump</b> subcommand, the <b>bytes</b> subcommand displays low level information about the structure of a PDB file, but it is used for even deeper forensics. The <b>bytes</b> subcommand finds various structures in a PDB file based on the command line options specified, and dumps them in hex. Someone working on support for emitting PDBs would use this heavily, for example, to compare one PDB against another PDB to ensure byte-for-byte compatibility. It is not enough to simply compare the bytes of an entire file, or an entire stream because it’s perfectly fine for the same structure to exist at different locations in two different PDBs, and “finding” the structure is half the battle.</p> <h3>Options</h3> <h3>MSF File Options</h3> <dl> 
<dt><b>-block-range=&lt;start[-end]&gt;</b></dt> 
<dd>Dump binary data from specified range of MSF file blocks.</dd>
</dl><dl> 
<dt><b>-byte-range=&lt;start[-end]&gt;</b></dt> 
<dd>Dump binary data from specified range of bytes in the file.</dd>
</dl><dl> 
<dt><b>-fpm</b></dt> 
<dd>Dump the MSF free page map.</dd>
</dl><dl> 
<dt><b>-stream-data=&lt;string&gt;</b></dt> 
<dd>Dump binary data from the specified streams. Format is SN[:Start][@Size]. For example, <i>-stream-data=7:3@12</i> dumps 12 bytes from stream 7, starting at offset 3 in the stream.</dd>
</dl><h3>PDB Stream Options</h3> <dl> 
<dt><b>-name-map</b></dt> 
<dd>Dump bytes of PDB Name Map</dd>
</dl><h3>DBI Stream Options</h3> <dl> 
<dt><b>-ec</b></dt> 
<dd>Dump the edit and continue map substream of the DBI stream.</dd>
</dl><dl> 
<dt><b>-files</b></dt> 
<dd>Dump the file info substream of the DBI stream.</dd>
</dl><dl> 
<dt><b>-modi</b></dt> 
<dd>Dump the modi substream of the DBI stream.</dd>
</dl><dl> 
<dt><b>-sc</b></dt> 
<dd>Dump section contributions substream of the DBI stream.</dd>
</dl><dl> 
<dt><b>-sm</b></dt> 
<dd>Dump the section map from the DBI stream.</dd>
</dl><dl> 
<dt><b>-type-server</b></dt> 
<dd>Dump the type server map from the DBI stream.</dd>
</dl><h3>Module Options</h3> <dl> 
<dt><b>-mod=&lt;uint&gt;</b></dt> 
<dd>Limit all options in this category to the specified module index. By default, options in this category will dump bytes from all modules.</dd>
</dl><dl> 
<dt><b>-chunks</b></dt> 
<dd>Dump the bytes of each module’s C13 debug subsection.</dd>
</dl><dl> 
<dt><b>-split-chunks</b></dt> 
<dd>When specified with <b>-chunks</b>, split the C13 debug subsection into a separate chunk for each subsection type, and dump them separately.</dd>
</dl><dl> 
<dt><b>-syms</b></dt> 
<dd>Dump the symbol record substream from each module.</dd>
</dl><h3>Type Record Options</h3> <dl> 
<dt><b>-id=&lt;uint&gt;</b></dt> 
<dd>Dump the record from the IPI stream with the given type index.</dd>
</dl><dl> 
<dt><b>-type=&lt;uint&gt;</b></dt> 
<dd>Dump the record from the TPI stream with the given type index.</dd>
</dl><h3>pdb2yaml</h3>
<p>USAGE: <b>llvm-pdbutil</b> pdb2yaml [<i>options</i>] &lt;input PDB file&gt;</p> <h3>Summary</h3> <h3>Options</h3> <h3>yaml2pdb</h3>
<p>USAGE: <b>llvm-pdbutil</b> yaml2pdb [<i>options</i>] &lt;input YAML file&gt;</p> <h3>Summary</h3>
<p>Generate a PDB file from a YAML description. The YAML syntax is not described here. Instead, use llvm-pdbutil pdb2yaml and examine the output for an example starting point.</p> <h3>Options</h3> <dl> 
<dt><b>-pdb=&lt;file-name&gt;</b></dt> 

</dl><p>Write the resulting PDB to the specified file.</p> <h3>merge</h3>
<p>USAGE: <b>llvm-pdbutil</b> merge [<i>options</i>] &lt;input PDB file 1&gt; &lt;input PDB file 2&gt;</p> <h3>Summary</h3>
<p>Merge two PDB files into a single file.</p> <h3>Options</h3> <dl> 
<dt><b>-pdb=&lt;file-name&gt;</b></dt> 

</dl><p>Write the resulting PDB to the specified file.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
