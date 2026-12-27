---
title: "ld.lld(1)"
name: "ld-lld"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ld-lld/"
description: "ld.lld – ELF linker from the LLVM project"
---

<p><code>ld.lld</code> – ELF linker from the LLVM project</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ld.lld</code></td> <td>[<var>options</var>] <var>objfile ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A linker takes one or more object, archive, and library files, and combines them into an output file (an executable, a shared library, or another object file). It relocates code and data from the input files and resolves symbol references between them.</p>
<p><code>ld.lld</code> is a drop-in replacement for the GNU BFD and gold linkers. It accepts most of the same command line arguments and linker scripts as GNU linkers.</p>
<p><code>ld.lld</code> currently supports i386, x86-64, ARM, AArch64, LoongArch, PowerPC32, PowerPC64, MIPS32, MIPS64, RISC-V, AMDGPU, Hexagon and SPARC V9 targets. <code>ld.lld</code> acts as a Microsoft link.exe-compatible linker if invoked as <code>lld-link</code> and as macOS's ld if invoked as <code>ld.ld64.</code> All these targets are always supported however <code>ld.lld</code> was built, so you can always use <code>ld.lld</code> as a native linker as well as a cross linker.</p> <h2>OPTIONS</h2>
<p>Many options have both a single-letter and long form. When using the long form options other than those beginning with the letter <code>o</code> may be specified using either one or two dashes preceding the option name. Long options beginning with <code>o</code> require two dashes to avoid confusion with the <code>-o</code> <var>path</var> option.</p>
<dl> 
<dt><code>--allow-multiple-definition</code></dt> 
<dd>Do not error if a symbol is defined multiple times. The first definition will be used.</dd> 
<dt><code>--allow-shlib-undefined</code></dt> 
<dd>Allow unresolved references in shared libraries. This option is enabled by default when linking a shared library.</dd> 
<dt><code>--apply-dynamic-relocs</code></dt> 
<dd>Apply link-time values for dynamic relocations.</dd> 
<dt><code>--as-needed</code></dt> 
<dd>Only set <code>DT_NEEDED</code> for shared libraries if used.</dd> 
<dt><code>--auxiliary</code>=<var>value</var></dt> 
<dd>Set the <code>DT_AUXILIARY</code> field to the specified name.</dd> 
<dt><code>--Bdynamic</code>, <code>--dy</code></dt> 
<dd>Link against shared libraries.</dd> 
<dt><code>--Bstatic</code>, <code>--static</code>, <code>--dn</code></dt> 
<dd>Do not link against shared libraries.</dd> 
<dt><code>-Bno-symbolic</code></dt> 
<dd>Don't bind default visibility defined symbols locally for <code>-shared</code> (default).</dd> 
<dt><code>-Bsymbolic</code></dt> 
<dd>Bind default visibility defined symbols locally for <code>-shared.</code> Also set the <code>DF_SYMBOLIC</code> flag.</dd> 
<dt><code>-Bsymbolic-non-weak</code></dt> 
<dd>Bind default visibility defined STB_GLOBAL symbols locally for <code>-shared.</code></dd> 
<dt><code>-Bsymbolic-functions</code></dt> 
<dd>Bind default visibility defined function symbols locally for <code>-shared.</code></dd> 
<dt><code>-Bsymbolic-non-weak-functions</code></dt> 
<dd>Bind default visibility defined STB_GLOBAL function symbols locally for <code>-shared.</code></dd> 
<dt><code>--be8</code></dt> 
<dd>Write a Big Endian ELF File using BE8 format(AArch32 only)</dd> 
<dt><code>--branch-to-branch</code></dt> 
<dd>Enable the branch-to-branch optimizations: a branch whose target is another branch instruction is rewritten to point to the latter branch target (AArch64 and X86_64 only). Enabled by default at <code>-O2</code>.</dd> 
<dt><code>--build-id</code>=<var>value</var></dt> 
<dd>Generate a build ID note. <var>value</var> may be one of <code>fast</code>, <code>md5</code>, <code>sha1</code>, <code>tree</code>, <code>uuid</code>, <code>0x</code><var>hex-string</var>, and <code>none</code>. <code>tree</code> is an alias for <code>sha1</code>. Build-IDs of type <code>fast</code>, <code>md5</code>, <code>sha1</code>, and <code>tree</code> are calculated from the object contents. <code>fast</code> is not intended to be cryptographically secure.</dd> 
<dt><code>--build-id</code></dt> 
<dd>Synonym for <code>--build-id</code>=<code>sha1</code>.</dd> 
<dt><code>--call-graph-profile-sort</code>=<var>algorithm</var></dt> 
<dd><var>algorithm</var> may be:  <dl> 
<dt><code>none</code></dt> 
<dd>Ignore call graph profile.</dd> 
<dt><code>hfsort</code></dt> 
<dd>Use hfsort.</dd> 
<dt><code>cdsort</code></dt> 
<dd>Use cdsort (default).</dd> </dl> </dd> 
<dt><code>--color-diagnostics</code>=<var>value</var></dt> 
<dd>Use colors in diagnostics. <var>value</var> may be one of <code>always</code>, <code>auto</code>, and <code>never</code>. <code>auto</code> enables color if and only if output is to a terminal.</dd> 
<dt><code>--color-diagnostics</code></dt> 
<dd>Alias for <code>--color-diagnostics</code>=<code>auto</code>.</dd> 
<dt><code>--compress-debug-sections</code>=<var>value</var></dt> 
<dd>Compress DWARF debug sections. The sections remain uncompressed if compressed content would be larger. <code>value</code> may be  <dl> 
<dt><code>none</code></dt> 
<dd>No compression.</dd> 
<dt><code>zlib</code></dt> 
<dd>The default compression level is 1 (fastest) as the debug info usually compresses well at that level.</dd> 
<dt><code>zstd</code></dt> 
<dd>Use the default compression level in zstd.</dd> </dl> </dd> 
<dt><code>--compress-sections</code>=<var>section-glob={none,zlib,zstd}[:level]</var></dt> 
<dd>Compress output sections that match the glob and do not have the SHF_ALLOC flag. The matched sections remain uncompressed if compressed content would be larger. The compression level is <code>level</code> (if specified) or a default speed-focused level. This is like a generalized <code>--compress-debug-sections.</code></dd> 
<dt><code>--cref</code></dt> 
<dd>Output cross reference table. If <code>-Map</code> is specified, print to the map file.</dd> 
<dt><code>--debug-names</code></dt> 
<dd>Generate a merged <code>.debug_names</code> section.</dd> 
<dt><code>--default-script</code>=<var>file</var>, <code>-dT</code> <var>file</var></dt> 
<dd>In the absence of <code>--script</code>, read this default linker script.</dd> 
<dt><code>--defsym</code>=<var>symbol</var>=<var>expression</var></dt> 
<dd>Define a symbol alias. <var>expression</var> may be another symbol or a linker script expression. For example, ‘<code>--defsym=foo=bar</code>’ or ‘<code>--defsym=foo=bar+0x100</code>’.</dd> 
<dt><code>--demangle</code></dt> 
<dd>Demangle symbol names.</dd> 
<dt><code>--disable-new-dtags</code></dt> 
<dd>Disable new dynamic tags.</dd> 
<dt><code>--discard-all</code>, <code>-x</code></dt> 
<dd>Delete all local symbols.</dd> 
<dt><code>--discard-locals</code>, <code>-X</code></dt> 
<dd>Delete temporary local symbols.</dd> 
<dt><code>--discard-none</code></dt> 
<dd>Keep all symbols in the symbol table.</dd> 
<dt><code>--dynamic-linker</code>=<var>value</var></dt> 
<dd>Specify the dynamic linker to be used for a dynamically linked executable. This is recorded in an ELF segment of type <code>PT_INTERP</code>.</dd> 
<dt><code>--dynamic-list</code>=<var>file</var></dt> 
<dd>Similar to <code>--export-dynamic-symbol-list</code>. When creating a shared object, implies <code>-Bsymbolic</code> but does not set DF_SYMBOLIC</dd> 
<dt><code>--EB</code></dt> 
<dd>Select the big-endian format in the OUTPUT_FORMAT command.</dd> 
<dt><code>--EL</code></dt> 
<dd>Select the little-endian format in the OUTPUT_FORMAT command.</dd> 
<dt><code>--eh-frame-hdr</code></dt> 
<dd>Request creation of <code>.eh_frame_hdr</code> section and <code>PT_GNU_EH_FRAME</code> segment header.</dd> 
<dt><code>--emit-relocs</code>, <code>-q</code></dt> 
<dd>Generate relocations in the output.</dd> 
<dt><code>--enable-new-dtags</code></dt> 
<dd>Enable new dynamic tags.</dd> 
<dt><code>--enable-non-contiguous-regions</code></dt> 
<dd>Spill input sections to later matching output sections to avoid memory region overflow.</dd> 
<dt><code>--end-lib</code></dt> 
<dd>End a grouping of objects that should be treated as if they were together in an archive.</dd> 
<dt><code>--entry</code>=<var>entry</var></dt> 
<dd>Name of entry point symbol.</dd> 
<dt><code>--error-limit</code>=<var>value</var></dt> 
<dd>Maximum number of errors to emit before stopping. A value of zero indicates that there is no limit.</dd> 
<dt><code>--error-unresolved-symbols</code></dt> 
<dd>Report unresolved symbols as errors.</dd> 
<dt><code>--error-handing-script</code>=<var>script_path</var></dt> 
<dd>Call script <var>script_path</var> upon some error, with <var>tag</var> as first argument, and an extra parameter as second argument. The script is expected to return 0 on success. Any other value is considered a generic error. <var>tag</var> may be <code>missing-lib</code> followed by the name of the missing library. <code>undefined-symbol</code> followed by the name of the undefined symbol.</dd> 
<dt><code>--execute-only</code></dt> 
<dd>Mark executable sections unreadable. This option is currently only supported on AArch64.</dd> 
<dt><code>--exclude-libs</code>=<var>value</var></dt> 
<dd>Exclude static libraries from automatic export.</dd> 
<dt><code>--export-dynamic</code>, <code>-E</code></dt> 
<dd>Put symbols in the dynamic symbol table.</dd> 
<dt><code>--export-dynamic-symbol</code>=<var>glob</var></dt> 
<dd>(executable) Put matched non-local defined symbols to the dynamic symbol table. (shared object) References to matched non-local STV_DEFAULT symbols shouldn't be bound to definitions within the shared object even if they would otherwise be due to <code>-Bsymbolic</code> , <code>-Bsymbolic-functions</code> or <code>--dynamic-list</code></dd> 
<dt><code>--export-dynamic-symbol-list</code>=<var>file</var></dt> 
<dd>Read a list of dynamic symbol patterns from <var>file</var>. Apply <code>--export-dynamic-symbol</code> on each pattern.</dd> 
<dt><code>--fatal-warnings</code></dt> 
<dd>Treat warnings as errors.</dd> 
<dt><code>--filter</code>=<var>value</var>, <code>-F</code> <var>value</var></dt> 
<dd>Set the <code>DT_FILTER</code> field to the specified value.</dd> 
<dt><code>--fini</code>=<var>symbol</var></dt> 
<dd>Specify a finalizer function.</dd> 
<dt><code>--force-group-allocation</code></dt> 
<dd>Only meaningful for -r. Section groups are discarded. If two section group members are placed to the same output section, combine their relocations as well.</dd> 
<dt><code>--format</code>=<var>input-format</var>, <code>-b</code> <var>input-format</var></dt> 
<dd>Specify the format of the inputs following this option. <var>input-format</var> may be one of <code>binary</code>, <code>elf</code>, and <code>default</code>. <code>default</code> is a synonym for <code>elf</code>.</dd> 
<dt><code>--gc-sections</code></dt> 
<dd>Enable garbage collection of unused sections.</dd> 
<dt><code>--gdb-index</code></dt> 
<dd>Generate <code>.gdb_index</code> section.</dd> 
<dt><code>--hash-style</code>=<var>value</var></dt> 
<dd>Specify hash style. <var>value</var> may be <code>sysv</code>, <code>gnu</code>, or <code>both</code>. <code>both</code> is the default.</dd> 
<dt><code>--help</code></dt> 
<dd>Print a help message.</dd> 
<dt><code>--icf</code>=<code>all</code></dt> 
<dd>Enable identical code folding.</dd> 
<dt><code>--icf</code>=<code>safe</code></dt> 
<dd>Enable safe identical code folding.</dd> 
<dt><code>--icf</code>=<code>none</code></dt> 
<dd>Disable identical code folding.</dd> 
<dt><code>--ignore-data-address-equality</code></dt> 
<dd>Ignore address equality of data. C/C++ requires each data to have a unique address. This option allows lld to do unsafe optimization that breaks the requirement: create copies of read-only data or merge two or more read-only data that happen to have the same value.</dd> 
<dt><code>--ignore-function-address-equality</code></dt> 
<dd>Ignore address equality of functions. This option allows non-PIC calls to a function with non-default visibility in a shared object. The function may have different addresses within the executable and within the shared object.</dd> 
<dt><code>--image-base</code>=<var>value</var></dt> 
<dd>Set the base address to <var>value</var>.</dd> 
<dt><code>--init</code>=<var>symbol</var></dt> 
<dd>Specify an initializer function.</dd> 
<dt><code>--keep-unique</code>=<var>symbol</var></dt> 
<dd>Do not fold <var>symbol</var> during ICF.</dd> 
<dt><code>-l</code> <var>libName,</var> <code>--library</code>=<var>libName</var></dt> 
<dd>Root name of library to use.</dd> 
<dt><code>-L</code> <var>dir</var>, <code>--library-path</code>=<var>dir</var></dt> 
<dd>Add a directory to the library search path.</dd> 
<dt><code>--lto-aa-pipeline</code>=<var>value</var></dt> 
<dd>AA pipeline to run during LTO. Used in conjunction with <code>--lto-newpm-passes</code>.</dd> 
<dt><code>--lto-newpm-passes</code>=<var>value</var></dt> 
<dd>Passes to run during LTO.</dd> 
<dt><code>--lto-O</code><var>opt-level</var></dt> 
<dd>Optimization level for LTO.</dd> 
<dt><code>--lto-partitions</code>=<var>value</var></dt> 
<dd>Number of LTO codegen partitions.</dd> 
<dt><code>-m</code> <var>value</var></dt> 
<dd>Set target emulation.</dd> 
<dt><code>--Map</code>=<var>file</var>, <code>-M</code> <var>file</var></dt> 
<dd>Print a link map to <var>file</var>.</dd> 
<dt><code>--nmagic</code>, <code>-n</code></dt> 
<dd>Do not page align sections, link against static libraries.</dd> 
<dt><code>--no-allow-shlib-undefined</code></dt> 
<dd>Do not allow unresolved references in shared libraries. This option is enabled by default when linking an executable.</dd> 
<dt><code>--no-as-needed</code></dt> 
<dd>Always set <code>DT_NEEDED</code> for shared libraries.</dd> 
<dt><code>--no-color-diagnostics</code></dt> 
<dd>Do not use colors in diagnostics.</dd> 
<dt><code>--no-demangle</code></dt> 
<dd>Do not demangle symbol names.</dd> 
<dt><code>--no-dynamic-linker</code></dt> 
<dd>Inhibit output of an <code>.interp</code> section.</dd> 
<dt><code>--no-fortran-common</code></dt> 
<dd>Do not search archive members for definitions to override COMMON symbols.</dd> 
<dt><code>--no-gc-sections</code></dt> 
<dd>Disable garbage collection of unused sections.</dd> 
<dt><code>--no-gnu-unique</code></dt> 
<dd>Disable STB_GNU_UNIQUE symbol binding.</dd> 
<dt><code>--no-merge-exidx-entries</code></dt> 
<dd>Disable merging .ARM.exidx entries.</dd> 
<dt><code>--no-nmagic</code></dt> 
<dd>Page align sections.</dd> 
<dt><code>--no-omagic</code></dt> 
<dd>Do not set the text data sections to be writable, page align sections.</dd> 
<dt><code>--no-relax</code></dt> 
<dd>Disable target-specific relaxations. For x86-64 this disables R_X86_64_GOTPCRELX and R_X86_64_REX_GOTPCRELX GOT optimization.</dd> 
<dt><code>--no-rosegment</code></dt> 
<dd>Do not put read-only non-executable sections in their own segment.</dd> 
<dt><code>--undefined-version</code></dt> 
<dd>Do not report version scripts that refer to undefined symbols.</dd> 
<dt><code>--no-undefined</code></dt> 
<dd>Report unresolved symbols even if the linker is creating a shared library.</dd> 
<dt><code>--no-warn-mismatch</code></dt> 
<dd>Do not reject unknown section types.</dd> 
<dt><code>--no-warn-symbol-ordering</code></dt> 
<dd>Do not warn about problems with the symbol ordering file or call graph profile.</dd> 
<dt><code>--no-warnings</code>, <code>-w</code></dt> 
<dd>Suppress warnings and cancel <code>--fatal-warnings.</code></dd> 
<dt><code>--no-whole-archive</code></dt> 
<dd>Restores the default behavior of loading archive members.</dd> 
<dt><code>--no-pie</code>, <code>--no-pic-executable</code></dt> 
<dd>Do not create a position independent executable.</dd> 
<dt><code>--noinhibit-exec</code></dt> 
<dd>Retain the executable output file whenever it is still usable.</dd> 
<dt><code>--nostdlib</code></dt> 
<dd>Only search directories specified on the command line.</dd> 
<dt><code>-o</code> <var>path</var></dt> 
<dd>Write the output executable, library, or object to <var>path</var>. If not specified, <code>a.out</code> is used as a default.</dd> 
<dt><code>-O</code><var>value</var></dt> 
<dd>Optimize output file. <var>value</var> may be:  <dl> 
<dt><code>0</code></dt> 
<dd>Disable string merging.</dd> 
<dt><code>1</code></dt> 
<dd>Enable string merging.</dd> 
<dt><code>2</code></dt> 
<dd>Enable string tail merging and branch-to-branch optimization.</dd> </dl> <p><code>-O</code><code>1</code> is the default.</p> </dd> 
<dt><code>--oformat</code>=<var>format</var></dt> 
<dd>Specify the format for the output object file. The only supported <var>format</var> is <code>binary</code>, which produces output with no ELF header.</dd> 
<dt><code>--omagic</code>, <code>-N</code></dt> 
<dd>Set the text and data sections to be readable and writable, do not page align sections, link against static libraries.</dd> 
<dt><code>--opt-remarks-filename</code> <var>file</var></dt> 
<dd>Write optimization remarks in YAML format to <var>file</var>.</dd> 
<dt><code>--opt-remarks-passes</code> <var>pass-regex</var></dt> 
<dd>Filter optimization remarks by only allowing the passes matching <var>pass-regex</var>.</dd> 
<dt><code>--opt-remarks-with-hotness</code></dt> 
<dd>Include hotness information in the optimization remarks file.</dd> 
<dt><code>--orphan-handling</code>=<var>mode</var></dt> 
<dd>Control how orphan sections are handled. An orphan section is one not specifically mentioned in a linker script. <var>mode</var> may be:  <dl> 
<dt><code>place</code></dt> 
<dd>Place orphan sections in suitable output sections.</dd> 
<dt><code>warn</code></dt> 
<dd>Place orphan sections as for <code>place</code> and also report a warning.</dd> 
<dt><code>error</code></dt> 
<dd>Place orphan sections as for <code>place</code> and also report an error.</dd> </dl> <p><code>place</code> is the default.</p> </dd> 
<dt><code>--pack-dyn-relocs</code>=<var>format</var></dt> 
<dd>Pack dynamic relocations in the given format. <var>format</var> may be:  <dl> 
<dt><code>none</code></dt> 
<dd>Do not pack. Dynamic relocations are encoded in SHT_REL(A).</dd> 
<dt><code>android</code></dt> 
<dd>Pack dynamic relocations in SHT_ANDROID_REL(A).</dd> 
<dt><code>relr</code></dt> 
<dd>Pack relative relocations in SHT_RELR, and the rest of dynamic relocations in SHT_REL(A).</dd> 
<dt><code>android+relr</code></dt> 
<dd>Pack relative relocations in SHT_RELR, and the rest of dynamic relocations in SHT_ANDROID_REL(A).</dd> </dl> <p><code>none</code> is the default. If <code>--use-android-relr-tags</code> is specified, use SHT_ANDROID_RELR instead of SHT_RELR.</p> </dd> 
<dt><code>--package-metadata</code></dt> 
<dd>Emit a percent-encoded string to the <code>.note.package</code> section. For example, %25 decodes to a single %.</dd> 
<dt><code>--pic-veneer</code></dt> 
<dd>Always generate position independent thunks.</dd> 
<dt><code>--pie</code>, <code>--pic-executable</code></dt> 
<dd>Create a position independent executable.</dd> 
<dt><code>--power10-stubs</code>=<code>mode</code></dt> 
<dd>Whether to use Power10 instructions in call stubs for R_PPC64_REL24_NOTOC and TOC/NOTOC interworking. <var>mode</var> may be:  <dl> 
<dt><code>yes</code></dt> 
<dd>(default) Use.</dd> 
<dt><code>auto</code></dt> 
<dd>Currently the same as yes.</dd> 
<dt><code>no</code></dt> 
<dd>Don't use.</dd> </dl>  </dd> 
<dt><code>--print-gc-sections</code></dt> 
<dd>List removed unused sections.</dd> 
<dt><code>--print-gc-sections</code>=<var>file</var></dt> 
<dd>List removed unused sections to the specified file.</dd> 
<dt><code>--print-icf-sections</code></dt> 
<dd>List identical folded sections.</dd> 
<dt><code>--print-map</code></dt> 
<dd>Print a link map to the standard output.</dd> 
<dt><code>--print-archive-stats</code>=<var>file</var></dt> 
<dd>Write archive usage statistics to the specified file. Print the numbers of members and fetched members for each archive.</dd> 
<dt><code>--push-state</code></dt> 
<dd>Save the current state of <code>--as-needed</code>, <code>--static</code>, and <code>--whole-archive.</code></dd> 
<dt><code>--pop-state</code></dt> 
<dd>Restore the states saved by <code>--push-state.</code></dd> 
<dt><code>--randomize-section-padding</code>=<var>seed</var></dt> 
<dd>Randomly insert padding between input sections and at the start of each segment using the given seed. Padding is inserted into output sections with names matching the following patterns: <code>.bss</code>, <code>.data</code>, <code>.data.rel.ro</code>, <code>.lbss</code>, <code>.ldata</code>, <code>.lrodata</code>, <code>.ltext</code>, <code>.rodata</code> and <code>.text*</code>.</dd> 
<dt><code>---relax-gp</code></dt> 
<dd>Enable global pointer relaxation for RISC-V.</dd> 
<dt><code>--relocatable</code>, <code>-r</code></dt> 
<dd>Create relocatable object file.</dd> 
<dt><code>--remap-inputs</code>=<var>from-glob=to-file</var></dt> 
<dd>Input files matching <code>from-glob</code> are mapped to <code>to-file.</code> Use <code>/dev/null</code> to ignore an input file.</dd> 
<dt><code>--remap-inputs-file</code>=<var>file</var></dt> 
<dd>Remap input files based on patterns in <var>file</var>. Each line in the remap file is of the format <code>from-glob=to-file</code> or a comment starting with <code>#</code>.</dd> 
<dt><code>--reproduce</code>=<var>path</var></dt> 
<dd>Write a tar file to <var>path,</var> containing all the input files needed to reproduce the link, a text file called response.txt containing the command line options and a text file called version.txt containing the output of ld.lld --version. The archive when unpacked can be used to re-run the linker with the same options and input files.</dd> 
<dt><code>--retain-symbols-file</code>=<var>file</var></dt> 
<dd>Retain only the symbols listed in the file.</dd> 
<dt><code>--rpath</code>=<var>value</var>, <code>-R</code> <var>value</var></dt> 
<dd>Add a <code>DT_RUNPATH</code> to the output.</dd> 
<dt><code>--rsp-quoting</code>=<var>value</var></dt> 
<dd>Quoting style for response files. The supported values are <code>windows</code> and <code>posix</code>.</dd> 
<dt><code>--script</code>=<var>file</var>, <code>-T</code> <var>file</var></dt> 
<dd>Read linker script from <var>file</var>. If multiple linker scripts are given, they are processed as if they were concatenated in the order they appeared on the command line.</dd> 
<dt><code>--section-start</code>=<var>section</var>=<var>address</var></dt> 
<dd>Set address of section.</dd> 
<dt><code>--shared</code>, <code>--Bsharable</code></dt> 
<dd>Build a shared object.</dd> 
<dt><code>--shuffle-sections</code>=<var>seed</var></dt> 
<dd>Shuffle matched sections using the given seed before mapping them to the output sections. If -1, reverse the section order. If 0, use a random seed.</dd> 
<dt><code>--soname</code>=<var>value</var>, <code>-h</code> <var>value</var></dt> 
<dd>Set <code>DT_SONAME</code> to <var>value</var>.</dd> 
<dt><code>--sort-common</code></dt> 
<dd>This option is ignored for GNU compatibility.</dd> 
<dt><code>--sort-section</code>=<var>value</var></dt> 
<dd>Specifies sections sorting rule when linkerscript is used.</dd> 
<dt><code>--start-lib</code></dt> 
<dd>Start a grouping of objects that should be treated as if they were together in an archive.</dd> 
<dt><code>--strip-all</code>, <code>-s</code></dt> 
<dd>Strip all symbols. Implies <code>--strip-debug</code>.</dd> 
<dt><code>--strip-debug</code>, <code>-S</code></dt> 
<dd>Strip debugging information.</dd> 
<dt><code>--symbol-ordering-file</code>=<var>file</var></dt> 
<dd>Lay out sections in the order specified by <var>file</var>.</dd> 
<dt><code>--sysroot</code>=<var>value</var></dt> 
<dd>Set the system root.</dd> 
<dt><code>--target1-abs</code></dt> 
<dd>Interpret <code>R_ARM_TARGET1</code> as <code>R_ARM_ABS32</code>.</dd> 
<dt><code>--target1-rel</code></dt> 
<dd>Interpret <code>R_ARM_TARGET1</code> as <code>R_ARM_REL32</code>.</dd> 
<dt><code>--target2</code>=<var>type</var></dt> 
<dd>Interpret <code>R_ARM_TARGET2</code> as <var>type</var>, where <var>type</var> is one of <code>rel</code>, <code>abs</code>, or <code>got-rel</code>.</dd> 
<dt><code>--Tbss</code>=<var>value</var></dt> 
<dd>Same as <code>--section-start</code> with <code>.bss</code> as the sectionname.</dd> 
<dt><code>--Tdata</code>=<var>value</var></dt> 
<dd>Same as <code>--section-start</code> with <code>.data</code> as the sectionname.</dd> 
<dt><code>--Ttext</code>=<var>value</var></dt> 
<dd>Same as <code>--section-start</code> with <code>.text</code> as the sectionname.</dd> 
<dt><code>--thinlto-cache-dir</code>=<var>value</var></dt> 
<dd>Path to ThinLTO cached object file directory.</dd> 
<dt><code>--thinlto-cache-policy</code>=<var>value</var></dt> 
<dd>Pruning policy for the ThinLTO cache.</dd> 
<dt><code>--thinlto-jobs</code>=<var>value</var></dt> 
<dd>Number of ThinLTO jobs.</dd> 
<dt><code>--threads</code>=<var>N</var></dt> 
<dd>Number of threads. <code>all</code> (default) means all of concurrent threads supported. <code>1</code> disables multi-threading.</dd> 
<dt><code>--fat-lto-objects</code></dt> 
<dd>Use the .llvm.lto section, which contains LLVM bitcode, in fat LTO object files to perform LTO.</dd> 
<dt><code>--no-fat-lto-objects</code></dt> 
<dd>Ignore the .llvm.lto section in relocatable object files (default).</dd> 
<dt><code>--time-trace</code></dt> 
<dd>Record time trace.</dd> 
<dt><code>--time-trace-file</code>=<var>file</var></dt> 
<dd>Write time trace output to <var>file</var>.</dd> 
<dt><code>--time-trace-granularity</code>=<var>value</var></dt> 
<dd>Minimum time granularity (in microseconds) traced by time profiler.</dd> 
<dt><code>--trace</code></dt> 
<dd>Print the names of the input files.</dd> 
<dt><code>--trace-symbol</code>=<var>symbol</var>, <code>-y</code> <var>symbol</var></dt> 
<dd>Trace references to <var>symbol</var>.</dd> 
<dt><code>--undefined</code>=<var>symbol</var>, <code>-u</code> <var>symbol</var></dt> 
<dd>If <var>symbol</var> is not defined after symbol resolution, and there's a static library that contains an object file defining the symbol, load the member to include the object file in the output file.</dd> 
<dt><code>--undefined-glob</code>=<var>pattern</var></dt> 
<dd>Synonym for <code>--undefined</code>, except that it takes a glob pattern. In a glob pattern, <code>*</code> matches zero or more characters, ? matches any single character, and <code>[...]</code> matches the characters within brackets. All symbols that match a given pattern are handled as if they were given as arguments of <code>--undefined</code>.</dd> 
<dt><code>--unique</code></dt> 
<dd>Creates a separate output section for every orphan input section.</dd> 
<dt><code>--unresolved-symbols</code>=<var>value</var></dt> 
<dd>Determine how to handle unresolved symbols. <var>value</var> may be:  <dl> 
<dt><code>report-all</code></dt> 
<dd>Report unresolved symbols (default).</dd> 
<dt><code>ignore-in-object-files</code></dt> 
<dd>Only report unresolved symbols contained in shared libraries.</dd> 
<dt><code>ignore-in-shared-libs</code></dt> 
<dd>Only report unresolved symbols contained in object files.</dd> 
<dt><code>ignore-all</code></dt> 
<dd>Do not report unresolved symbols.</dd> </dl> </dd> 
<dt><code>--use-android-relr-tags</code></dt> 
<dd>Use SHT_ANDROID_RELR / DT_ANDROID_RELR* tags instead of SHT_RELR / DT_RELR*.</dd> 
<dt><code>-v</code>, <code>-V</code></dt> 
<dd>Display the version number and proceed with linking if object files are specified.</dd> 
<dt><code>--version</code></dt> 
<dd>Display the version number and exit.</dd> 
<dt><code>--verbose</code></dt> 
<dd>Verbose mode.</dd> 
<dt><code>--version-script</code>=<var>file</var></dt> 
<dd>Read version script from <var>file</var>.</dd> 
<dt><code>--warn-backrefs</code></dt> 
<dd>Warn about reverse or cyclic dependencies to or between static archives. This can be used to ensure linker invocation remains compatible with traditional Unix-like linkers.</dd> 
<dt><code>--warn-backrefs-exclude</code>=<var>glob</var></dt> 
<dd>Glob describing an archive (or an object file within --start-lib) which should be ignored for <code>--warn-backrefs</code></dd> 
<dt><code>--warn-common</code></dt> 
<dd>Warn about duplicate common symbols.</dd> 
<dt><code>--warn-ifunc-textrel</code></dt> 
<dd>Warn about using ifunc symbols in conjunction with text relocations. Older versions of glibc library (2.28 and earlier) has a bug that causes the segment that includes ifunc symbols to be marked as not executable when they are relocated. As a result, although the program compiles and links successfully, it gives segmentation fault when the instruction pointer reaches an ifunc symbol. Use -warn-ifunc-textrel to let lld give a warning, if the code may include ifunc symbols, may do text relocations and be linked with an older glibc version. Otherwise, there is no need to use it, as the default value does not give a warning. This flag has been introduced in late 2018, has no counter part in ld and gold linkers, and may be removed in the future.</dd> 
<dt><code>--warn-unresolved-symbols</code></dt> 
<dd>Report unresolved symbols as warnings.</dd> 
<dt><code>--whole-archive</code></dt> 
<dd>Force load of all members in a static library.</dd> 
<dt><code>--why-extract</code>=<var>file</var></dt> 
<dd>Print to a file about why archive members are extracted.</dd> 
<dt><code>--why-live</code>=<var>glob</var></dt> 
<dd>Report a chain of references preventing garbage collection for each symbol matching the glob.</dd> 
<dt><code>--wrap</code>=<var>symbol</var></dt> 
<dd>Redirect <var>symbol</var> references to <var>__wrap_symbol</var> and <var>__real_symbol</var> references to <var>symbol.</var></dd> 
<dt><code>-z</code> <var>option</var></dt> 
<dd>Linker option extensions.  <dl> 
<dt><code>dead-reloc-in-nonalloc</code>=<var>section_glob=value</var></dt> 
<dd>Resolve a relocation in a matched non-SHF_ALLOC section referencing a discarded symbol to <var>value</var> Accepts globs, in the event of a section matching more than one option, the last option takes precedence. An order of least specific to most specific match is recommended.  </dd> 
<dt><code>execstack</code></dt> 
<dd>Make the main stack executable. Stack permissions are recorded in the <code>PT_GNU_STACK</code> segment.  </dd> 
<dt><code>bti-report</code>=<var>[none|warning|error]</var></dt> 
<dd>Specify how to report the missing GNU_PROPERTY_AARCH64_FEATURE_1_BTI property. <code>none</code> is the default, linker will not report the missing property otherwise will be reported as a warning or an error.  </dd> 
<dt><code>cet-report</code>=<var>[none|warning|error]</var></dt> 
<dd>Specify how to report the missing GNU_PROPERTY_X86_FEATURE_1_IBT or GNU_PROPERTY_X86_FEATURE_1_SHSTK properties. <code>none</code> is the default, linker will not report the missing property otherwise will be reported as a warning or an error.  </dd> 
<dt><code>gcs-report</code>=<var>[none|warning|error]</var></dt> 
<dd>Specify how to report missing <code>GNU_PROPERTY_AARCH64_FEATURE_1_GCS</code> property. GNU_PROPERTY_AARCH64_FEATURE_1_GCS indicates object file support for the Guarded Control Stack security feature. <code>none</code> is the default, linker will not report the missing property otherwise will be reported as a warning or an error.  </dd> 
<dt><code>dynamic-undefined-weak</code></dt> 
<dd>Make undefined weak symbols dynamic when the dynamic symbol table is present, if they are referenced from relocatable object files and not forced local by symbol visibility or versioning. Do not make them dynamic when <code>nodynamic-undefined-weak</code> is specified. <code>dynamic-undefined-weak</code> is the default when building a shared object, or when an input shared object is present.  </dd> 
<dt><code>pauth-report</code>=<var>[none|warning|error]</var></dt> 
<dd>Specify how to report the missing GNU_PROPERTY_AARCH64_FEATURE_PAUTH property. <code>none</code> is the default, linker will not report the missing property otherwise will be reported as a warning or an error.  </dd> 
<dt><code>force-bti</code></dt> 
<dd>Force enable AArch64 BTI instruction in PLT, warn if Input ELF file does not have GNU_PROPERTY_AARCH64_FEATURE_1_BTI property.  </dd> 
<dt><code>force-ibt</code></dt> 
<dd>Force enable Intel Indirect Branch Tracking in PLT, warn if an input ELF file does not have GNU_PROPERTY_X86_FEATURE_1_IBT property.  </dd> 
<dt><code>global</code></dt> 
<dd>Sets the <code>DF_1_GLOBAL flag in the</code> <code>DYNAMIC</code> section. Different loaders can decide how to handle this flag on their own.  </dd> 
<dt><code>ifunc-noplt</code></dt> 
<dd>Do not emit PLT entries for ifunc symbols. Instead, emit text relocations referencing the resolver. This is an experimental optimization and only suitable for standalone environments where text relocations do not have the usual drawbacks. This option must be combined with the <code>-z</code> <code>notext</code> option.  </dd> 
<dt><code>initfirst</code></dt> 
<dd>Sets the <code>DF_1_INITFIRST</code> flag to indicate the module should be initialized first.  </dd> 
<dt><code>interpose</code></dt> 
<dd>Set the <code>DF_1_INTERPOSE</code> flag to indicate to the runtime linker that the object is an interposer. During symbol resolution interposers are searched after the application but before other dependencies.  </dd> 
<dt><code>lrodata-after-bss</code></dt> 
<dd>Place .lrodata after .bss.  </dd> 
<dt><code>muldefs</code></dt> 
<dd>Do not error if a symbol is defined multiple times. The first definition will be used. This is a synonym for <code>--allow-multiple-definition.</code>  </dd> 
<dt><code>nocombreloc</code></dt> 
<dd>Disable combining and sorting multiple relocation sections.  </dd> 
<dt><code>nocopyreloc</code></dt> 
<dd>Disable the creation of copy relocations.  </dd> 
<dt><code>nodefaultlib</code></dt> 
<dd>Set the <code>DF_1_NODEFLIB</code> flag to indicate that default library search paths should be ignored.  </dd> 
<dt><code>nodelete</code></dt> 
<dd>Set the <code>DF_1_NODELETE</code> flag to indicate that the object cannot be unloaded from a process.  </dd> 
<dt><code>nodlopen</code></dt> 
<dd>Set the <code>DF_1_NOOPEN</code> flag to indicate that the object may not be opened by <a href="/docs/linux/man/3-dlopen/">dlopen</a>(3).  </dd> 
<dt><code>nognustack</code></dt> 
<dd>Do not emit the <code>PT_GNU_STACK</code> segment.  </dd> 
<dt><code>norelro</code></dt> 
<dd>Do not indicate that portions of the object should be mapped read-only after initial relocation processing. The object will omit the <code>PT_GNU_RELRO</code> segment.  </dd> 
<dt><code>nosectionheader</code></dt> 
<dd>Don't generate the section header table.  </dd> 
<dt><code>notext</code></dt> 
<dd>Allow relocations against read-only segments. Sets the <code>DT_TEXTREL flag in the</code> <code>DYNAMIC</code> section.  </dd> 
<dt><code>now</code></dt> 
<dd>Set the <code>DF_BIND_NOW</code> flag to indicate that the run-time loader should perform all relocation processing as part of object initialization. By default relocations may be performed on demand.  </dd> 
<dt><code>origin</code></dt> 
<dd>Set the <code>DF_ORIGIN</code> flag to indicate that the object requires $ORIGIN processing.  </dd> 
<dt><code>pac-plt</code></dt> 
<dd>AArch64 only, use pointer authentication in PLT.  </dd> 
<dt><code>pack-relative-relocs</code></dt> 
<dd>Similar to <code>-pack-dyn-relocs=relr</code> , but synthesizes the GLIBC_ABI_DT_RELR version dependency if there is a GLIBC_2.* version dependency. glibc ld.so rejects loading a dynamically linked object without the GLIBC_ABI_DT_RELR version dependency.  </dd> 
<dt><code>rel</code></dt> 
<dd>Use REL format for dynamic relocations.  </dd> 
<dt><code>rela</code></dt> 
<dd>Use RELA format for dynamic relocations.  </dd> 
<dt><code>retpolineplt</code></dt> 
<dd>Emit retpoline format PLT entries as a mitigation for CVE-2017-5715.  </dd> 
<dt><code>rodynamic</code></dt> 
<dd>Make the <code>.dynamic</code> section read-only. The <code>DT_DEBUG</code> tag will not be emitted.  </dd> 
<dt><code>separate-loadable-segments</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>separate-code</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>noseparate-code</code></dt> 
<dd>Specify whether two adjacent PT_LOAD segments are allowed to overlap in pages. <code>noseparate-code</code> (default) allows overlap. <code>separate-code</code> allows overlap between two executable segments, or two non-executable segments. <code>separate-loadable-segments</code> disallows overlap.  </dd> 
<dt><code>shstk</code></dt> 
<dd>x86 only, use shadow stack.  </dd> 
<dt><code>gcs</code>=<var>[implicit|never|always]</var></dt> 
<dd>Specifies how the <code>GNU_PROPERTY_AARCH64_FEATURE_1_GCS</code> bit is set in the output ELF file. When set, it indicates support for the Guarded Control Stack (GCS) security feature. <code>implicit</code> (default) The GCS feature bit is set if all input relocatable files have a .note.gnu.property section containing the GNU_PROPERTY_AARCH64_FEATURE_1_GCS bit. <code>never</code> clears the GCS feature bit regardless of input relocatable files' markings. <code>always</code> sets the GCS feature bit regardless of input object markings.  </dd> 
<dt><code>stack-size</code>=<var>size</var></dt> 
<dd>Set the main thread's stack size to <var>size</var>. The stack size is recorded as the size of the <var>size</var>. <code>PT_GNU_STACK</code> program segment.  </dd> 
<dt><code>start-stop-gc</code></dt> 
<dd>Don't let __start_/__stop_ references retain the associated C identifier name sections (default).  </dd> 
<dt><code>nostart-stop-gc</code></dt> 
<dd>Let __start_/__stop_ references retain the associated C identifier name sections.  </dd> 
<dt><code>text</code></dt> 
<dd>Do not allow relocations against read-only segments. This is the default.  </dd> 
<dt><code>nobtcfi</code></dt> 
<dd>Create a <code>PT_OPENBSD_NOBTCFI</code> segment.  </dd> 
<dt><code>wxneeded</code></dt> 
<dd>Create a <code>PT_OPENBSD_WXNEEDED</code> segment.</dd> </dl> </dd>
</dl>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>LLD_REPRODUCE</code></dt> 
<dd>Create a reproduce tarball with the specified filename. If <code>--reproduce</code> is specified, <code>--reproduce</code> takes precedence.</dd> 
<dt><code>LLD_VERSION</code></dt> 
<dd>ld.lld creates a section named <code>.comment</code> containing the LLD version string. The version string can be overridden by this environment variable, which is useful to eliminate differences in the binary caused by LLD version number differences.</dd>
</dl>
 <h2>IMPLEMENTATION NOTES</h2>
<p><code>ld.lld</code>'s handing of archive files (those with a .a file extension) is different from traditional linkers used on Unix-like systems.</p>
<p>Traditional linkers maintain a set of undefined symbols during linking. The linker processes each file in the order in which it appears on the command line, until the set of undefined symbols becomes empty. An object file is linked into the output object when it is encountered, with its undefined symbols added to the set. Upon encountering an archive file a traditional linker searches the objects contained therein, and processes those that satisfy symbols in the unresolved set.</p>
<p>Handling mutually dependent archives may be awkward when using a traditional linker. Archive files may have to be specified multiple times, or the special command line options <code>--start-group</code> and <code>--end-group</code> may be used to have the linker loop over the files in the group until no new symbols are added to the set.</p>
<p><code>ld.lld</code> records all symbols found in objects and archives as it iterates over command line arguments. When <code>ld.lld</code> encounters an undefined symbol that can be resolved by an object file contained in a previously processed archive file, it immediately extracts and links it into the output object.</p>
<p>With certain archive inputs <code>ld.lld</code> may produce different results compared to traditional linkers. In practice, large bodies of third party software have been linked with <code>ld.lld</code> without material issues.</p>
<p>The <code>--warn-backrefs</code> option may be used to identify a linker invocation that may be incompatible with traditional Unix-like linker behavior.</p>
