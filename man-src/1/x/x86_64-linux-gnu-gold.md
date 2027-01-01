---

title: "x86_64-linux-gnu-gold(1)"
name: "x86_64-linux-gnu-gold"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-gold/"
description: "gold – The GNU ELF linker"
---

<p>gold – The GNU ELF linker</p> <h2>SYNOPSIS</h2>
<pre><code>ld.gold [options] file...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Report usage information</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Report version information</dd> 
<dt><b>-V</b></dt> 
<dd>Report version and target information</dd> 
<dt><b>--add-needed</b></dt> 
<dd>Not supported</dd> 
<dt><b>--no-add-needed</b></dt> 
<dd>Do not copy DT_NEEDED tags from shared libraries (default)</dd>
</dl>
<p><b>--allow-multiple-definition</b> Allow multiple definitions of symbols</p>
<dl> 
<dt><b>--no-allow-multiple-definition</b></dt> 
<dd>Do not allow multiple definitions (default)</dd> 
<dt><b>--allow-shlib-undefined</b></dt> 
<dd>Allow unresolved references in shared libraries</dd> 
<dt><b>--no-allow-shlib-undefined</b></dt> 
<dd>Do not allow unresolved references in shared libraries (default)</dd> 
<dt><b>--apply-dynamic-relocs</b></dt> 
<dd>Apply link-time values for dynamic relocations (default)</dd> 
<dt><b>--no-apply-dynamic-relocs</b></dt> 
<dd>(aarch64 only) Do not apply link-time values for dynamic relocations</dd> 
<dt><b>--as-needed</b></dt> 
<dd>Use DT_NEEDED only for shared libraries that are used</dd> 
<dt><b>--no-as-needed</b></dt> 
<dd>Use DT_NEEDED for all shared libraries (default)</dd> 
<dt><b>-assert</b> [ignored]</dt> 
<dd>Ignored</dd> 
<dt><b>-b</b> [elf,binary], <b>--format</b> [elf,binary]</dt> 
<dd>Set input format</dd> 
<dt><b>--be8</b></dt> 
<dd>Output BE8 format image</dd> 
<dt><b>--build-id</b> [=STYLE]</dt> 
<dd>Generate build ID note</dd> 
<dt><b>--build-id-chunk-size-for-treehash</b> SIZE</dt> 
<dd>Chunk size for '--build-id=tree'</dd> 
<dt><b>--build-id-min-file-size-for-treehash</b> SIZE</dt> 
<dd>Minimum output file size for '--build-id=tree' to work differently than '--build-id=sha1'</dd>
</dl>
<p><b>-Bdynamic</b> <b>-l</b> searches for shared libraries (default)</p>
<p><b>-Bstatic</b> <b>-l</b> does not search for shared libraries</p>
<dl> 
<dt><b>-dy</b></dt> 
<dd>alias for <b>-Bdynamic</b> (default)</dd> 
<dt><b>-dn</b></dt> 
<dd>alias for <b>-Bstatic</b></dd> 
<dt><b>-Bgroup</b></dt> 
<dd>Use group name lookup rules for shared library</dd> 
<dt><b>-Bshareable</b></dt> 
<dd>Generate shared library (alias for <b>-G</b>/-shared)</dd> 
<dt><b>-Bno-symbolic</b></dt> 
<dd>Don't bind default visibility defined symbols locally for <b>-shared</b> (default)</dd> 
<dt><b>-Bsymbolic-functions</b></dt> 
<dd>Bind default visibility defined function symbols locally for <b>-shared</b></dd> 
<dt><b>-Bsymbolic</b></dt> 
<dd>Bind default visibility defined symbols locally for <b>-shared</b></dd> 
<dt><b>--check-sections</b></dt> 
<dd>Check segment addresses for overlaps (default)</dd> 
<dt><b>--no-check-sections</b></dt> 
<dd>Do not check segment addresses for overlaps</dd> 
<dt><b>--compress-debug-sections</b> [none,zlib,zlib-gnu,zlib-gabi,zstd]</dt> 
<dd>Compress .debug_* sections in the output file</dd> 
<dt><b>--copy-dt-needed-entries</b></dt> 
<dd>Not supported</dd>
</dl>
<p><b>--no-copy-dt-needed-entries</b> Do not copy DT_NEEDED tags from shared libraries (default)</p>
<dl> 
<dt><b>--cref</b></dt> 
<dd>Output cross reference table</dd> 
<dt><b>--no-cref</b></dt> 
<dd>Do not output cross reference table (default)</dd> 
<dt><b>--ctors-in-init-array</b></dt> 
<dd>Use DT_INIT_ARRAY for all constructors (default)</dd> 
<dt><b>--no-ctors-in-init-array</b></dt> 
<dd>Handle constructors as directed by compiler</dd> 
<dt><b>-d</b>, <b>--define-common</b></dt> 
<dd>Define common symbols</dd> 
<dt><b>--no-define-common</b></dt> 
<dd>Do not define common symbols in relocatable output (default)</dd> 
<dt><b>-dc</b></dt> 
<dd>Alias for <b>-d</b></dd> 
<dt><b>-dp</b></dt> 
<dd>Alias for <b>-d</b></dd> 
<dt><b>--debug</b> [all,files,script,task][,...]</dt> 
<dd>Turn on debugging</dd> 
<dt><b>--defsym</b> SYMBOL=EXPRESSION</dt> 
<dd>Define a symbol</dd> 
<dt><b>--demangle</b> [=STYLE]</dt> 
<dd>Demangle C++ symbols in log messages</dd> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle C++ symbols in log messages</dd> 
<dt><b>--dependency-file</b> FILE</dt> 
<dd>Write a dependency file listing all files read</dd> 
<dt><b>--detect-odr-violations</b></dt> 
<dd>Look for violations of the C++ One Definition Rule</dd> 
<dt><b>--no-detect-odr-violations</b></dt> 
<dd>Do not look for violations of the C++ One Definition Rule (default)</dd> 
<dt><b>--dynamic-list-data</b></dt> 
<dd>Add data symbols to dynamic symbols</dd> 
<dt><b>--dynamic-list-cpp-new</b></dt> 
<dd>Add C++ operator new/delete to dynamic symbols</dd>
</dl>
<p><b>--dynamic-list-cpp-typeinfo</b> Add C++ typeinfo to dynamic symbols</p>
<dl> 
<dt><b>--dynamic-list</b> FILE</dt> 
<dd>Read a list of dynamic symbols</dd> 
<dt><b>--emit-stub-syms</b></dt> 
<dd>(PowerPC only) Label linker stubs with a symbol (default)</dd> 
<dt><b>--no-emit-stub-syms</b></dt> 
<dd>(PowerPC only) Do not label linker stubs with a symbol</dd>
</dl>
<p><b>-e</b> ADDRESS, <b>--entry</b> ADDRESS Set program start address</p>
<dl> 
<dt><b>--eh-frame-hdr</b></dt> 
<dd>Create exception frame header</dd> 
<dt><b>--no-eh-frame-hdr</b></dt> 
<dd>Do not create exception frame header (default)</dd> 
<dt><b>--enable-new-dtags</b></dt> 
<dd>Enable use of DT_RUNPATH (default)</dd> 
<dt><b>--disable-new-dtags</b></dt> 
<dd>Disable use of DT_RUNPATH</dd> 
<dt><b>--enable-linker-version</b></dt> 
<dd>Put the linker version string into the .comment section</dd> 
<dt><b>--disable-linker-version</b></dt> 
<dd>Put the linker version string into the .note.gnu.gold-version section (default)</dd> 
<dt><b>--no-enum-size-warning</b></dt> 
<dd>(ARM only) Do not warn about objects with incompatible enum sizes</dd> 
<dt><b>--exclude-libs</b> lib,lib ...</dt> 
<dd>Exclude libraries from automatic export</dd> 
<dt><b>-E</b>, <b>--export-dynamic</b></dt> 
<dd>Export all dynamic symbols</dd> 
<dt><b>--no-export-dynamic</b></dt> 
<dd>Do not export all dynamic symbols (default)</dd> 
<dt><b>--export-dynamic-symbol</b> SYMBOL</dt> 
<dd>Export SYMBOL to dynamic symbol table</dd> 
<dt><b>-EB</b></dt> 
<dd>Link big-endian objects.</dd> 
<dt><b>-EL</b></dt> 
<dd>Link little-endian objects.</dd>
</dl>
<p><b>-f</b> SHLIB, <b>--auxiliary</b> SHLIB Auxiliary filter for shared object symbol table</p>
<dl> 
<dt><b>-F</b> SHLIB, <b>--filter</b> SHLIB</dt> 
<dd>Filter for shared object symbol table</dd> 
<dt><b>--fatal-warnings</b></dt> 
<dd>Treat warnings as errors</dd> 
<dt><b>--no-fatal-warnings</b></dt> 
<dd>Do not treat warnings as errors (default)</dd> 
<dt><b>-fini</b> SYMBOL</dt> 
<dd>Call SYMBOL at unload-time</dd> 
<dt><b>--fix-arm1176</b></dt> 
<dd>(ARM only) Fix binaries for ARM1176 erratum (default)</dd> 
<dt><b>--no-fix-arm1176</b></dt> 
<dd>(ARM only) Do not fix binaries for ARM1176 erratum</dd> 
<dt><b>--fix-cortex-a8</b></dt> 
<dd>(ARM only) Fix binaries for Cortex-A8 erratum</dd> 
<dt><b>--no-fix-cortex-a8</b></dt> 
<dd>(ARM only) Do not fix binaries for Cortex-A8 erratum (default)</dd> 
<dt><b>--fix-cortex-a53-843419</b></dt> 
<dd>(AArch64 only) Fix Cortex-A53 erratum 843419</dd> 
<dt><b>--no-fix-cortex-a53-843419</b></dt> 
<dd>(AArch64 only) Do not fix Cortex-A53 erratum 843419 (default)</dd> 
<dt><b>--fix-cortex-a53-835769</b></dt> 
<dd>(AArch64 only) Fix Cortex-A53 erratum 835769</dd> 
<dt><b>--no-fix-cortex-a53-835769</b></dt> 
<dd>(AArch64 only) Do not fix Cortex-A53 erratum 835769 (default)</dd> 
<dt><b>--fix-v4bx</b></dt> 
<dd>(ARM only) Rewrite BX rn as MOV pc, rn for ARMv4</dd> 
<dt><b>--fix-v4bx-interworking</b></dt> 
<dd>(ARM only) Rewrite BX rn branch to ARMv4 interworking veneer</dd> 
<dt><b>-fuse-ld</b> [gold,bfd]</dt> 
<dd>Ignored for GCC linker option compatibility</dd> 
<dt><b>-g</b></dt> 
<dd>Ignored</dd> 
<dt><b>--gc-sections</b></dt> 
<dd>Remove unused sections</dd> 
<dt><b>--no-gc-sections</b></dt> 
<dd>Don't remove unused sections (default)</dd> 
<dt><b>--gdb-index</b></dt> 
<dd>Generate .gdb_index section</dd> 
<dt><b>--no-gdb-index</b></dt> 
<dd>Do not generate .gdb_index section (default)</dd> 
<dt><b>--gnu-unique</b></dt> 
<dd>Enable STB_GNU_UNIQUE symbol binding (default)</dd> 
<dt><b>--no-gnu-unique</b></dt> 
<dd>Disable STB_GNU_UNIQUE symbol binding</dd> 
<dt><b>-G</b>, <b>-shared</b></dt> 
<dd>Generate shared library</dd> 
<dt><b>-h</b> FILENAME, <b>-soname</b> FILENAME</dt> 
<dd>Set shared library name</dd> 
<dt><b>--hash-bucket-empty-fraction</b> FRACTION</dt> 
<dd>Min fraction of empty buckets in dynamic hash</dd> 
<dt><b>--hash-style</b> [sysv,gnu,both]</dt> 
<dd>Dynamic hash style</dd> 
<dt><b>-i</b></dt> 
<dd>Alias for <b>-r</b></dd> 
<dt><b>--icf</b> [none,all,safe]</dt> 
<dd>Identical Code Folding. '--icf=safe' Folds ctors, dtors and functions whose pointers are definitely not taken</dd> 
<dt><b>--icf-iterations</b> COUNT</dt> 
<dd>Number of iterations of ICF (default 3)</dd> 
<dt><b>--incremental</b></dt> 
<dd>Do an incremental link if possible; otherwise, do a full link and prepare output for incremental linking</dd> 
<dt><b>--no-incremental</b></dt> 
<dd>Do a full link (default)</dd> 
<dt><b>--incremental-full</b></dt> 
<dd>Do a full link and prepare output for incremental linking</dd> 
<dt><b>--incremental-update</b></dt> 
<dd>Do an incremental link; exit if not possible</dd> 
<dt><b>--incremental-base</b> FILE</dt> 
<dd>Set base file for incremental linking (default is output file)</dd> 
<dt><b>--incremental-changed</b></dt> 
<dd>Assume files changed</dd> 
<dt><b>--incremental-unchanged</b></dt> 
<dd>Assume files didn't change</dd> 
<dt><b>--incremental-unknown</b></dt> 
<dd>Use timestamps to check files (default)</dd> 
<dt><b>--incremental-startup-unchanged</b></dt> 
<dd>Assume startup files unchanged (files preceding this option)</dd>
</dl>
<p><b>--incremental-patch</b> PERCENT Amount of extra space to allocate for patches (default 10)</p>
<dl> 
<dt><b>-init</b> SYMBOL</dt> 
<dd>Call SYMBOL at load-time</dd> 
<dt><b>-I</b> PROGRAM, <b>--dynamic-linker</b> PROGRAM</dt> 
<dd>Set dynamic linker path</dd> 
<dt><b>--just-symbols</b> FILE</dt> 
<dd>Read only symbol values from FILE</dd> 
<dt><b>--keep-files-mapped</b></dt> 
<dd>Keep files mapped across passes (default on 64bit architectures)</dd> 
<dt><b>--no-keep-files-mapped</b></dt> 
<dd>Release mapped files after each pass (default on 32bit architectures)</dd> 
<dt><b>--keep-unique</b> SYMBOL</dt> 
<dd>Do not fold this symbol during ICF</dd> 
<dt><b>-l</b> LIBNAME, <b>--library</b> LIBNAME</dt> 
<dd>Search for library LIBNAME</dd> 
<dt><b>--ld-generated-unwind-info</b></dt> 
<dd>Generate unwind information for PLT (default)</dd> 
<dt><b>--no-ld-generated-unwind-info</b></dt> 
<dd>Do not generate unwind information for PLT</dd> 
<dt><b>-L</b> DIR, <b>--library-path</b> DIR</dt> 
<dd>Add directory to search path</dd> 
<dt><b>--long-plt</b></dt> 
<dd>(ARM only) Generate long PLT entries</dd> 
<dt><b>--no-long-plt</b></dt> 
<dd>(ARM only) Do not generate long PLT entries (default)</dd> 
<dt><b>-m</b> EMULATION</dt> 
<dd>Set GNU linker emulation; obsolete</dd> 
<dt><b>--map-whole-files</b></dt> 
<dd>Map whole files to memory (default on 64bit architectures)</dd> 
<dt><b>--no-map-whole-files</b></dt> 
<dd>Map relevant file parts to memory (default on 32bit architectures)</dd> 
<dt><b>--merge-exidx-entries</b></dt> 
<dd>(ARM only) Merge exidx entries in debuginfo (default)</dd> 
<dt><b>--no-merge-exidx-entries</b></dt> 
<dd>(ARM only) Do not merge exidx entries in debuginfo</dd> 
<dt><b>--mmap-output-file</b></dt> 
<dd>Map the output file for writing (default)</dd> 
<dt><b>--no-mmap-output-file</b></dt> 
<dd>Do not map the output file for writing</dd> 
<dt><b>-M</b>, <b>--print-map</b></dt> 
<dd>Write map file on standard output</dd> 
<dt><b>-Map</b> MAPFILENAME</dt> 
<dd>Write map file</dd> 
<dt><b>-n</b>, <b>--nmagic</b></dt> 
<dd>Do not page align data</dd> 
<dt><b>-N</b>, <b>--omagic</b></dt> 
<dd>Do not page align data, do not make text readonly</dd> 
<dt><b>--no-omagic</b></dt> 
<dd>Page align data, make text readonly (default)</dd> 
<dt><b>--no-keep-memory</b></dt> 
<dd>Use less memory and more disk I/O (included only for compatibility with GNU ld)</dd> 
<dt><b>--no-undefined</b></dt> 
<dd>Report undefined symbols (even with <b>--shared</b>)</dd> 
<dt><b>--noinhibit-exec</b></dt> 
<dd>Create an output file even if errors occur</dd> 
<dt><b>-nostdlib</b></dt> 
<dd>Only search directories specified on the command line</dd> 
<dt><b>-o</b> FILE, <b>--output</b> FILE</dt> 
<dd>Set output file name</dd> 
<dt><b>--oformat</b> [binary]</dt> 
<dd>Set output format</dd> 
<dt><b>-O</b> LEVEL, <b>-optimize</b> LEVEL</dt> 
<dd>Optimize output file size</dd> 
<dt><b>--orphan-handling</b> [place,discard,warn,error]</dt> 
<dd>Orphan section handling</dd> 
<dt><b>-p</b></dt> 
<dd>Ignored for ARM compatibility</dd> 
<dt><b>--package-metadata</b> [=JSON]</dt> 
<dd>Generate package metadata note</dd> 
<dt><b>-pie</b></dt> 
<dd>Create a position independent executable</dd> 
<dt><b>-no-pie</b></dt> 
<dd>Do not create a position independent executable (default)</dd> 
<dt><b>--pic-executable</b></dt> 
<dd>Create a position independent executable</dd> 
<dt><b>--no-pic-executable</b></dt> 
<dd>Do not create a position independent executable (default)</dd> 
<dt><b>--pic-veneer</b></dt> 
<dd>Force PIC sequences for ARM/Thumb interworking veneers</dd> 
<dt><b>-no-pipeline-knowledge</b></dt> 
<dd>(ARM only) Ignore for backward compatibility (default)</dd> 
<dt><b>--plt-align</b> [=P2ALIGN]</dt> 
<dd>(PowerPC only) Align PLT call stubs to fit cache lines</dd> 
<dt><b>--plt-localentry</b></dt> 
<dd>(PowerPC64 only) Optimize calls to ELFv2 localentry:0 functions</dd> 
<dt><b>--no-plt-localentry</b></dt> 
<dd>(PowerPC64 only) Don't optimize ELFv2 calls (default)</dd> 
<dt><b>--plt-static-chain</b></dt> 
<dd>(PowerPC64 only) PLT call stubs should load r11</dd> 
<dt><b>--no-plt-static-chain</b></dt> 
<dd>(PowerPC64 only) PLT call stubs should not load r11 (default)</dd> 
<dt><b>--plt-thread-safe</b></dt> 
<dd>(PowerPC64 only) PLT call stubs with load-load barrier</dd> 
<dt><b>--no-plt-thread-safe</b></dt> 
<dd>(PowerPC64 only) PLT call stubs without barrier (default)</dd> 
<dt><b>--plugin</b> PLUGIN</dt> 
<dd>Load a plugin library</dd> 
<dt><b>--plugin-opt</b> OPTION</dt> 
<dd>Pass an option to the plugin</dd> 
<dt><b>--posix-fallocate</b></dt> 
<dd>Use posix_fallocate to reserve space in the output file (default)</dd> 
<dt><b>--no-posix-fallocate</b></dt> 
<dd>Use fallocate or ftruncate to reserve space</dd> 
<dt><b>--power10-stubs</b> [=auto,no,yes]</dt> 
<dd>(PowerPC64 only) stubs use power10 insns</dd> 
<dt><b>--no-power10-stubs</b></dt> 
<dd>(PowerPC64 only) stubs do not use power10 insns</dd> 
<dt><b>--preread-archive-symbols</b></dt> 
<dd>Preread archive symbols when multi-threaded</dd> 
<dt><b>--print-gc-sections</b></dt> 
<dd>List removed unused sections on stderr</dd> 
<dt><b>--no-print-gc-sections</b></dt> 
<dd>Do not list removed unused sections (default)</dd> 
<dt><b>--print-icf-sections</b></dt> 
<dd>List folded identical sections on stderr</dd> 
<dt><b>--no-print-icf-sections</b></dt> 
<dd>Do not list folded identical sections (default)</dd> 
<dt><b>--print-output-format</b></dt> 
<dd>Print default output format</dd> 
<dt><b>--print-symbol-counts</b> FILENAME</dt> 
<dd>Print symbols defined and used for each input</dd> 
<dt><b>--push-state</b></dt> 
<dd>Save the state of flags related to input files</dd> 
<dt><b>--pop-state</b></dt> 
<dd>Restore the state of flags related to input files</dd> 
<dt><b>-q</b>, <b>--emit-relocs</b></dt> 
<dd>Generate relocations in output</dd> 
<dt><b>-Qy</b></dt> 
<dd>Ignored for SVR4 compatibility</dd> 
<dt><b>-r</b>, <b>-relocatable</b></dt> 
<dd>Generate relocatable output</dd> 
<dt><b>--relax</b></dt> 
<dd>Relax branches on certain targets</dd> 
<dt><b>--no-relax</b></dt> 
<dd>Do not relax branches (default)</dd> 
<dt><b>--retain-symbols-file</b> FILE</dt> 
<dd>keep only symbols listed in this file</dd> 
<dt><b>--rosegment</b></dt> 
<dd>Put read-only non-executable sections in their own segment</dd> 
<dt><b>--no-rosegment</b></dt> 
<dd>Do not put read-only non-executable sections in their own segment (default)</dd> 
<dt><b>--rosegment-gap</b> OFFSET</dt> 
<dd>Set offset between executable and read-only segments</dd> 
<dt><b>-R</b> DIR</dt> 
<dd>Add DIR to runtime search path</dd> 
<dt><b>-rpath</b> DIR</dt> 
<dd>Add DIR to runtime search path</dd> 
<dt><b>--rpath-link</b> DIR</dt> 
<dd>Add DIR to link time shared library search path</dd> 
<dt><b>-s</b>, <b>--strip-all</b></dt> 
<dd>Strip all symbols</dd> 
<dt><b>-S</b>, <b>--strip-debug</b></dt> 
<dd>Strip debugging information</dd> 
<dt><b>--strip-debug-non-line</b></dt> 
<dd>Emit only debug line number information</dd> 
<dt><b>--strip-debug-gdb</b></dt> 
<dd>Strip debug symbols that are unused by gdb (at least versions &lt;= 7.4)</dd> 
<dt><b>--strip-lto-sections</b></dt> 
<dd>Strip LTO intermediate code sections (default)</dd> 
<dt><b>--section-ordering-file</b> FILENAME</dt> 
<dd>Layout sections in the order specified</dd> 
<dt><b>--section-start</b> SECTION=ADDRESS</dt> 
<dd>Set address of section</dd> 
<dt><b>--secure-plt</b></dt> 
<dd>(PowerPC only) Use new-style PLT (default)</dd> 
<dt><b>--sort-common</b> [={ascending,descending}]</dt> 
<dd>Sort common symbols by alignment</dd> 
<dt><b>--sort-section</b> [none,name]</dt> 
<dd>Sort sections by name. '--no-text-reorder' will override '--sort-section=name' for .text</dd> 
<dt><b>--spare-dynamic-tags</b> COUNT</dt> 
<dd>Dynamic tag slots to reserve (default 5)</dd> 
<dt><b>--stub-group-size</b> SIZE</dt> 
<dd>(ARM, PowerPC only) The maximum distance from instructions in a group of sections to their stubs. Negative values mean stubs are always after the group. 1 means use default size</dd> 
<dt><b>--stub-group-multi</b></dt> 
<dd>(PowerPC only) Allow a group of stubs to serve multiple output sections (default)</dd> 
<dt><b>--no-stub-group-multi</b></dt> 
<dd>(PowerPC only) Each output section has its own stubs</dd> 
<dt><b>--split-stack-adjust-size</b> SIZE</dt> 
<dd>Stack size when <b>-fsplit-stack</b> function calls non-split</dd> 
<dt><b>-static</b></dt> 
<dd>Do not link against shared libraries</dd> 
<dt><b>--start-lib</b></dt> 
<dd>Start a library</dd> 
<dt><b>--end-lib</b></dt> 
<dd>End a library</dd> 
<dt><b>--stats</b></dt> 
<dd>Print resource usage statistics</dd> 
<dt><b>--sysroot</b> DIR</dt> 
<dd>Set target system root directory</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Print the name of each input file</dd> 
<dt><b>--target1-abs</b></dt> 
<dd>(ARM only) Force R_ARM_TARGET1 type to R_ARM_ABS32</dd> 
<dt><b>--target1-rel</b></dt> 
<dd>(ARM only) Force R_ARM_TARGET1 type to R_ARM_REL32</dd> 
<dt><b>--target2</b> [rel, abs, got-rel</dt> 
<dd>(ARM only) Set R_ARM_TARGET2 relocation type</dd> 
<dt><b>--text-reorder</b></dt> 
<dd>Enable text section reordering for GCC section names (default)</dd> 
<dt><b>--no-text-reorder</b></dt> 
<dd>Disable text section reordering for GCC section names</dd> 
<dt><b>--threads</b></dt> 
<dd>Run the linker multi-threaded</dd> 
<dt><b>--no-threads</b></dt> 
<dd>Do not run the linker multi-threaded (default)</dd> 
<dt><b>--thread-count</b> COUNT</dt> 
<dd>Number of threads to use</dd> 
<dt><b>--thread-count-initial</b> COUNT</dt> 
<dd>Number of threads to use in initial pass</dd>
</dl>
<p><b>--thread-count-middle</b> COUNT Number of threads to use in middle pass</p>
<dl> 
<dt><b>--thread-count-final</b> COUNT</dt> 
<dd>Number of threads to use in final pass</dd> 
<dt><b>--tls-optimize</b></dt> 
<dd>(PowerPC/64 only) Optimize GD/LD/IE code to IE/LE (default)</dd> 
<dt><b>--no-tls-optimize</b></dt> 
<dd>(PowerPC/64 only) Don'''t try to optimize TLS accesses</dd> 
<dt><b>--tls-get-addr-optimize</b></dt> 
<dd>(PowerPC/64 only) Use a special __tls_get_addr call (default)</dd> 
<dt><b>--no-tls-get-addr-optimize</b></dt> 
<dd>(PowerPC/64 only) Don't use a special __tls_get_addr call</dd> 
<dt><b>--toc-optimize</b></dt> 
<dd>(PowerPC64 only) Optimize TOC code sequences (default)</dd> 
<dt><b>--no-toc-optimize</b></dt> 
<dd>(PowerPC64 only) Don't optimize TOC code sequences</dd> 
<dt><b>--toc-sort</b></dt> 
<dd>(PowerPC64 only) Sort TOC and GOT sections (default)</dd> 
<dt><b>--no-toc-sort</b></dt> 
<dd>(PowerPC64 only) Don't sort TOC and GOT sections</dd> 
<dt><b>-T</b> FILE, <b>--script</b> FILE</dt> 
<dd>Read linker script</dd> 
<dt><b>-Tbss</b> ADDRESS</dt> 
<dd>Set the address of the bss segment</dd> 
<dt><b>-Tdata</b> ADDRESS</dt> 
<dd>Set the address of the data segment</dd> 
<dt><b>-Ttext</b> ADDRESS</dt> 
<dd>Set the address of the text segment</dd> 
<dt><b>-Ttext-segment</b> ADDRESS</dt> 
<dd>Set the address of the text segment</dd> 
<dt><b>-Trodata-segment</b> ADDRESS</dt> 
<dd>Set the address of the rodata segment</dd> 
<dt><b>-u</b> SYMBOL, <b>--undefined</b> SYMBOL</dt> 
<dd>Create undefined reference to SYMBOL</dd> 
<dt><b>--unresolved-symbols</b> ignore-all,report-all,ignore-in-object-files,ignore-in-shared-libs</dt> 
<dd>How to handle unresolved symbols</dd> 
<dt><b>--verbose</b></dt> 
<dd>Alias for <b>--debug</b>=<i>files</i></dd> 
<dt><b>--version-script</b> FILE</dt> 
<dd>Read version script</dd> 
<dt><b>--warn-common</b></dt> 
<dd>Warn about duplicate common symbols</dd> 
<dt><b>--no-warn-common</b></dt> 
<dd>Do not warn about duplicate common symbols (default)</dd> 
<dt><b>--warn-constructors</b></dt> 
<dd>Ignored</dd> 
<dt><b>--no-warn-constructors</b></dt> 
<dd>Ignored</dd> 
<dt><b>--warn-drop-version</b></dt> 
<dd>Warn when discarding version information</dd> 
<dt><b>--no-warn-drop-version</b></dt> 
<dd>Do not warn when discarding version information (default)</dd> 
<dt><b>--warn-execstack</b></dt> 
<dd>Warn if the stack is executable</dd> 
<dt><b>--no-warn-execstack</b></dt> 
<dd>Do not warn if the stack is executable (default)</dd> 
<dt><b>--no-warn-mismatch</b></dt> 
<dd>Don't warn about mismatched input files</dd> 
<dt><b>--warn-multiple-gp</b></dt> 
<dd>Ignored</dd> 
<dt><b>--warn-search-mismatch</b></dt> 
<dd>Warn when skipping an incompatible library (default)</dd> 
<dt><b>--no-warn-search-mismatch</b></dt> 
<dd>Don't warn when skipping an incompatible library</dd> 
<dt><b>--warn-shared-textrel</b></dt> 
<dd>Warn if text segment is not shareable</dd> 
<dt><b>--no-warn-shared-textrel</b></dt> 
<dd>Do not warn if text segment is not shareable (default)</dd> 
<dt><b>--warn-unresolved-symbols</b></dt> 
<dd>Report unresolved symbols as warnings</dd> 
<dt><b>--error-unresolved-symbols</b></dt> 
<dd>Report unresolved symbols as errors (default)</dd> 
<dt><b>-z</b> buildd</dt> 
<dd>Dummy z option</dd> 
<dt><b>--no-wchar-size-warning</b></dt> 
<dd>(ARM only) Do not warn about objects with incompatible wchar_t sizes</dd> 
<dt><b>--weak-unresolved-symbols</b></dt> 
<dd>Convert unresolved symbols to weak references</dd> 
<dt><b>--whole-archive</b></dt> 
<dd>Include all archive contents</dd> 
<dt><b>--no-whole-archive</b></dt> 
<dd>Include only needed archive contents (default)</dd> 
<dt><b>--wrap</b> SYMBOL</dt> 
<dd>Use wrapper functions for SYMBOL</dd> 
<dt><b>-x</b>, <b>--discard-all</b></dt> 
<dd>Delete all local symbols</dd> 
<dt><b>-X</b>, <b>--discard-locals</b></dt> 
<dd>Delete all temporary local symbols</dd> 
<dt><b>--discard-none</b></dt> 
<dd>Keep all local symbols</dd> 
<dt><b>-y</b> SYMBOL, <b>--trace-symbol</b> SYMBOL</dt> 
<dd>Trace references to symbol</dd> 
<dt><b>--undefined-version</b></dt> 
<dd>Allow unused version in script (default)</dd> 
<dt><b>--no-undefined-version</b></dt> 
<dd>Do not allow unused version in script</dd> 
<dt><b>-Y</b> PATH</dt> 
<dd>Default search path for Solaris compatibility</dd> 
<dt>-(, <b>--start-group</b></dt> 
<dd>Start a library search group</dd> 
<dt>-), <b>--end-group</b></dt> 
<dd>End a library search group</dd> 
<dt><b>-z</b> combreloc</dt> 
<dd>Sort dynamic relocs (default)</dd> 
<dt><b>-z</b> nocombreloc</dt> 
<dd>Do not sort dynamic relocs</dd> 
<dt><b>-z</b> common-page-size=SIZE</dt> 
<dd>Set common page size to SIZE</dd> 
<dt><b>-z</b> defs</dt> 
<dd>Report undefined symbols (even with <b>--shared</b>)</dd> 
<dt><b>-z</b> execstack</dt> 
<dd>Mark output as requiring executable stack</dd> 
<dt><b>-z</b> global</dt> 
<dd>Make symbols in DSO available for subsequently loaded objects</dd> 
<dt><b>-z</b> initfirst</dt> 
<dd>Mark DSO to be initialized first at runtime</dd> 
<dt><b>-z</b> interpose</dt> 
<dd>Mark object to interpose all DSOs but executable</dd> 
<dt><b>-z</b> unique</dt> 
<dd>Mark DSO to be loaded at most once, and only in the main namespace</dd> 
<dt><b>-z</b> nounique</dt> 
<dd>Do not mark the DSO as one to be loaded only in the main namespace (default)</dd> 
<dt><b>-z</b> lazy</dt> 
<dd>Mark object for lazy runtime binding (default)</dd> 
<dt><b>-z</b> loadfltr</dt> 
<dd>Mark object requiring immediate process</dd> 
<dt><b>-z</b> max-page-size=SIZE</dt> 
<dd>Set maximum page size to SIZE</dd> 
<dt><b>-z</b> muldefs</dt> 
<dd>Allow multiple definitions of symbols</dd> 
<dt><b>-z</b> nocopyreloc</dt> 
<dd>Do not create copy relocs</dd> 
<dt><b>-z</b> nodefaultlib</dt> 
<dd>Mark object not to use default search paths</dd> 
<dt><b>-z</b> nodelete</dt> 
<dd>Mark DSO non-deletable at runtime</dd> 
<dt><b>-z</b> nodlopen</dt> 
<dd>Mark DSO not available to dlopen</dd> 
<dt><b>-z</b> nodump</dt> 
<dd>Mark DSO not available to dldump</dd> 
<dt><b>-z</b> noexecstack</dt> 
<dd>Mark output as not requiring executable stack</dd> 
<dt><b>-z</b> now</dt> 
<dd>Mark object for immediate function binding</dd> 
<dt><b>-z</b> origin</dt> 
<dd>Mark DSO to indicate that needs immediate $ORIGIN processing at runtime</dd> 
<dt><b>-z</b> relro</dt> 
<dd>Where possible mark variables read-only after relocation (default)</dd> 
<dt><b>-z</b> norelro</dt> 
<dd>Don't mark variables read-only after relocation</dd> 
<dt><b>-z</b> stack-size=SIZE</dt> 
<dd>Set PT_GNU_STACK segment p_memsz to SIZE</dd> 
<dt><b>-z</b> start-stop-visibility=[default,internal,hidden,protected]</dt> 
<dd>ELF symbol visibility for synthesized __start_* and __stop_* symbols</dd> 
<dt><b>-z</b> text</dt> 
<dd>Do not permit relocations in read-only segments</dd> 
<dt><b>-z</b> notext</dt> 
<dd>Permit relocations in read-only segments (default)</dd> 
<dt><b>-z</b> textoff</dt> 
<dd>Permit relocations in read-only segments (default)</dd> 
<dt><b>-z</b> text-unlikely-segment</dt> 
<dd>Move .text.unlikely sections to a separate segment.</dd> 
<dt><b>-z</b> notext-unlikely-segment</dt> 
<dd>Do not move .text.unlikely sections to a separate segment. (default)</dd>
</dl>
<p><b>-z</b> keep-text-section-prefix Keep .text.hot, .text.startup, .text.exit and .text.unlikely as separate sections in the final binary.</p>
<dl> 
<dt><b>-z</b> nokeep-text-section-prefix</dt> 
<dd>Merge all .text.* prefix sections. (default)</dd>
</dl>
<p>Run gold --help for a list of supported targets and emulations.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://sourceware.org/bugzilla/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or (at your option) a later version. This program has absolutely no warranty.</p>
