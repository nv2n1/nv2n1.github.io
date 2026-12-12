---

title: "lli-14(1)"
name: "lli-14"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lli-14/"
description: "lli – manual page for lli 14"
---

<p> lli &#8211; manual page for lli 14 </p>
<h2>DESCRIPTION</h2>
<p> OVERVIEW: llvm interpreter &amp; dynamic compiler </p>
<p> USAGE: lli [options] &lt;input bitcode&gt; &lt;program arguments&gt;&#8230; </p>
<p> OPTIONS: </p>
<p> Color Options:</p>
<dl>
<dt> <code>--color</code> &#8211; Use colors in output (default=autodetect)</dt></dl>
<dd>General options:</dd>
<dl>
<dt> <code>-O=</code>&lt;char&gt; &#8211; Optimization level. [-O0, <code>-O1</code>, <code>-O2</code>, or <code>-O3]</code> (default = &#8216;-O2&#8217;)</dt>
<dt> <code>--aarch64-neon-syntax=</code>&lt;value&gt; &#8211; Choose style of NEON code to emit from AArch64 backend:</dt>
<dt>=generic</dt>
<dd> &#8211; Emit generic NEON assembly</dd>
<dt>=apple</dt>
<dd> &#8211; Emit Apple-style NEON assembly</dd>
<dt> <code>--aarch64-use-aa</code> &#8211; Enable the use of AA during codegen.</dt>
<dt> <code>--abort-on-max-devirt-iterations-reached</code> &#8211; Abort when the max iterations for devirtualization CGSCC repeat pass is reached</dt>
<dt> <code>--addrsig</code> &#8211; Emit an address-significance table</dt>
<dt> <code>--align-loops=</code>&lt;uint&gt; &#8211; Default alignment for loops</dt>
<dt> <code>--allow-ginsert-as-artifact</code> &#8211; Allow G_INSERT to be considered an artifact. Hack around AMDGPU test infinite loops.</dt>
<dt> <code>--amdgpu-bypass-slow-div</code> &#8211; Skip 64-bit divide for dynamic 32-bit values</dt>
<dt> <code>--amdgpu-disable-loop-alignment</code> &#8211; Do not align and prefetch loops</dt>
<dt> <code>--amdgpu-disable-power-sched</code> &#8211; Disable scheduling to minimize mAI power bursts</dt>
<dt> <code>--amdgpu-dpp-combine</code> &#8211; Enable DPP combiner</dt>
<dt> <code>--amdgpu-dump-hsa-metadata</code> &#8211; Dump AMDGPU HSA Metadata</dt>
<dt> <code>--amdgpu-enable-flat-scratch</code> &#8211; Use flat scratch instructions</dt>
<dt> <code>--amdgpu-enable-merge-m0</code> &#8211; Merge and hoist M0 initializations</dt>
<dt> <code>--amdgpu-promote-alloca-to-vector-limit=</code>&lt;uint&gt; &#8211; Maximum byte size to consider promote alloca to vector</dt>
<dt> <code>--amdgpu-sdwa-peephole</code> &#8211; Enable SDWA peepholer</dt>
<dt> <code>--amdgpu-use-aa-in-codegen</code> &#8211; Enable the use of AA during codegen.</dt>
<dt> <code>--amdgpu-verify-hsa-metadata</code> &#8211; Verify AMDGPU HSA Metadata</dt>
<dt> <code>--amdgpu-vgpr-index-mode</code> &#8211; Use GPR indexing mode instead of movrel for vector indexing</dt>
<dt> <code>--arm-add-build-attributes</code> &#8211;</dt>
<dt> <code>--arm-implicit-it=</code>&lt;value&gt; &#8211; Allow conditional instructions outdside of an IT block</dt>
<dt>=always</dt>
<dd> &#8211; Accept in both ISAs, emit implicit ITs in Thumb</dd>
<dt>=never</dt>
<dd> &#8211; Warn in ARM, reject in Thumb</dd>
<dt>=arm</dt>
<dd> &#8211; Accept in ARM, reject in Thumb</dd>
<dt>=thumb</dt>
<dd> &#8211; Warn in ARM, emit implicit ITs in Thumb</dd>
<dt> <code>--asm-show-inst</code> &#8211; Emit internal instruction representation to assembly file</dt>
<dt><code>--atomic-counter-update-promoted</code> &#8211; Do counter update using atomic fetch add</dt>
<dd>for promoted counters only</dd>
<dt> <code>--atomic-first-counter</code> &#8211; Use atomic fetch add for first counter in a function (usually the entry counter)</dt>
<dt> <code>--basic-block-sections=</code>&lt;all | &lt;function list (file)&gt; | labels | none&gt; &#8211; Emit basic blocks into separate sections</dt>
<dt> <code>--bounds-checking-single-trap</code> &#8211; Use one trap block per function</dt>
<dt> <code>--cfg-hide-cold-paths=</code>&lt;number&gt; &#8211; Hide blocks with relative frequency below the given value</dt>
<dt> <code>--cfg-hide-deoptimize-paths</code> &#8211;</dt>
<dt> <code>--cfg-hide-unreachable-paths</code> &#8211;</dt>
<dt> <code>--code-model=</code>&lt;value&gt; &#8211; Choose code model</dt>
<dt>=tiny</dt>
<dd> &#8211; Tiny code model</dd>
<dt>=small</dt>
<dd> &#8211; Small code model</dd>
<dt>=kernel</dt>
<dd> &#8211; Kernel code model</dd>
<dt>=medium</dt>
<dd> &#8211; Medium code model</dd>
<dt>=large</dt>
<dd> &#8211; Large code model</dd>
<dt> <code>--compile-threads=</code>&lt;uint&gt; &#8211; Choose the number of compile threads (jit-kind=orc-lazy only)</dt>
<dt> <code>--cost-kind=</code>&lt;value&gt; &#8211; Target cost kind</dt>
<dt>=throughput</dt>
<dd> &#8211; Reciprocal throughput</dd>
<dt>=latency</dt>
<dd> &#8211; Instruction latency</dd>
<dt>=code-size</dt>
<dd> &#8211; Code size</dd>
<dt>=size-latency</dt>
<dd> &#8211; Code size and latency</dd>
<dt> <code>--data-sections</code> &#8211; Emit data into separate sections</dt>
<dt> <code>--debug-entry-values</code> &#8211; Enable debug info for the debug entry values.</dt>
<dt> <code>--debug-info-correlate</code> &#8211; Use debug info to correlate profiles.</dt>
<dt> <code>--debugger-tune=</code>&lt;value&gt; &#8211; Tune debug info for a particular debugger</dt>
<dt>=gdb</dt>
<dd> &#8211; gdb</dd>
<dt>=lldb</dt>
<dd> &#8211; lldb</dd>
<dt>=dbx</dt>
<dd> &#8211; dbx</dd>
<dt>=sce</dt>
<dd> &#8211; SCE targets (e.g. PS4)</dd>
<dt> <code>--debugify-level=</code>&lt;value&gt; &#8211; Kind of debug info to add</dt>
<dt>=locations</dt>
<dd> &#8211; Locations only</dd>
<dt>=location+variables</dt>
<dd> &#8211; Locations and Variables</dd>
<dt> <code>--debugify-quiet</code> &#8211; Suppress verbose debugify output</dt>
<dt> <code>--denormal-fp-math=</code>&lt;value&gt; &#8211; Select which denormal numbers the code is permitted to require</dt>
<dt>=ieee</dt>
<dd> &#8211; IEEE 754 denormal numbers</dd>
<dt>=preserve-sign</dt>
<dd> &#8211; the sign of a flushed-to-zero number is preserved in the sign of 0</dd>
<dt>=positive-zero</dt>
<dd> &#8211; denormals are flushed to positive zero</dd>
<dt> <code>--denormal-fp-math-f32=</code>&lt;value&gt; &#8211; Select which denormal numbers the code is permitted to require for float</dt>
<dt>=ieee</dt>
<dd> &#8211; IEEE 754 denormal numbers</dd>
<dt>=preserve-sign</dt>
<dd> &#8211; the sign of a flushed-to-zero number is preserved in the sign of 0</dd>
<dt>=positive-zero</dt>
<dd> &#8211; denormals are flushed to positive zero</dd>
<dt> <code>--disable-i2p-p2i-opt</code> &#8211; Disables inttoptr/ptrtoint roundtrip optimization</dt>
<dt> <code>--disable-lazy-compilation</code> &#8211; Disable JIT lazy compilation</dt>
<dt> <code>--disable-promote-alloca-to-lds</code> &#8211; Disable promote alloca to LDS</dt>
<dt> <code>--disable-promote-alloca-to-vector</code> &#8211; Disable promote alloca to vector</dt>
<dt> <code>--disable-tail-calls</code> &#8211; Never emit tail calls</dt>
<dt> <code>--dlopen=</code>&lt;string&gt; &#8211; Dynamic libraries to load before linking</dt>
<dt> <code>--do-counter-promotion</code> &#8211; Do counter register promotion</dt>
<dt> <code>--dot-cfg-mssa=</code>&lt;file name for generated dot file&gt; &#8211; file name for generated dot file</dt>
<dt> <code>--dwarf-version=</code>&lt;int&gt; &#8211; Dwarf version</dt>
<dt> <code>--dwarf64</code> &#8211; Generate debugging info in the 64-bit DWARF format</dt>
<dt> <code>--emit-call-site-info</code> &#8211; Emit call site debug information, if debug information is enabled.</dt>
<dt> <code>--emscripten-cxx-exceptions-allowed=</code>&lt;string&gt; &#8211; The list of function names in which Emscripten-style exception handling is enabled (see emscripten EMSCRIPTEN_CATCHING_ALLOWED options)</dt>
<dt> <code>--emulated-tls</code> &#8211; Use emulated TLS model</dt>
<dt> <code>--enable-cache-manager</code> &#8211; Use cache manager to save/load modules</dt>
<dt> <code>--enable-cse-in-irtranslator</code> &#8211; Should enable CSE in irtranslator</dt>
<dt> <code>--enable-cse-in-legalizer</code> &#8211; Should enable CSE in Legalizer</dt>
<dt> <code>--enable-emscripten-cxx-exceptions</code> &#8211; WebAssembly Emscripten-style exception handling</dt>
<dt> <code>--enable-emscripten-sjlj</code> &#8211; WebAssembly Emscripten-style setjmp/longjmp handling</dt>
<dt> <code>--enable-gvn-hoist</code> &#8211; Enable the GVN hoisting pass (default = off)</dt>
<dt> <code>--enable-gvn-memdep</code> &#8211;</dt>
<dt> <code>--enable-gvn-sink</code> &#8211; Enable the GVN sinking pass (default = off)</dt>
<dt> <code>--enable-load-in-loop-pre</code> &#8211;</dt>
<dt> <code>--enable-load-pre</code> &#8211;</dt>
<dt> <code>--enable-loop-simplifycfg-term-folding</code> &#8211;</dt>
<dt> <code>--enable-name-compression</code> &#8211; Enable name/filename string compression</dt>
<dt> <code>--enable-no-infs-fp-math</code> &#8211; Enable FP math optimizations that assume no +-Infs</dt>
<dt> <code>--enable-no-nans-fp-math</code> &#8211; Enable FP math optimizations that assume no NaNs</dt>
<dt> <code>--enable-no-signed-zeros-fp-math</code> &#8211; Enable FP math optimizations that assume the sign of 0 is insignificant</dt>
<dt> <code>--enable-no-trapping-fp-math</code> &#8211; Enable setting the FP exceptions build attribute not to use exceptions</dt>
<dt> <code>--enable-split-backedge-in-load-pre</code> &#8211;</dt>
<dt> <code>--enable-unsafe-fp-math</code> &#8211; Enable optimizations that may decrease FP precision</dt>
<dt> <code>--entry-function=</code>&lt;function&gt; &#8211; Specify the entry function (default = &#8216;main&#8217;) of the executable</dt>
<dt> <code>--exception-model=</code>&lt;value&gt; &#8211; exception model</dt>
<dt>=default</dt>
<dd> &#8211; default exception handling model</dd>
<dt>=dwarf</dt>
<dd> &#8211; DWARF-like CFI based exception handling</dd>
<dt>=sjlj</dt>
<dd> &#8211; SjLj exception handling</dd>
<dt>=arm</dt>
<dd> &#8211; ARM EHABI exceptions</dd>
<dt>=wineh</dt>
<dd> &#8211; Windows exception model</dd>
<dt>=wasm</dt>
<dd> &#8211; WebAssembly exception handling</dd>
<dt> <code>--experimental-debug-variable-locations</code> &#8211; Use experimental new value-tracking variable locations</dt>
<dt> <code>--extra-archive=</code>&lt;input archive&gt; &#8211; Extra archive files to be loaded</dt>
<dt> <code>--extra-module=</code>&lt;input bitcode&gt; &#8211; Extra modules to be loaded</dt>
<dt> <code>--extra-object=</code>&lt;input object&gt; &#8211; Extra object files to be loaded</dt>
<dt> <code>--fake-argv0=</code>&lt;executable&gt; &#8211; Override the &#8216;argv[0]&#8217; value passed into the executing program</dt>
<dt> <code>--fatal-warnings</code> &#8211; Treat warnings as errors</dt>
<dt> <code>--filetype=</code>&lt;value&gt; &#8211; Choose a file type (not all types are supported by all targets):</dt>
<dt>=asm</dt>
<dd> &#8211; Emit an assembly (&#8216;.s&#8217;) file</dd>
<dt>=obj</dt>
<dd> &#8211; Emit a native object (&#8216;.o&#8217;) file</dd>
<dt>=null</dt>
<dd> &#8211; Emit nothing, for performance testing</dd>
<dt> <code>--float-abi=</code>&lt;value&gt; &#8211; Choose float ABI type</dt>
<dt>=default</dt>
<dd> &#8211; Target default float ABI type</dd>
<dt>=soft</dt>
<dd> &#8211; Soft float ABI (implied by <code>-soft-float</code>)</dd>
<dt>=hard</dt>
<dd> &#8211; Hard float ABI (uses FP registers)</dd>
<dt> <code>--force-dwarf-frame-section</code> &#8211; Always emit a debug frame section.</dt>
<dt> <code>--force-interpreter</code> &#8211; Force interpretation: disable JIT</dt>
<dt> <code>--fp-contract=</code>&lt;value&gt; &#8211; Enable aggressive formation of fused FP ops</dt>
<dt>=fast</dt>
<dd> &#8211; Fuse FP ops whenever profitable</dd>
<dt>=on</dt>
<dd> &#8211; Only fuse &#8216;blessed&#8217; FP ops.</dd>
<dt>=off</dt>
<dd> &#8211; Only fuse FP ops when the result won&#8217;t be affected.</dd>
<dt> <code>--frame-pointer=</code>&lt;value&gt; &#8211; Specify frame pointer elimination optimization</dt>
<dt>=all</dt>
<dd> &#8211; Disable frame pointer elimination</dd>
<dt>=non-leaf</dt>
<dd> &#8211; Disable frame pointer elimination for non-leaf frame</dd>
<dt>=none</dt>
<dd> &#8211; Enable frame pointer elimination</dd>
<dt><code>--fs-profile-debug-bw-threshold=</code>&lt;uint&gt; &#8211; Only show debug message if the source branch weight is greater</dt>
<dd>than this value.</dd>
<dt> <code>--fs-profile-debug-prob-diff-threshold=</code>&lt;uint&gt; &#8211; Only show debug message if the branch probility is greater than this value (in percentage).</dt>
<dt> <code>--function-sections</code> &#8211; Emit functions into separate sections</dt>
<dt> <code>--generate-merged-base-profiles</code> &#8211; When generating nested context-sensitive profiles, always generate extra base profile for function with all its context profiles merged into it.</dt>
<dt><code>--gpsize=</code>&lt;uint&gt; &#8211; Global Pointer Addressing Size.</dt>
<dd>The default size is 8.</dd>
<dt> <code>--hash-based-counter-split</code> &#8211; Rename counter variable of a comdat function based on cfg hash</dt>
<dt> <code>--hot-cold-split</code> &#8211; Enable hot-cold splitting pass</dt>
<dt> <code>--ignore-xcoff-visibility</code> &#8211; Not emit the visibility attribute for asm in AIX OS or give all symbols &#8216;unspecified&#8217; visibility in XCOFF object file</dt>
<dt> <code>--import-all-index</code> &#8211; Import all external functions in index.</dt>
<dt> <code>--incremental-linker-compatible</code> &#8211; When used with filetype=obj, emit an object file which can be used with an incremental linker</dt>
<dt> <code>--instcombine-code-sinking</code> &#8211; Enable code sinking</dt>
<dt> <code>--instcombine-guard-widening-window=</code>&lt;uint&gt; &#8211; How wide an instruction window to bypass looking for another guard</dt>
<dt> <code>--instcombine-max-iterations=</code>&lt;uint&gt; &#8211; Limit the maximum number of instruction combining iterations</dt>
<dt> <code>--instcombine-max-num-phis=</code>&lt;uint&gt; &#8211; Maximum number phis to handle in intptr/ptrint folding</dt>
<dt> <code>--instcombine-maxarray-size=</code>&lt;uint&gt; &#8211; Maximum array size considered when doing a combine</dt>
<dt> <code>--instcombine-negator-enabled</code> &#8211; Should we attempt to sink negations?</dt>
<dt> <code>--instcombine-negator-max-depth=</code>&lt;uint&gt; &#8211; What is the maximal lookup depth when trying to check for viability of negation sinking.</dt>
<dt> <code>--instrprof-atomic-counter-update-all</code> &#8211; Make all profile counter updates atomic (for testing only)</dt>
<dt> <code>--internalize-public-api-file=</code>&lt;filename&gt; &#8211; A file containing list of symbol names to preserve</dt>
<dt> <code>--internalize-public-api-list=</code>&lt;list&gt; &#8211; A list of symbol names to preserve</dt>
<dt> <code>--iterative-counter-promotion</code> &#8211; Allow counter promotion across the whole loop nest.</dt>
<dt> <code>--jd=</code>&lt;string&gt; &#8211; Specifies the JITDylib to be used for any subsequent <code>-extra-module</code> arguments.</dt>
<dt> <code>--jit-kind=</code>&lt;value&gt; &#8211; Choose underlying JIT kind.</dt>
<dt>=mcjit</dt>
<dd> &#8211; MCJIT</dd>
<dt>=orc</dt>
<dd> &#8211; Orc JIT</dd>
<dt>=orc-lazy</dt>
<dd> &#8211; Orc-based lazy JIT.</dd>
<dt> <code>--jit-linker=</code>&lt;value&gt; &#8211; Choose the dynamic linker/loader.</dt>
<dt>=default</dt>
<dd> &#8211; Default for platform and JIT-kind</dd>
<dt>=rtdyld</dt>
<dd> &#8211; RuntimeDyld</dd>
<dt>=jitlink</dt>
<dd> &#8211; Orc-specific linker</dd>
<dt> <code>--load=</code>&lt;pluginfilename&gt; &#8211; Load the specified plugin</dt>
<dt> <code>--lto-embed-bitcode=</code>&lt;value&gt; &#8211; Embed LLVM bitcode in object files produced by LTO</dt>
<dt>=none</dt>
<dd> &#8211; Do not embed</dd>
<dt>=optimized</dt>
<dd> &#8211; Embed after all optimization passes</dd>
<dt>=post-merge-pre-opt</dt>
<dd> &#8211; Embed post merge, but before optimizations</dd>
<dt> <code>--lto-pass-remarks-filter=</code>&lt;regex&gt; &#8211; Only record optimization remarks from passes whose names match the given regular expression</dt>
<dt> <code>--lto-pass-remarks-format=</code>&lt;format&gt; &#8211; The format used for serializing remarks (default: YAML)</dt>
<dt> <code>--lto-pass-remarks-output=</code>&lt;filename&gt; &#8211; Output filename for pass remarks</dt>
<dt> <code>--march=</code>&lt;string&gt; &#8211; Architecture to generate code for (see <code>--version</code>)</dt>
<dt> <code>--matrix-default-layout=</code>&lt;value&gt; &#8211; Sets the default matrix layout</dt>
<dt>=column-major</dt>
<dd> &#8211; Use column-major layout</dd>
<dt>=row-major</dt>
<dd> &#8211; Use row-major layout</dd>
<dt> <code>--mattr=</code>&lt;a1,+a2,-a3,&#8230;&gt; &#8211; Target specific attributes (<code>-mattr</code>=<i>help</i> for details)</dt>
<dt> <code>--max-counter-promotions=</code>&lt;int&gt; &#8211; Max number of allowed counter promotions</dt>
<dt> <code>--max-counter-promotions-per-loop=</code>&lt;uint&gt; &#8211; Max number counter promotions per loop to avoid increasing register pressure too much</dt>
<dt> <code>--mc-relax-all</code> &#8211; When used with filetype=obj, relax all fixups in the emitted object file</dt>
<dt> <code>--mcabac</code> &#8211; tbd</dt>
<dt><code>--mcjit-remote-process=</code>&lt;filename&gt; &#8211; Specify the filename of the process to launch for remote MCJIT execution.</dt>
<dd>If none is specified, remote execution will be simulated in-process.</dd>
<dt> <code>--mcpu=</code>&lt;cpu-name&gt; &#8211; Target a specific cpu type (<code>-mcpu</code>=<i>help</i> for details)</dt>
<dt> <code>--meabi=</code>&lt;value&gt; &#8211; Set EABI type (default depends on triple):</dt>
<dt>=default</dt>
<dd> &#8211; Triple default EABI version</dd>
<dt>=4</dt>
<dd> &#8211; EABI version 4</dd>
<dt>=5</dt>
<dd> &#8211; EABI version 5</dd>
<dt>=gnu</dt>
<dd> &#8211; EABI GNU</dd>
<dt> <code>--merror-missing-parenthesis</code> &#8211; Error for missing parenthesis around predicate registers</dt>
<dt> <code>--merror-noncontigious-register</code> &#8211; Error for register names that aren&#8217;t contigious</dt>
<dt> <code>--mhvx</code> &#8211; Enable Hexagon Vector eXtensions</dt>
<dt> <code>--mhvx=</code>&lt;value&gt; &#8211; Enable Hexagon Vector eXtensions</dt>
<dt>=v60</dt>
<dd> &#8211; Build for HVX v60</dd>
<dt>=v62</dt>
<dd> &#8211; Build for HVX v62</dd>
<dt>=v65</dt>
<dd> &#8211; Build for HVX v65</dd>
<dt>=v66</dt>
<dd> &#8211; Build for HVX v66</dd>
<dt>=v67</dt>
<dd> &#8211; Build for HVX v67</dd>
<dt>=v68</dt>
<dd> &#8211; Build for HVX v68</dd>
<dt>=v69</dt>
<dd> &#8211; Build for HVX v69</dd>
<dt> <code>--mips-compact-branches=</code>&lt;value&gt; &#8211; MIPS Specific: Compact branch policy.</dt>
<dt>=never</dt>
<dd> &#8211; Do not use compact branches if possible.</dd>
<dt>=optimal</dt>
<dd> &#8211; Use compact branches where appropriate (default).</dd>
<dt>=always</dt>
<dd> &#8211; Always use compact branches if possible.</dd>
<dt> <code>--mips16-constant-islands</code> &#8211; Enable mips16 constant islands.</dt>
<dt> <code>--mips16-hard-float</code> &#8211; Enable mips16 hard float.</dt>
<dt> <code>--mir-strip-debugify-only</code> &#8211; Should mir-strip-debug only strip debug info from debugified modules by default</dt>
<dt> <code>--mno-compound</code> &#8211; Disable looking for compound instructions for Hexagon</dt>
<dt> <code>--mno-fixup</code> &#8211; Disable fixing up resolved relocations for Hexagon</dt>
<dt> <code>--mno-ldc1-sdc1</code> &#8211; Expand double precision loads and stores to their single precision counterparts</dt>
<dt> <code>--mno-pairing</code> &#8211; Disable looking for duplex instructions for Hexagon</dt>
<dt> <code>--mtriple=</code>&lt;string&gt; &#8211; Override target triple for module</dt>
<dt> <code>--mwarn-missing-parenthesis</code> &#8211; Warn for missing parenthesis around predicate registers</dt>
<dt> <code>--mwarn-noncontigious-register</code> &#8211; Warn for register names that arent contigious</dt>
<dt> <code>--mwarn-sign-mismatch</code> &#8211; Warn for mismatching a signed and unsigned value</dt>
<dt> <code>--no-deprecated-warn</code> &#8211; Suppress all deprecated warnings</dt>
<dt> <code>--no-discriminators</code> &#8211; Disable generation of discriminator information.</dt>
<dt> <code>--no-process-syms</code> &#8211; Do not resolve lli process symbols in JIT&#8217;d code</dt>
<dt> <code>--no-type-check</code> &#8211; Suppress type errors (Wasm)</dt>
<dt> <code>--no-warn</code> &#8211; Suppress all warnings</dt>
<dt> <code>--no-xray-index</code> &#8211; Don&#8217;t emit xray_fn_idx section</dt>
<dt> <code>--nozero-initialized-in-bss</code> &#8211; Don&#8217;t place zero-initialized symbols into bss section</dt>
<dt> <code>--nvptx-sched4reg</code> &#8211; NVPTX Specific: schedule for register pressue</dt>
<dt> <code>--object-cache-dir=</code>&lt;string&gt; &#8211; Directory to store cached object files (must be user writable)</dt>
<dt> <code>--opaque-pointers</code> &#8211; Use opaque pointers</dt>
<dt> <code>--per-module-lazy</code> &#8211; Performs lazy compilation on whole module boundaries rather than individual functions</dt>
<dt> <code>--poison-checking-function-local</code> &#8211; Check that returns are non-poison (for testing)</dt>
<dt> <code>--print-pipeline-passes</code> &#8211; Print a &#8216;-passes&#8217; compatible string describing the pipeline (best-effort only).</dt>
<dt> <code>--r600-ir-structurize</code> &#8211; Use StructurizeCFG IR pass</dt>
<dt> <code>--rdf-dump</code> &#8211;</dt>
<dt> <code>--rdf-limit=</code>&lt;uint&gt; &#8211;</dt>
<dt> <code>--relax-elf-relocations</code> &#8211; Emit GOTPCRELX/REX_GOTPCRELX instead of GOTPCREL on x86-64 ELF</dt>
<dt> <code>--relocation-model=</code>&lt;value&gt; &#8211; Choose relocation model</dt>
<dt>=static</dt>
<dd> &#8211; Non-relocatable code</dd>
<dt>=pic</dt>
<dd> &#8211; Fully relocatable, position independent code</dd>
<dt>=dynamic-no-pic</dt>
<dd> &#8211; Relocatable external references, non-relocatable code</dd>
<dt>=ropi</dt>
<dd> &#8211; Code and read-only data relocatable, accessed PC-relative</dd>
<dt>=rwpi</dt>
<dd> &#8211; Read-write data relocatable, accessed relative to static base</dd>
<dt>=ropi-rwpi</dt>
<dd> &#8211; Combination of ropi and rwpi</dd>
<dt> <code>--remote-mcjit</code> &#8211; Execute MCJIT&#8217;ed code in a separate process.</dt>
<dt> <code>--runtime-counter-relocation</code> &#8211; Enable relocating counters at runtime.</dt>
<dt> <code>--safepoint-ir-verifier-print-only</code> &#8211;</dt>
<dt> <code>--sample-profile-check-record-coverage=</code>&lt;N&gt; &#8211; Emit a warning if less than N% of records in the input profile are matched to the IR.</dt>
<dt> <code>--sample-profile-check-sample-coverage=</code>&lt;N&gt; &#8211; Emit a warning if less than N% of samples in the input profile are matched to the IR.</dt>
<dt> <code>--sample-profile-max-propagate-iterations=</code>&lt;uint&gt; &#8211; Maximum number of iterations to go through when propagating sample block/edge weights through the CFG.</dt>
<dt> <code>--skip-ret-exit-block</code> &#8211; Suppress counter promotion if exit blocks contain ret.</dt>
<dt> <code>--soft-float</code> &#8211; Generate software floating point library calls</dt>
<dt><code>--speculative-counter-promotion-max-exiting=</code>&lt;uint&gt; &#8211; The max number of exiting blocks of a loop to allow</dt>
<dd>speculative counter promotion</dd>
<dt><code>--speculative-counter-promotion-to-loop</code> &#8211; When the option is false, if the target block is in a loop, the promotion will be disallowed unless the promoted counter</dt>
<dd> update can be further/iteratively promoted into an acyclic region.</dd>
<dt> <code>--split-machine-functions</code> &#8211; Split out cold basic blocks from machine functions based on profile information</dt>
<dt> <code>--stack-size-section</code> &#8211; Emit a section containing stack size metadata</dt>
<dt> <code>--stack-symbol-ordering</code> &#8211; Order local stack symbols.</dt>
<dt> <code>--stackrealign</code> &#8211; Force align the stack to the minimum alignment</dt>
<dt> <code>--strict-dwarf</code> &#8211; use strict dwarf</dt>
<dt> <code>--summary-file=</code>&lt;string&gt; &#8211; The summary file to use for function importing.</dt>
<dt> <code>--swift-async-fp=</code>&lt;value&gt; &#8211; Determine when the Swift async frame pointer should be set</dt>
<dt>=auto</dt>
<dd> &#8211; Determine based on deployment target</dd>
<dt>=always</dt>
<dd> &#8211; Always set the bit</dd>
<dt>=never</dt>
<dd> &#8211; Never set the bit</dd>
<dt> <code>--tail-predication=</code>&lt;value&gt; &#8211; MVE tail-predication pass options</dt>
<dt>=disabled</dt>
<dd> &#8211; Don&#8217;t tail-predicate loops</dd>
<dt>=enabled-no-reductions</dt>
<dd> &#8211; Enable tail-predication, but not for reduction loops</dd>
<dt>=enabled</dt>
<dd> &#8211; Enable tail-predication, including reduction loops</dd>
<dt>=force-enabled-no-reductions</dt>
<dd> &#8211; Enable tail-predication, but not for reduction loops, and force this which might be unsafe</dd>
<dt>=force-enabled</dt>
<dd> &#8211; Enable tail-predication, including reduction loops, and force this which might be unsafe</dd>
<dt> <code>--tailcallopt</code> &#8211; Turn fastcc calls into tail calls by (potentially) changing ABI.</dt>
<dt> <code>--thinlto-assume-merged</code> &#8211; Assume the input has already undergone ThinLTO function importing and the other pre-optimization pipeline changes.</dt>
<dt> <code>--thread-entry=</code>&lt;string&gt; &#8211; calls the given entry-point on a new thread (jit-kind=orc-lazy only)</dt>
<dt> <code>--thread-model=</code>&lt;value&gt; &#8211; Choose threading model</dt>
<dt>=posix</dt>
<dd> &#8211; POSIX thread model</dd>
<dt>=single</dt>
<dd> &#8211; Single thread model</dd>
<dt> <code>--threads=</code>&lt;int&gt; &#8211;</dt>
<dt> <code>--tls-size=</code>&lt;uint&gt; &#8211; Bit size of immediate TLS offsets</dt>
<dt> <code>--unique-basic-block-section-names</code> &#8211; Give unique names to every basic block section</dt>
<dt> <code>--unique-section-names</code> &#8211; Give unique names to every section</dt>
<dt> <code>--use-ctors</code> &#8211; Use .ctors instead of .init_array.</dt>
<dt> <code>--vec-extabi</code> &#8211; Enable the AIX Extended Altivec ABI.</dt>
<dt> <code>--verify-region-info</code> &#8211; Verify region info (time consuming)</dt>
<dt> <code>--vp-counters-per-site=</code>&lt;number&gt; &#8211; The average number of profile counters allocated per value profiling site.</dt>
<dt> <code>--vp-static-alloc</code> &#8211; Do static counter allocation for value profiler</dt>
<dt> <code>--wasm-enable-eh</code> &#8211; WebAssembly exception handling</dt>
<dt> <code>--wasm-enable-sjlj</code> &#8211; WebAssembly setjmp/longjmp handling</dt>
<dt><code>--x86-align-branch=</code>&lt;string&gt; &#8211; Specify types of branches to align (plus separated list of types):</dt>
<dd>jcc indicates conditional jumps fused indicates fused conditional jumps jmp indicates direct unconditional jumps call indicates direct and indirect calls ret indicates rets indirect indicates indirect unconditional jumps</dd>
<dt> <code>--x86-align-branch-boundary=</code>&lt;uint&gt; &#8211; Control how the assembler should align branches with NOP. If the boundary&#8217;s size is not 0, it should be a power of 2 and no less than 32. Branches will be aligned to prevent from being across or against the boundary of specified size. The default value 0 does not align branches.</dt>
<dt><code>--x86-branches-within-32B-boundaries</code> &#8211; Align selected instructions to mitigate negative performance impact of Intel&#8217;s micro code update for errata skx102.</dt>
<dd>May break assumptions about labels corresponding to particular instructions, and should be used with caution.</dd>
<dt> <code>--x86-pad-max-prefix-size=</code>&lt;uint&gt; &#8211; Maximum number of prefixes to use for padding</dt>
<dt> <code>--xcoff-traceback-table</code> &#8211; Emit the XCOFF traceback table</dt></dl>
<dd>Generic Options:</dd>
<dl>
<dt> <code>--help</code> &#8211; Display available options (<code>--help-hidden</code> for more)</dt>
<dt> <code>--help-list</code> &#8211; Display list of available options (<code>--help-list-hidden</code> for more)</dt>
<dt> <code>--version</code> &#8211; Display the version of this program</dt></dl>
<dd>Polly Options: Configure the polly loop optimizer</dd>
<dl>
<dt> <code>--polly</code> &#8211; Enable the polly optimizer (with <code>-O1</code>, <code>-O2</code> or <code>-O3</code>)</dt>
<dt> <code>--polly-2nd-level-tiling</code> &#8211; Enable a 2nd level loop of loop tiling</dt>
<dt> <code>--polly-ast-print-accesses</code> &#8211; Print memory access functions</dt>
<dt> <code>--polly-context=</code>&lt;isl parameter set&gt; &#8211; Provide additional constraints on the context parameters</dt>
<dt> <code>--polly-dce-precise-steps=</code>&lt;int&gt; &#8211; The number of precise steps between two approximating iterations. (A value of <code>-1</code> schedules another approximation stage before the actual dead code elimination.</dt>
<dt> <code>--polly-delicm-max-ops=</code>&lt;int&gt; &#8211; Maximum number of isl operations to invest for lifetime analysis; 0=no limit</dt>
<dt> <code>--polly-detect-full-functions</code> &#8211; Allow the detection of full functions</dt>
<dt> <code>--polly-dump-after</code> &#8211; Dump module after Polly transformations into a file suffixed with &quot;-after&quot;</dt>
<dt> <code>--polly-dump-after-file=</code>&lt;string&gt; &#8211; Dump module after Polly transformations to the given file</dt>
<dt> <code>--polly-dump-before</code> &#8211; Dump module before Polly transformations into a file suffixed with &quot;-before&quot;</dt>
<dt> <code>--polly-dump-before-file=</code>&lt;string&gt; &#8211; Dump module before Polly transformations to the given file</dt>
<dt> <code>--polly-enable-simplify</code> &#8211; Simplify SCoP after optimizations</dt>
<dt> <code>--polly-ignore-func=</code>&lt;string&gt; &#8211; Ignore functions that match a regex. Multiple regexes can be comma separated. Scop detection will ignore all functions that match ANY of the regexes provided.</dt>
<dt> <code>--polly-isl-arg=</code>&lt;argument&gt; &#8211; Option passed to ISL</dt>
<dt> <code>--polly-on-isl-error-abort</code> &#8211; Abort if an isl error is encountered</dt>
<dt> <code>--polly-only-func=</code>&lt;string&gt; &#8211; Only run on functions that match a regex. Multiple regexes can be comma separated. Scop detection will run on all functions that match ANY of the regexes provided.</dt>
<dt> <code>--polly-only-region=</code>&lt;identifier&gt; &#8211; Only run on certain regions (The provided identifier must appear in the name of the region&#8217;s entry block</dt>
<dt> <code>--polly-only-scop-detection</code> &#8211; Only run scop detection, but no other optimizations</dt>
<dt> <code>--polly-optimized-scops</code> &#8211; Polly &#8211; Dump polyhedral description of Scops optimized with the isl scheduling optimizer and the set of post-scheduling transformations is applied on the schedule tree</dt>
<dt> <code>--polly-parallel</code> &#8211; Generate thread parallel code (isl codegen only)</dt>
<dt> <code>--polly-parallel-force</code> &#8211; Force generation of thread parallel code ignoring any cost model</dt>
<dt> <code>--polly-pattern-matching-based-opts</code> &#8211; Perform optimizations based on pattern matching</dt>
<dt> <code>--polly-postopts</code> &#8211; Apply post-rescheduling optimizations such as tiling (requires <code>-polly-reschedule</code>)</dt>
<dt> <code>--polly-pragma-based-opts</code> &#8211; Apply user-directed transformation from metadata</dt>
<dt> <code>--polly-pragma-ignore-depcheck</code> &#8211; Skip the dependency check for pragma-based transformations</dt>
<dt> <code>--polly-process-unprofitable</code> &#8211; Process scops that are unlikely to benefit from Polly optimizations.</dt>
<dt> <code>--polly-register-tiling</code> &#8211; Enable register tiling</dt>
<dt> <code>--polly-report</code> &#8211; Print information about the activities of Polly</dt>
<dt> <code>--polly-reschedule</code> &#8211; Optimize SCoPs using ISL</dt>
<dt> <code>--polly-show</code> &#8211; Highlight the code regions that will be optimized in a (CFG BBs and LLVM-IR instructions)</dt>
<dt> <code>--polly-show-only</code> &#8211; Highlight the code regions that will be optimized in a (CFG only BBs)</dt>
<dt> <code>--polly-stmt-granularity=</code>&lt;value&gt; &#8211; Algorithm to use for splitting basic blocks into multiple statements</dt>
<dt>=bb</dt>
<dd> &#8211; One statement per basic block</dd>
<dt>=scalar-indep</dt>
<dd> &#8211; Scalar independence heuristic</dd>
<dt>=store</dt>
<dd> &#8211; Store-level granularity</dd>
<dt> <code>--polly-target=</code>&lt;value&gt; &#8211; The hardware to target</dt>
<dt>=cpu</dt>
<dd> &#8211; generate CPU code</dd>
<dt> <code>--polly-tiling</code> &#8211; Enable loop tiling</dt>
<dt> <code>--polly-vectorizer=</code>&lt;value&gt; &#8211; Select the vectorization strategy</dt>
<dt>=none</dt>
<dd> &#8211; No Vectorization</dd>
<dt>=polly</dt>
<dd> &#8211; Polly internal vectorizer</dd>
<dt>=stripmine</dt>
<dd> &#8211; Strip-mine outer loops for the loop-vectorizer to trigger </dd>
</dl>
