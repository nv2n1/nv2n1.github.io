---

title: "x86_64-linux-gnu-gold(1)"
name: "x86_64-linux-gnu-gold"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-gold/"
description: "gold – The GNU ELF linker"
---

<p> gold &#8211; The GNU ELF linker </p>
<h2>SYNOPSIS</h2>
<p> <code>ld.gold</code> [<i>options</i>] <i>file</i>&#8230;</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--help</code></dt>
<dd> Report usage information</dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> Report version information</dd>
<dt><code>-V</code></dt>
<dd> Report version and target information</dd>
<dt><code>--add-needed</code></dt>
<dd> Not supported</dd>
<dt><code>--no-add-needed</code></dt>
<dd> Do not copy DT_NEEDED tags from shared libraries (default)</dd>
<dt> <code>--allow-multiple-definition</code> Allow multiple definitions of symbols</dt>
<dt><code>--no-allow-multiple-definition</code></dt>
<dd>Do not allow multiple definitions (default)</dd>
<dt><code>--allow-shlib-undefined</code></dt>
<dd> Allow unresolved references in shared libraries</dd>
<dt><code>--no-allow-shlib-undefined</code></dt>
<dd> Do not allow unresolved references in shared libraries (default)</dd>
<dt><code>--apply-dynamic-relocs</code></dt>
<dd> Apply link-time values for dynamic relocations (default)</dd>
<dt><code>--no-apply-dynamic-relocs</code></dt>
<dd> (aarch64 only) Do not apply link-time values for dynamic relocations</dd>
<dt><code>--as-needed</code></dt>
<dd> Use DT_NEEDED only for shared libraries that are used</dd>
<dt><code>--no-as-needed</code></dt>
<dd> Use DT_NEEDED for all shared libraries (default)</dd>
<dt><code>-assert</code> [ignored]</dt>
<dd> Ignored</dd>
<dt><code>-b</code> [elf,binary], <code>--format</code> [elf,binary]</dt>
<dd> Set input format</dd>
<dt><code>--be8</code></dt>
<dd> Output BE8 format image</dd>
<dt><code>--build-id</code> [=STYLE]</dt>
<dd> Generate build ID note</dd>
<dt><code>--build-id-chunk-size-for-treehash</code> SIZE</dt>
<dd> Chunk size for &#8216;&#8211;build-id=tree&#8217;</dd>
<dt><code>--build-id-min-file-size-for-treehash</code> SIZE</dt>
<dd> Minimum output file size for &#8216;&#8211;build-id=tree&#8217; to work differently than &#8216;&#8211;build-id=sha1&#8217;</dd>
<dt> <code>-Bdynamic</code> <code>-l</code> searches for shared libraries (default)</dt>
<dt> <code>-Bstatic</code> <code>-l</code> does not search for shared libraries</dt>
<dt><code>-dy</code></dt>
<dd>alias for <code>-Bdynamic</code> (default)</dd>
<dt><code>-dn</code></dt>
<dd> alias for <code>-Bstatic</code></dd>
<dt><code>-Bgroup</code></dt>
<dd> Use group name lookup rules for shared library</dd>
<dt><code>-Bshareable</code></dt>
<dd> Generate shared library (alias for <code>-G</code>/-shared)</dd>
<dt><code>-Bno-symbolic</code></dt>
<dd> Don&#8217;t bind default visibility defined symbols locally for <code>-shared</code> (default)</dd>
<dt><code>-Bsymbolic-functions</code></dt>
<dd> Bind default visibility defined function symbols locally for <code>-shared</code></dd>
<dt><code>-Bsymbolic</code></dt>
<dd> Bind default visibility defined symbols locally for <code>-shared</code></dd>
<dt><code>--check-sections</code></dt>
<dd> Check segment addresses for overlaps (default)</dd>
<dt><code>--no-check-sections</code></dt>
<dd> Do not check segment addresses for overlaps</dd>
<dt><code>--compress-debug-sections</code> [none,zlib,zlib-gnu,zlib-gabi]</dt>
<dd> Compress .debug_* sections in the output file</dd>
<dt><code>--copy-dt-needed-entries</code></dt>
<dd> Not supported</dd>
<dt> <code>--no-copy-dt-needed-entries</code> Do not copy DT_NEEDED tags from shared libraries (default)</dt>
<dt><code>--cref</code></dt>
<dd>Output cross reference table</dd>
<dt><code>--no-cref</code></dt>
<dd> Do not output cross reference table (default)</dd>
<dt><code>--ctors-in-init-array</code></dt>
<dd> Use DT_INIT_ARRAY for all constructors (default)</dd>
<dt><code>--no-ctors-in-init-array</code></dt>
<dd> Handle constructors as directed by compiler</dd>
<dt><code>-d</code>, <code>--define-common</code></dt>
<dd> Define common symbols</dd>
<dt><code>--no-define-common</code></dt>
<dd> Do not define common symbols in relocatable output (default)</dd>
<dt><code>-dc</code></dt>
<dd> Alias for <code>-d</code></dd>
<dt><code>-dp</code></dt>
<dd> Alias for <code>-d</code></dd>
<dt><code>--debug</code> [all,files,script,task][,&#8230;]</dt>
<dd> Turn on debugging</dd>
<dt><code>--defsym</code> SYMBOL=EXPRESSION</dt>
<dd> Define a symbol</dd>
<dt><code>--demangle</code> [=STYLE]</dt>
<dd> Demangle C++ symbols in log messages</dd>
<dt><code>--no-demangle</code></dt>
<dd> Do not demangle C++ symbols in log messages</dd>
<dt><code>--dependency-file</code> FILE</dt>
<dd> Write a dependency file listing all files read</dd>
<dt><code>--detect-odr-violations</code></dt>
<dd> Look for violations of the C++ One Definition Rule</dd>
<dt><code>--no-detect-odr-violations</code></dt>
<dd> Do not look for violations of the C++ One Definition Rule (default)</dd>
<dt><code>--dynamic-list-data</code></dt>
<dd> Add data symbols to dynamic symbols</dd>
<dt><code>--dynamic-list-cpp-new</code></dt>
<dd> Add C++ operator new/delete to dynamic symbols</dd>
<dt> <code>--dynamic-list-cpp-typeinfo</code> Add C++ typeinfo to dynamic symbols</dt>
<dt><code>--dynamic-list</code> FILE</dt>
<dd>Read a list of dynamic symbols</dd>
<dt><code>--emit-stub-syms</code></dt>
<dd> (PowerPC only) Label linker stubs with a symbol (default)</dd>
<dt><code>--no-emit-stub-syms</code></dt>
<dd> (PowerPC only) Do not label linker stubs with a symbol</dd>
<dt> <code>-e</code> ADDRESS, <code>--entry</code> ADDRESS Set program start address</dt>
<dt><code>--eh-frame-hdr</code></dt>
<dd>Create exception frame header</dd>
<dt><code>--no-eh-frame-hdr</code></dt>
<dd> Do not create exception frame header (default)</dd>
<dt><code>--enable-new-dtags</code></dt>
<dd> Enable use of DT_RUNPATH (default)</dd>
<dt><code>--disable-new-dtags</code></dt>
<dd> Disable use of DT_RUNPATH</dd>
<dt><code>--no-enum-size-warning</code></dt>
<dd> (ARM only) Do not warn about objects with incompatible enum sizes</dd>
<dt><code>--exclude-libs</code> lib,lib &#8230;</dt>
<dd> Exclude libraries from automatic export</dd>
<dt><code>-E</code>, <code>--export-dynamic</code></dt>
<dd> Export all dynamic symbols</dd>
<dt><code>--no-export-dynamic</code></dt>
<dd> Do not export all dynamic symbols (default)</dd>
<dt><code>--export-dynamic-symbol</code> SYMBOL</dt>
<dd> Export SYMBOL to dynamic symbol table</dd>
<dt><code>-EB</code></dt>
<dd> Link big-endian objects.</dd>
<dt><code>-EL</code></dt>
<dd> Link little-endian objects.</dd>
<dt> <code>-f</code> SHLIB, <code>--auxiliary</code> SHLIB Auxiliary filter for shared object symbol table</dt>
<dt><code>-F</code> SHLIB, <code>--filter</code> SHLIB</dt>
<dd>Filter for shared object symbol table</dd>
<dt><code>--fatal-warnings</code></dt>
<dd> Treat warnings as errors</dd>
<dt><code>--no-fatal-warnings</code></dt>
<dd> Do not treat warnings as errors (default)</dd>
<dt><code>-fini</code> SYMBOL</dt>
<dd> Call SYMBOL at unload-time</dd>
<dt><code>--fix-arm1176</code></dt>
<dd> (ARM only) Fix binaries for ARM1176 erratum (default)</dd>
<dt><code>--no-fix-arm1176</code></dt>
<dd> (ARM only) Do not fix binaries for ARM1176 erratum</dd>
<dt><code>--fix-cortex-a8</code></dt>
<dd> (ARM only) Fix binaries for Cortex-A8 erratum</dd>
<dt><code>--no-fix-cortex-a8</code></dt>
<dd> (ARM only) Do not fix binaries for Cortex-A8 erratum (default)</dd>
<dt><code>--fix-cortex-a53-843419</code></dt>
<dd> (AArch64 only) Fix Cortex-A53 erratum 843419</dd>
<dt><code>--no-fix-cortex-a53-843419</code></dt>
<dd> (AArch64 only) Do not fix Cortex-A53 erratum 843419 (default)</dd>
<dt><code>--fix-cortex-a53-835769</code></dt>
<dd> (AArch64 only) Fix Cortex-A53 erratum 835769</dd>
<dt><code>--no-fix-cortex-a53-835769</code></dt>
<dd> (AArch64 only) Do not fix Cortex-A53 erratum 835769 (default)</dd>
<dt><code>--fix-v4bx</code></dt>
<dd> (ARM only) Rewrite BX rn as MOV pc, rn for ARMv4</dd>
<dt><code>--fix-v4bx-interworking</code></dt>
<dd> (ARM only) Rewrite BX rn branch to ARMv4 interworking veneer</dd>
<dt><code>-fuse-ld</code> [gold,bfd]</dt>
<dd> Ignored for GCC linker option compatibility</dd>
<dt><code>-g</code></dt>
<dd> Ignored</dd>
<dt><code>--gc-sections</code></dt>
<dd> Remove unused sections</dd>
<dt><code>--no-gc-sections</code></dt>
<dd> Don&#8217;t remove unused sections (default)</dd>
<dt><code>--gdb-index</code></dt>
<dd> Generate .gdb_index section</dd>
<dt><code>--no-gdb-index</code></dt>
<dd> Do not generate .gdb_index section (default)</dd>
<dt><code>--gnu-unique</code></dt>
<dd> Enable STB_GNU_UNIQUE symbol binding (default)</dd>
<dt><code>--no-gnu-unique</code></dt>
<dd> Disable STB_GNU_UNIQUE symbol binding</dd>
<dt><code>-G</code>, <code>-shared</code></dt>
<dd> Generate shared library</dd>
<dt><code>-h</code> FILENAME, <code>-soname</code> FILENAME</dt>
<dd> Set shared library name</dd>
<dt><code>--hash-bucket-empty-fraction</code> FRACTION</dt>
<dd> Min fraction of empty buckets in dynamic hash</dd>
<dt><code>--hash-style</code> [sysv,gnu,both]</dt>
<dd> Dynamic hash style</dd>
<dt><code>-i</code></dt>
<dd> Alias for <code>-r</code></dd>
<dt><code>--icf</code> [none,all,safe]</dt>
<dd> Identical Code Folding. &#8216;&#8211;icf=safe&#8217; Folds ctors, dtors and functions whose pointers are definitely not taken</dd>
<dt><code>--icf-iterations</code> COUNT</dt>
<dd> Number of iterations of ICF (default 3)</dd>
<dt><code>--incremental</code></dt>
<dd> Do an incremental link if possible; otherwise, do a full link and prepare output for incremental linking</dd>
<dt><code>--no-incremental</code></dt>
<dd> Do a full link (default)</dd>
<dt><code>--incremental-full</code></dt>
<dd> Do a full link and prepare output for incremental linking</dd>
<dt><code>--incremental-update</code></dt>
<dd> Do an incremental link; exit if not possible</dd>
<dt><code>--incremental-base</code> FILE</dt>
<dd> Set base file for incremental linking (default is output file)</dd>
<dt><code>--incremental-changed</code></dt>
<dd> Assume files changed</dd>
<dt><code>--incremental-unchanged</code></dt>
<dd> Assume files didn&#8217;t change</dd>
<dt><code>--incremental-unknown</code></dt>
<dd> Use timestamps to check files (default)</dd>
<dt><code>--incremental-startup-unchanged</code></dt>
<dd> Assume startup files unchanged (files preceding this option)</dd>
<dt> <code>--incremental-patch</code> PERCENT Amount of extra space to allocate for patches (default 10)</dt>
<dt><code>-init</code> SYMBOL</dt>
<dd>Call SYMBOL at load-time</dd>
<dt><code>-I</code> PROGRAM, <code>--dynamic-linker</code> PROGRAM</dt>
<dd> Set dynamic linker path</dd>
<dt><code>--just-symbols</code> FILE</dt>
<dd> Read only symbol values from FILE</dd>
<dt><code>--keep-files-mapped</code></dt>
<dd> Keep files mapped across passes (default)</dd>
<dt><code>--no-keep-files-mapped</code></dt>
<dd> Release mapped files after each pass</dd>
<dt><code>--keep-unique</code> SYMBOL</dt>
<dd> Do not fold this symbol during ICF</dd>
<dt><code>-l</code> LIBNAME, <code>--library</code> LIBNAME</dt>
<dd> Search for library LIBNAME</dd>
<dt><code>--ld-generated-unwind-info</code></dt>
<dd> Generate unwind information for PLT (default)</dd>
<dt><code>--no-ld-generated-unwind-info</code></dt>
<dd> Do not generate unwind information for PLT</dd>
<dt><code>-L</code> DIR, <code>--library-path</code> DIR</dt>
<dd> Add directory to search path</dd>
<dt><code>--long-plt</code></dt>
<dd> (ARM only) Generate long PLT entries</dd>
<dt><code>--no-long-plt</code></dt>
<dd> (ARM only) Do not generate long PLT entries (default)</dd>
<dt><code>-m</code> EMULATION</dt>
<dd> Set GNU linker emulation; obsolete</dd>
<dt><code>--map-whole-files</code></dt>
<dd> Map whole files to memory (default)</dd>
<dt><code>--no-map-whole-files</code></dt>
<dd> Map relevant file parts to memory</dd>
<dt><code>--merge-exidx-entries</code></dt>
<dd> (ARM only) Merge exidx entries in debuginfo (default)</dd>
<dt><code>--no-merge-exidx-entries</code></dt>
<dd> (ARM only) Do not merge exidx entries in debuginfo</dd>
<dt><code>--mmap-output-file</code></dt>
<dd> Map the output file for writing (default)</dd>
<dt><code>--no-mmap-output-file</code></dt>
<dd> Do not map the output file for writing</dd>
<dt><code>-M</code>, <code>--print-map</code></dt>
<dd> Write map file on standard output</dd>
<dt><code>-Map</code> MAPFILENAME</dt>
<dd> Write map file</dd>
<dt><code>-n</code>, <code>--nmagic</code></dt>
<dd> Do not page align data</dd>
<dt><code>-N</code>, <code>--omagic</code></dt>
<dd> Do not page align data, do not make text readonly</dd>
<dt><code>--no-omagic</code></dt>
<dd> Page align data, make text readonly (default)</dd>
<dt><code>--no-keep-memory</code></dt>
<dd> Use less memory and more disk I/O (included only for compatibility with GNU ld)</dd>
<dt><code>--no-undefined</code></dt>
<dd> Report undefined symbols (even with <code>--shared</code>)</dd>
<dt><code>--noinhibit-exec</code></dt>
<dd> Create an output file even if errors occur</dd>
<dt><code>-nostdlib</code></dt>
<dd> Only search directories specified on the command line</dd>
<dt><code>-o</code> FILE, <code>--output</code> FILE</dt>
<dd> Set output file name</dd>
<dt><code>--oformat</code> [binary]</dt>
<dd> Set output format</dd>
<dt><code>-O</code> LEVEL, <code>-optimize</code> LEVEL</dt>
<dd> Optimize output file size</dd>
<dt><code>--orphan-handling</code> [place,discard,warn,error]</dt>
<dd> Orphan section handling</dd>
<dt><code>-p</code></dt>
<dd> Ignored for ARM compatibility</dd>
<dt><code>-pie</code></dt>
<dd> Create a position independent executable</dd>
<dt><code>-no-pie</code></dt>
<dd> Do not create a position independent executable (default)</dd>
<dt><code>--pic-executable</code></dt>
<dd> Create a position independent executable</dd>
<dt><code>--no-pic-executable</code></dt>
<dd> Do not create a position independent executable (default)</dd>
<dt><code>--pic-veneer</code></dt>
<dd> Force PIC sequences for ARM/Thumb interworking veneers</dd>
<dt><code>-no-pipeline-knowledge</code></dt>
<dd> (ARM only) Ignore for backward compatibility (default)</dd>
<dt><code>--plt-align</code> [=P2ALIGN]</dt>
<dd> (PowerPC only) Align PLT call stubs to fit cache lines</dd>
<dt><code>--plt-localentry</code></dt>
<dd> (PowerPC64 only) Optimize calls to ELFv2 localentry:0 functions</dd>
<dt><code>--no-plt-localentry</code></dt>
<dd> (PowerPC64 only) Don&#8217;t optimize ELFv2 calls (default)</dd>
<dt><code>--plt-static-chain</code></dt>
<dd> (PowerPC64 only) PLT call stubs should load r11</dd>
<dt><code>--no-plt-static-chain</code></dt>
<dd> (PowerPC64 only) PLT call stubs should not load r11 (default)</dd>
<dt><code>--plt-thread-safe</code></dt>
<dd> (PowerPC64 only) PLT call stubs with load-load barrier</dd>
<dt><code>--no-plt-thread-safe</code></dt>
<dd> (PowerPC64 only) PLT call stubs without barrier (default)</dd>
<dt><code>--plugin</code> PLUGIN</dt>
<dd> Load a plugin library</dd>
<dt><code>--plugin-opt</code> OPTION</dt>
<dd> Pass an option to the plugin</dd>
<dt><code>--posix-fallocate</code></dt>
<dd> Use posix_fallocate to reserve space in the output file (default)</dd>
<dt><code>--no-posix-fallocate</code></dt>
<dd> Use fallocate or ftruncate to reserve space</dd>
<dt><code>--power10-stubs</code> [=auto,no,yes]</dt>
<dd> (PowerPC64 only) stubs use power10 insns</dd>
<dt><code>--no-power10-stubs</code></dt>
<dd> (PowerPC64 only) stubs do not use power10 insns</dd>
<dt><code>--preread-archive-symbols</code></dt>
<dd> Preread archive symbols when multi-threaded</dd>
<dt><code>--print-gc-sections</code></dt>
<dd> List removed unused sections on stderr</dd>
<dt><code>--no-print-gc-sections</code></dt>
<dd> Do not list removed unused sections (default)</dd>
<dt><code>--print-icf-sections</code></dt>
<dd> List folded identical sections on stderr</dd>
<dt><code>--no-print-icf-sections</code></dt>
<dd> Do not list folded identical sections (default)</dd>
<dt><code>--print-output-format</code></dt>
<dd> Print default output format</dd>
<dt><code>--print-symbol-counts</code> FILENAME</dt>
<dd> Print symbols defined and used for each input</dd>
<dt><code>--push-state</code></dt>
<dd> Save the state of flags related to input files</dd>
<dt><code>--pop-state</code></dt>
<dd> Restore the state of flags related to input files</dd>
<dt><code>-q</code>, <code>--emit-relocs</code></dt>
<dd> Generate relocations in output</dd>
<dt><code>-Qy</code></dt>
<dd> Ignored for SVR4 compatibility</dd>
<dt><code>-r</code>, <code>-relocatable</code></dt>
<dd> Generate relocatable output</dd>
<dt><code>--relax</code></dt>
<dd> Relax branches on certain targets</dd>
<dt><code>--no-relax</code></dt>
<dd> Do not relax branches (default)</dd>
<dt><code>--retain-symbols-file</code> FILE</dt>
<dd> keep only symbols listed in this file</dd>
<dt><code>--rosegment</code></dt>
<dd> Put read-only non-executable sections in their own segment</dd>
<dt><code>--no-rosegment</code></dt>
<dd> Do not put read-only non-executable sections in their own segment (default)</dd>
<dt><code>--rosegment-gap</code> OFFSET</dt>
<dd> Set offset between executable and read-only segments</dd>
<dt><code>-R</code> DIR</dt>
<dd> Add DIR to runtime search path</dd>
<dt><code>-rpath</code> DIR</dt>
<dd> Add DIR to runtime search path</dd>
<dt><code>--rpath-link</code> DIR</dt>
<dd> Add DIR to link time shared library search path</dd>
<dt><code>-s</code>, <code>--strip-all</code></dt>
<dd> Strip all symbols</dd>
<dt><code>-S</code>, <code>--strip-debug</code></dt>
<dd> Strip debugging information</dd>
<dt><code>--strip-debug-non-line</code></dt>
<dd> Emit only debug line number information</dd>
<dt><code>--strip-debug-gdb</code></dt>
<dd> Strip debug symbols that are unused by gdb (at least versions &lt;= 7.4)</dd>
<dt><code>--strip-lto-sections</code></dt>
<dd> Strip LTO intermediate code sections (default)</dd>
<dt><code>--section-ordering-file</code> FILENAME</dt>
<dd> Layout sections in the order specified</dd>
<dt><code>--section-start</code> SECTION=ADDRESS</dt>
<dd> Set address of section</dd>
<dt><code>--secure-plt</code></dt>
<dd> (PowerPC only) Use new-style PLT (default)</dd>
<dt><code>--sort-common</code> [={ascending,descending}]</dt>
<dd> Sort common symbols by alignment</dd>
<dt><code>--sort-section</code> [none,name]</dt>
<dd> Sort sections by name. &#8216;&#8211;no-text-reorder&#8217; will override &#8216;&#8211;sort-section=name&#8217; for .text</dd>
<dt><code>--spare-dynamic-tags</code> COUNT</dt>
<dd> Dynamic tag slots to reserve (default 5)</dd>
<dt><code>--stub-group-size</code> SIZE</dt>
<dd> (ARM, PowerPC only) The maximum distance from instructions in a group of sections to their stubs. Negative values mean stubs are always after the group. 1 means use default size</dd>
<dt><code>--stub-group-multi</code></dt>
<dd> (PowerPC only) Allow a group of stubs to serve multiple output sections (default)</dd>
<dt><code>--no-stub-group-multi</code></dt>
<dd> (PowerPC only) Each output section has its own stubs</dd>
<dt><code>--split-stack-adjust-size</code> SIZE</dt>
<dd> Stack size when <code>-fsplit-stack</code> function calls non-split</dd>
<dt><code>-static</code></dt>
<dd> Do not link against shared libraries</dd>
<dt><code>--start-lib</code></dt>
<dd> Start a library</dd>
<dt><code>--end-lib</code></dt>
<dd> End a library</dd>
<dt><code>--stats</code></dt>
<dd> Print resource usage statistics</dd>
<dt><code>--sysroot</code> DIR</dt>
<dd> Set target system root directory</dd>
<dt><code>-t</code>, <code>--trace</code></dt>
<dd> Print the name of each input file</dd>
<dt><code>--target1-abs</code></dt>
<dd> (ARM only) Force R_ARM_TARGET1 type to R_ARM_ABS32</dd>
<dt><code>--target1-rel</code></dt>
<dd> (ARM only) Force R_ARM_TARGET1 type to R_ARM_REL32</dd>
<dt><code>--target2</code> [rel, abs, got-rel</dt>
<dd> (ARM only) Set R_ARM_TARGET2 relocation type</dd>
<dt><code>--text-reorder</code></dt>
<dd> Enable text section reordering for GCC section names (default)</dd>
<dt><code>--no-text-reorder</code></dt>
<dd> Disable text section reordering for GCC section names</dd>
<dt><code>--threads</code></dt>
<dd> Run the linker multi-threaded</dd>
<dt><code>--no-threads</code></dt>
<dd> Do not run the linker multi-threaded (default)</dd>
<dt><code>--thread-count</code> COUNT</dt>
<dd> Number of threads to use</dd>
<dt><code>--thread-count-initial</code> COUNT</dt>
<dd> Number of threads to use in initial pass</dd>
<dt> <code>--thread-count-middle</code> COUNT Number of threads to use in middle pass</dt>
<dt><code>--thread-count-final</code> COUNT</dt>
<dd>Number of threads to use in final pass</dd>
<dt><code>--tls-optimize</code></dt>
<dd> (PowerPC/64 only) Optimize GD/LD/IE code to IE/LE (default)</dd>
<dt><code>--no-tls-optimize</code></dt>
<dd> (PowerPC/64 only) Don&#8221;&#8217;t try to optimize TLS accesses</dd>
<dt><code>--tls-get-addr-optimize</code></dt>
<dd> (PowerPC/64 only) Use a special __tls_get_addr call (default)</dd>
<dt><code>--no-tls-get-addr-optimize</code></dt>
<dd> (PowerPC/64 only) Don&#8217;t use a special __tls_get_addr call</dd>
<dt><code>--toc-optimize</code></dt>
<dd> (PowerPC64 only) Optimize TOC code sequences (default)</dd>
<dt><code>--no-toc-optimize</code></dt>
<dd> (PowerPC64 only) Don&#8217;t optimize TOC code sequences</dd>
<dt><code>--toc-sort</code></dt>
<dd> (PowerPC64 only) Sort TOC and GOT sections (default)</dd>
<dt><code>--no-toc-sort</code></dt>
<dd> (PowerPC64 only) Don&#8217;t sort TOC and GOT sections</dd>
<dt><code>-T</code> FILE, <code>--script</code> FILE</dt>
<dd> Read linker script</dd>
<dt><code>-Tbss</code> ADDRESS</dt>
<dd> Set the address of the bss segment</dd>
<dt><code>-Tdata</code> ADDRESS</dt>
<dd> Set the address of the data segment</dd>
<dt><code>-Ttext</code> ADDRESS</dt>
<dd> Set the address of the text segment</dd>
<dt><code>-Ttext-segment</code> ADDRESS</dt>
<dd> Set the address of the text segment</dd>
<dt><code>-Trodata-segment</code> ADDRESS</dt>
<dd> Set the address of the rodata segment</dd>
<dt><code>-u</code> SYMBOL, <code>--undefined</code> SYMBOL</dt>
<dd> Create undefined reference to SYMBOL</dd>
<dt><code>--unresolved-symbols</code> ignore-all,report-all,ignore-in-object-files,ignore-in-shared-libs</dt>
<dd> How to handle unresolved symbols</dd>
<dt><code>--verbose</code></dt>
<dd> Alias for <code>--debug</code>=<i>files</i></dd>
<dt><code>--version-script</code> FILE</dt>
<dd> Read version script</dd>
<dt><code>--warn-common</code></dt>
<dd> Warn about duplicate common symbols</dd>
<dt><code>--no-warn-common</code></dt>
<dd> Do not warn about duplicate common symbols (default)</dd>
<dt><code>--warn-constructors</code></dt>
<dd> Ignored</dd>
<dt><code>--no-warn-constructors</code></dt>
<dd> Ignored</dd>
<dt><code>--warn-drop-version</code></dt>
<dd> Warn when discarding version information</dd>
<dt><code>--no-warn-drop-version</code></dt>
<dd> Do not warn when discarding version information (default)</dd>
<dt><code>--warn-execstack</code></dt>
<dd> Warn if the stack is executable</dd>
<dt><code>--no-warn-execstack</code></dt>
<dd> Do not warn if the stack is executable (default)</dd>
<dt><code>--no-warn-mismatch</code></dt>
<dd> Don&#8217;t warn about mismatched input files</dd>
<dt><code>--warn-multiple-gp</code></dt>
<dd> Ignored</dd>
<dt><code>--warn-search-mismatch</code></dt>
<dd> Warn when skipping an incompatible library (default)</dd>
<dt><code>--no-warn-search-mismatch</code></dt>
<dd> Don&#8217;t warn when skipping an incompatible library</dd>
<dt><code>--warn-shared-textrel</code></dt>
<dd> Warn if text segment is not shareable</dd>
<dt><code>--no-warn-shared-textrel</code></dt>
<dd> Do not warn if text segment is not shareable (default)</dd>
<dt><code>--warn-unresolved-symbols</code></dt>
<dd> Report unresolved symbols as warnings</dd>
<dt><code>--error-unresolved-symbols</code></dt>
<dd> Report unresolved symbols as errors (default)</dd>
<dt><code>-z</code> buildd</dt>
<dd> Dummy z option</dd>
<dt><code>--no-wchar-size-warning</code></dt>
<dd> (ARM only) Do not warn about objects with incompatible wchar_t sizes</dd>
<dt><code>--weak-unresolved-symbols</code></dt>
<dd> Convert unresolved symbols to weak references</dd>
<dt><code>--whole-archive</code></dt>
<dd> Include all archive contents</dd>
<dt><code>--no-whole-archive</code></dt>
<dd> Include only needed archive contents (default)</dd>
<dt><code>--wrap</code> SYMBOL</dt>
<dd> Use wrapper functions for SYMBOL</dd>
<dt><code>-x</code>, <code>--discard-all</code></dt>
<dd> Delete all local symbols</dd>
<dt><code>-X</code>, <code>--discard-locals</code></dt>
<dd> Delete all temporary local symbols</dd>
<dt><code>--discard-none</code></dt>
<dd> Keep all local symbols</dd>
<dt><code>-y</code> SYMBOL, <code>--trace-symbol</code> SYMBOL</dt>
<dd> Trace references to symbol</dd>
<dt><code>--undefined-version</code></dt>
<dd> Allow unused version in script (default)</dd>
<dt><code>--no-undefined-version</code></dt>
<dd> Do not allow unused version in script</dd>
<dt><code>-Y</code> PATH</dt>
<dd> Default search path for Solaris compatibility</dd>
<dt>-(, <code>--start-group</code></dt>
<dd> Start a library search group</dd>
<dt>-), <code>--end-group</code></dt>
<dd> End a library search group</dd>
<dt><code>-z</code> bndplt</dt>
<dd> (x86-64 only) Generate a BND PLT for Intel MPX</dd>
<dt><code>-z</code> nobndplt</dt>
<dd> Generate a regular PLT (default)</dd>
<dt><code>-z</code> combreloc</dt>
<dd> Sort dynamic relocs (default)</dd>
<dt><code>-z</code> nocombreloc</dt>
<dd> Do not sort dynamic relocs</dd>
<dt><code>-z</code> common-page-size=SIZE</dt>
<dd> Set common page size to SIZE</dd>
<dt><code>-z</code> defs</dt>
<dd> Report undefined symbols (even with <code>--shared</code>)</dd>
<dt><code>-z</code> execstack</dt>
<dd> Mark output as requiring executable stack</dd>
<dt><code>-z</code> global</dt>
<dd> Make symbols in DSO available for subsequently loaded objects</dd>
<dt><code>-z</code> initfirst</dt>
<dd> Mark DSO to be initialized first at runtime</dd>
<dt><code>-z</code> interpose</dt>
<dd> Mark object to interpose all DSOs but executable</dd>
<dt><code>-z</code> unique</dt>
<dd> Mark DSO to be loaded at most once, and only in the main namespace</dd>
<dt><code>-z</code> nounique</dt>
<dd> Do not mark the DSO as one to be loaded only in the main namespace (default)</dd>
<dt><code>-z</code> lazy</dt>
<dd> Mark object for lazy runtime binding (default)</dd>
<dt><code>-z</code> loadfltr</dt>
<dd> Mark object requiring immediate process</dd>
<dt><code>-z</code> max-page-size=SIZE</dt>
<dd> Set maximum page size to SIZE</dd>
<dt><code>-z</code> muldefs</dt>
<dd> Allow multiple definitions of symbols</dd>
<dt><code>-z</code> nocopyreloc</dt>
<dd> Do not create copy relocs</dd>
<dt><code>-z</code> nodefaultlib</dt>
<dd> Mark object not to use default search paths</dd>
<dt><code>-z</code> nodelete</dt>
<dd> Mark DSO non-deletable at runtime</dd>
<dt><code>-z</code> nodlopen</dt>
<dd> Mark DSO not available to dlopen</dd>
<dt><code>-z</code> nodump</dt>
<dd> Mark DSO not available to dldump</dd>
<dt><code>-z</code> noexecstack</dt>
<dd> Mark output as not requiring executable stack</dd>
<dt><code>-z</code> now</dt>
<dd> Mark object for immediate function binding</dd>
<dt><code>-z</code> origin</dt>
<dd> Mark DSO to indicate that needs immediate $ORIGIN processing at runtime</dd>
<dt><code>-z</code> relro</dt>
<dd> Where possible mark variables read-only after relocation (default)</dd>
<dt><code>-z</code> norelro</dt>
<dd> Don&#8217;t mark variables read-only after relocation</dd>
<dt><code>-z</code> stack-size=SIZE</dt>
<dd> Set PT_GNU_STACK segment p_memsz to SIZE</dd>
<dt><code>-z</code> start-stop-visibility=[default,internal,hidden,protected]</dt>
<dd> ELF symbol visibility for synthesized __start_* and __stop_* symbols</dd>
<dt><code>-z</code> text</dt>
<dd> Do not permit relocations in read-only segments</dd>
<dt><code>-z</code> notext</dt>
<dd> Permit relocations in read-only segments (default)</dd>
<dt><code>-z</code> textoff</dt>
<dd> Permit relocations in read-only segments (default)</dd>
<dt><code>-z</code> text-unlikely-segment</dt>
<dd> Move .text.unlikely sections to a separate segment.</dd>
<dt><code>-z</code> notext-unlikely-segment</dt>
<dd> Do not move .text.unlikely sections to a separate segment. (default)</dd>
<dt> <code>-z</code> keep-text-section-prefix Keep .text.hot, .text.startup, .text.exit and .text.unlikely as separate sections in the final binary.</dt>
<dt><code>-z</code> nokeep-text-section-prefix</dt>
<dd>Merge all .text.* prefix sections. (default)</dd></dl>
<p> debian/tmp/usr/bin/ld.gold: supported targets: elf32-x86-64 elf32-x86-64-freebsd elf32-x86-64-nacl elf64-x86-64 elf64-x86-64-freebsd elf64-x86-64-nacl elf32-iamcu elf32-i386 elf32-i386-freebsd elf32-i386-nacl debian/tmp/usr/bin/ld.gold: supported emulations: elf32_x86_64 elf32_x86_64_nacl elf_x86_64 elf_x86_64_nacl elf_iamcu elf_i386 elf_i386_nacl</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;<a rel="nofollow" href="https://sourceware.org/bugzilla/">https://sourceware.org/bugzilla/</a>&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2022 Free Software Foundation, Inc. This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or (at your option) a later version. This program has absolutely no warranty. </p>
