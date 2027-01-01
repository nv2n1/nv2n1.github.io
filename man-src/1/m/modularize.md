---
title: "modularize(1)"
name: "modularize"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modularize/"
description: "modularize – manual page for modularize 22"
---

<p>modularize – manual page for modularize 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: modularize.</p>
<p>USAGE: modularize [options] &lt;list of one or more header list files&gt; &lt;arguments to be passed to front end&gt;...</p>
<p>OPTIONS:</p>
<p>Color Options:</p>
<p><b>--color</b> - Use colors in output (default=autodetect)</p>
<p>General options:</p>
<p><b>-I</b> &lt;path&gt; - Include path for coverage check.</p>
<p><b>--aarch64-neon-syntax=</b>&lt;value&gt; - Choose style of NEON code to emit from AArch64 backend:</p>
<dl> 
<dt>=generic</dt> 
<dd>- Emit generic NEON assembly</dd> 
<dt>=apple</dt> 
<dd>- Emit Apple-style NEON assembly</dd>
</dl>
<p><b>--aarch64-use-aa</b> - Enable the use of AA during codegen.</p>
<p><b>--abort-on-max-devirt-iterations-reached</b> - Abort when the max iterations for devirtualization CGSCC repeat pass is reached</p>
<p><b>--allow-ginsert-as-artifact</b> - Allow G_INSERT to be considered an artifact. Hack around AMDGPU test infinite loops.</p>
<p><b>--amdgpu-atomic-optimizer-strategy=</b>&lt;value&gt; - Select DPP or Iterative strategy for scan</p>
<dl> 
<dt>=DPP</dt> 
<dd>- Use DPP operations for scan</dd> 
<dt>=Iterative</dt> 
<dd>- Use Iterative approach for scan</dd> 
<dt>=None</dt> 
<dd>- Disable atomic optimizer</dd>
</dl>
<p><b>--amdgpu-bypass-slow-div</b> - Skip 64-bit divide for dynamic 32-bit values</p>
<p><b>--amdgpu-disable-loop-alignment</b> - Do not align and prefetch loops</p>
<p><b>--amdgpu-dpp-combine</b> - Enable DPP combiner</p>
<p><b>--amdgpu-dump-hsa-metadata</b> - Dump AMDGPU HSA Metadata</p>
<p><b>--amdgpu-enable-merge-m0</b> - Merge and hoist M0 initializations</p>
<p><b>--amdgpu-indirect-call-specialization-threshold=</b>&lt;uint&gt; - A threshold controls whether an indirect call will be specialized</p>
<p><b>--amdgpu-kernarg-preload</b> - Enable preload kernel arguments to SGPRs</p>
<p><b>--amdgpu-kernarg-preload-count=</b>&lt;uint&gt; - How many kernel arguments to preload onto SGPRs</p>
<p><b>--amdgpu-module-splitting-max-depth=</b>&lt;uint&gt; - maximum search depth. 0 forces a greedy approach. warning: the algorithm is up to O(2^N), where N is the max depth.</p>
<p><b>--amdgpu-promote-alloca-to-vector-limit=</b>&lt;uint&gt; - Maximum byte size to consider promote alloca to vector</p>
<p><b>--amdgpu-promote-alloca-to-vector-max-regs=</b>&lt;uint&gt; - Maximum vector size (in 32b registers) to use when promoting alloca</p>
<p><b>--amdgpu-promote-alloca-to-vector-vgpr-ratio=</b>&lt;uint&gt; - Ratio of VGPRs to budget for promoting alloca to vectors</p>
<p><b>--amdgpu-sdwa-peephole</b> - Enable SDWA peepholer</p>
<p><b>--amdgpu-use-aa-in-codegen</b> - Enable the use of AA during codegen.</p>
<p><b>--amdgpu-verify-hsa-metadata</b> - Verify AMDGPU HSA Metadata</p>
<p><b>--amdgpu-vgpr-index-mode</b> - Use GPR indexing mode instead of movrel for vector indexing</p>
<p><b>--arc-contract-use-objc-claim-rv</b> - Enable generation of calls to objc_claimAutoreleasedReturnValue</p>
<p><b>--argext-abi-check</b> - Verify that narrow int args are properly extended per the SystemZ ABI.</p>
<p><b>--arm-add-build-attributes</b> -</p>
<p><b>--arm-implicit-it=</b>&lt;value&gt; - Allow conditional instructions outside of an IT block</p>
<dl> 
<dt>=always</dt> 
<dd>- Accept in both ISAs, emit implicit ITs in Thumb</dd> 
<dt>=never</dt> 
<dd>- Warn in ARM, reject in Thumb</dd> 
<dt>=arm</dt> 
<dd>- Accept in ARM, reject in Thumb</dd> 
<dt>=thumb</dt> 
<dd>- Warn in ARM, emit implicit ITs in Thumb</dd>
</dl>
<p><b>--asm-show-inst</b> - Emit internal instruction representation to assembly file</p>
<dl> 
<dt><b>--atomic-counter-update-promoted</b> - Do counter update using atomic fetch add</dt> 
<dd>for promoted counters only</dd>
</dl>
<p><b>--atomic-first-counter</b> - Use atomic fetch add for first counter in a function (usually the entry counter)</p>
<p><b>--basic-block-section-match-infer</b> - Enable matching and inference when generating basic block sections</p>
<p><b>--block-check-header-list-only</b> - Only warn if #include directives are inside extern or namespace blocks if the included header is in the header list.</p>
<p><b>--bounds-checking-single-trap</b> - Use one trap block per function</p>
<p><b>--bpf-stack-size=</b>&lt;int&gt; - Specify the BPF stack size limit</p>
<p><b>--cfg-hide-cold-paths=</b>&lt;number&gt; - Hide blocks with relative frequency below the given value</p>
<p><b>--cfg-hide-deoptimize-paths</b> -</p>
<p><b>--cfg-hide-unreachable-paths</b> -</p>
<p><b>--check-functions-filter=</b>&lt;regex&gt; - Only emit checks for arguments of functions whose names match the given regular expression</p>
<p><b>--conditional-counter-update</b> - Do conditional counter updates in single byte counters mode)</p>
<p><b>--cost-kind=</b>&lt;value&gt; - Target cost kind</p>
<dl> 
<dt>=throughput</dt> 
<dd>- Reciprocal throughput</dd> 
<dt>=latency</dt> 
<dd>- Instruction latency</dd> 
<dt>=code-size</dt> 
<dd>- Code size</dd> 
<dt>=size-latency</dt> 
<dd>- Code size and latency</dd> 
<dt>=all</dt> 
<dd>- Print all cost kinds</dd>
</dl>
<p><b>--coverage-check-only</b> - Only do the coverage check.</p>
<p><b>--crel</b> - Use CREL relocation format for ELF</p>
<p><b>--cs-profile-generate</b> - Perform context sensitive PGO instrumentation</p>
<p><b>--cs-profile-path=</b>&lt;string&gt; - Context sensitive profile file path</p>
<p><b>--ctx-prof-include-empty</b> - Also write profiles with all-zero counters. Intended for testing/debugging.</p>
<p><b>--ctx-profile-force-is-specialized</b> - Treat the given module as-if it were containing the post-thinlink module containing the root</p>
<p><b>--debugify-atoms</b> -</p>
<p><b>--debugify-func-limit=</b>&lt;ulong&gt; - Set max number of processed functions per pass.</p>
<p><b>--debugify-level=</b>&lt;value&gt; - Kind of debug info to add</p>
<dl> 
<dt>=locations</dt> 
<dd>- Locations only</dd> 
<dt>=location+variables</dt> 
<dd>- Locations and Variables</dd>
</dl>
<p><b>--debugify-quiet</b> - Suppress verbose debugify output</p>
<p><b>--devirtualize-speculatively</b> - Enable speculative devirtualization optimization</p>
<p><b>--disable-auto-upgrade-debug-info</b> - Disable autoupgrade of debug info</p>
<p><b>--disable-i2p-p2i-opt</b> - Disables inttoptr/ptrtoint roundtrip optimization</p>
<p><b>--disable-promote-alloca-to-lds</b> - Disable promote alloca to LDS</p>
<p><b>--disable-promote-alloca-to-vector</b> - Disable promote alloca to vector</p>
<p><b>--disable-qfp-opt</b> - Disable optimization of Qfloat operations.</p>
<p><b>--disable-qfp-opt-mul</b> - Disable optimization of Qfloat operations for multiply.</p>
<p><b>--display-file-lists</b> - Display lists of good files (no compile errors), problem files, and a combined list with problem files preceded by a '#'.</p>
<p><b>--do-counter-promotion</b> - Do counter register promotion</p>
<p><b>--dot-cfg-mssa=</b>&lt;file name for generated dot file&gt; - file name for generated dot file</p>
<p><b>--dwarf-version=</b>&lt;int&gt; - Dwarf version</p>
<p><b>--dwarf64</b> - Generate debugging info in the 64-bit DWARF format</p>
<p><b>--elide-all-zero-branch-weights</b> -</p>
<p><b>--emit-bb-hash</b> - Emit the hash of basic block in the SHT_LLVM_BB_ADDR_MAP section.</p>
<p><b>--emit-compact-unwind-non-canonical</b> - Whether to try to emit Compact Unwind for non canonical entries.</p>
<p><b>--emit-dwarf-unwind=</b>&lt;value&gt; - Whether to emit DWARF EH frame entries.</p>
<dl> 
<dt>=always</dt> 
<dd>- Always emit EH frame entries</dd> 
<dt>=no-compact-unwind</dt> 
<dd>- Only emit EH frame entries when compact unwind is not available</dd> 
<dt>=default</dt> 
<dd>- Use target platform default</dd>
</dl>
<p><b>--emit-gnuas-syntax-on-zos</b> - Emit GNU Assembly Syntax on z/OS.</p>
<p><b>--emscripten-cxx-exceptions-allowed=</b>&lt;string&gt; - The list of function names in which Emscripten-style exception handling is enabled (see emscripten EMSCRIPTEN_CATCHING_ALLOWED options)</p>
<p><b>--enable-cse-in-irtranslator</b> - Should enable CSE in irtranslator</p>
<p><b>--enable-cse-in-legalizer</b> - Should enable CSE in Legalizer</p>
<p><b>--enable-devirtualize-speculatively</b> - Enable speculative devirtualization optimization</p>
<p><b>--enable-emscripten-cxx-exceptions</b> - WebAssembly Emscripten-style exception handling</p>
<p><b>--enable-emscripten-sjlj</b> - WebAssembly Emscripten-style setjmp/longjmp handling</p>
<p><b>--enable-gvn-hoist</b> - Enable the GVN hoisting pass (default = off)</p>
<p><b>--enable-gvn-memdep</b> -</p>
<p><b>--enable-gvn-memoryssa</b> -</p>
<p><b>--enable-gvn-sink</b> - Enable the GVN sinking pass (default = off)</p>
<p><b>--enable-jump-table-to-switch</b> - Enable JumpTableToSwitch pass (default = off)</p>
<p><b>--enable-load-in-loop-pre</b> -</p>
<p><b>--enable-load-pre</b> -</p>
<p><b>--enable-loop-simplifycfg-term-folding</b> -</p>
<p><b>--enable-name-compression</b> - Enable name/filename string compression</p>
<p><b>--enable-poison-reuse-guard</b> - Enable poison-reuse guard</p>
<p><b>--enable-split-backedge-in-load-pre</b> -</p>
<p><b>--enable-split-loopiv-heuristic</b> - Enable loop iv regalloc heuristic</p>
<p><b>--enable-vtable-profile-use</b> - If ThinLTO and WPD is enabled and this option is true, vtable profiles will be used by ICP pass for more efficient indirect call sequence. If false, type profiles won't be used.</p>
<p><b>--enable-vtable-value-profiling</b> - If true, the virtual table address will be instrumented to know the types of a C++ pointer. The information is used in indirect call promotion to do selective vtable-based comparison.</p>
<p><b>--execute-concurrency=</b>&lt;uint&gt; - The number of threads used to process all files in parallel. Set to 0 for hardware concurrency. This flag only applies to all-TUs.</p>
<p><b>--executor=</b>&lt;string&gt; - The name of the executor to use.</p>
<p><b>--expand-variadics-override=</b>&lt;value&gt; - Override the behaviour of expand-variadics</p>
<dl> 
<dt>=unspecified</dt> 
<dd>- Use the implementation defaults</dd> 
<dt>=disable</dt> 
<dd>- Disable the pass entirely</dd> 
<dt>=optimize</dt> 
<dd>- Optimise without changing ABI</dd> 
<dt>=lowering</dt> 
<dd>- Change variadic calling convention</dd>
</dl>
<p><b>--experimental-debug-variable-locations</b> - Use experimental new value-tracking variable locations</p>
<p><b>--fatal-warnings</b> - Treat warnings as errors</p>
<p><b>--fdpic</b> - Use the FDPIC ABI</p>
<p><b>--filter=</b>&lt;string&gt; - Only process files that match this filter. This flag only applies to all-TUs.</p>
<p><b>--force-tail-folding-style=</b>&lt;value&gt; - Force the tail folding style</p>
<dl> 
<dt>=none</dt> 
<dd>- Disable tail folding</dd> 
<dt>=data</dt> 
<dd>- Create lane mask for data only, using active.lane.mask intrinsic</dd> 
<dt>=data-without-lane-mask</dt> 
<dd>- Create lane mask with compare/stepvector</dd> 
<dt>=data-and-control</dt> 
<dd>- Create lane mask using active.lane.mask intrinsic, and use it for both data and control flow</dd> 
<dt>=data-and-control-without-rt-check</dt> 
<dd>- Similar to data-and-control, but remove the runtime check</dd> 
<dt>=data-with-evl</dt> 
<dd>- Use predicated EVL instructions for tail folding. If EVL is unsupported, fallback to data-without-lane-mask.</dd> 
<dt><b>--fs-profile-debug-bw-threshold=</b>&lt;uint&gt; - Only show debug message if the source branch weight is greater</dt> 
<dd>than this value.</dd>
</dl>
<p><b>--fs-profile-debug-prob-diff-threshold=</b>&lt;uint&gt; - Only show debug message if the branch probability is greater than this value (in percentage).</p>
<p><b>--generate-merged-base-profiles</b> - When generating nested context-sensitive profiles, always generate extra base profile for function with all its context profiles merged into it.</p>
<dl> 
<dt><b>--gpsize=</b>&lt;uint&gt; - Global Pointer Addressing Size.</dt> 
<dd>The default size is 8.</dd>
</dl>
<p><b>--gsframe</b> - Whether to emit .sframe unwind sections.</p>
<p><b>--hash-based-counter-split</b> - Rename counter variable of a comdat function based on cfg hash</p>
<p><b>--hexagon-add-build-attributes</b> -</p>
<p><b>--hexagon-rdf-limit=</b>&lt;uint&gt; -</p>
<p><b>--hot-cold-split</b> - Enable hot-cold splitting pass</p>
<p><b>--hwasan-percentile-cutoff-hot=</b>&lt;int&gt; - Hot percentile cutoff.</p>
<p><b>--hwasan-random-rate=</b>&lt;number&gt; - Probability value in the range [0.0, 1.0] to keep instrumentation of a function. Note: instrumentation can be skipped randomly OR because of the hot percentile cutoff, if both are supplied.</p>
<p><b>--implicit-mapsyms</b> - Allow mapping symbol at section beginning to be implicit, lowering number of mapping symbols at the expense of some portability. Recommended for projects that can build all their object files using this option</p>
<p><b>--import-all-index</b> - Import all external functions in index.</p>
<p><b>--incremental-linker-compatible</b> - When used with filetype=obj, emit an object file which can be used with an incremental linker</p>
<p><b>--instcombine-code-sinking</b> - Enable code sinking</p>
<p><b>--instcombine-guard-widening-window=</b>&lt;uint&gt; - How wide an instruction window to bypass looking for another guard</p>
<p><b>--instcombine-max-num-phis=</b>&lt;uint&gt; - Maximum number phis to handle in intptr/ptrint folding</p>
<p><b>--instcombine-max-sink-users=</b>&lt;uint&gt; - Maximum number of undroppable users for instruction sinking</p>
<p><b>--instcombine-maxarray-size=</b>&lt;uint&gt; - Maximum array size considered when doing a combine</p>
<p><b>--instcombine-negator-enabled</b> - Should we attempt to sink negations?</p>
<p><b>--instcombine-negator-max-depth=</b>&lt;uint&gt; - What is the maximal lookup depth when trying to check for viability of negation sinking.</p>
<p><b>--instrprof-atomic-counter-update-all</b> - Make all profile counter updates atomic (for testing only)</p>
<p><b>--internalize-public-api-file=</b>&lt;filename&gt; - A file containing list of symbol names to preserve</p>
<p><b>--internalize-public-api-list=</b>&lt;list&gt; - A list of symbol names to preserve</p>
<p><b>--intrinsic-cost-strategy=</b>&lt;value&gt; - Costing strategy for intrinsic instructions</p>
<dl> 
<dt>=instruction-cost</dt> 
<dd>- Use TargetTransformInfo::getInstructionCost</dd> 
<dt>=intrinsic-cost</dt> 
<dd>- Use TargetTransformInfo::getIntrinsicInstrCost</dd> 
<dt>=type-based-intrinsic-cost</dt> 
<dd>- Calculate the intrinsic cost based only on argument types</dd>
</dl>
<p><b>--iterative-counter-promotion</b> - Allow counter promotion across the whole loop nest.</p>
<p><b>--loongarch-use-aa</b> - Enable the use of AA during codegen.</p>
<p><b>--lower-allow-check-percentile-cutoff-hot=</b>&lt;int&gt; - Hot percentile cutoff.</p>
<p><b>--lower-allow-check-random-rate=</b>&lt;number&gt; - Probability value in the range [0.0, 1.0] of unconditional pseudo-random checks.</p>
<p><b>--lto-aix-system-assembler=</b>&lt;path&gt; - Path to a system assembler, picked up on AIX only</p>
<p><b>--lto-embed-bitcode=</b>&lt;value&gt; - Embed LLVM bitcode in object files produced by LTO</p>
<dl> 
<dt>=none</dt> 
<dd>- Do not embed</dd> 
<dt>=optimized</dt> 
<dd>- Embed after all optimization passes</dd> 
<dt>=post-merge-pre-opt</dt> 
<dd>- Embed post merge, but before optimizations</dd>
</dl>
<p><b>--lto-pass-remarks-filter=</b>&lt;regex&gt; - Only record optimization remarks from passes whose names match the given regular expression</p>
<p><b>--lto-pass-remarks-format=</b>&lt;format&gt; - The format used for serializing remarks (default: YAML)</p>
<p><b>--lto-pass-remarks-output=</b>&lt;filename&gt; - Output filename for pass remarks</p>
<p><b>--matrix-default-layout=</b>&lt;value&gt; - Sets the default matrix layout</p>
<dl> 
<dt>=column-major</dt> 
<dd>- Use column-major layout</dd> 
<dt>=row-major</dt> 
<dd>- Use row-major layout</dd>
</dl>
<p><b>--matrix-print-after-transpose-opt</b> -</p>
<p><b>--max-counter-promotions=</b>&lt;int&gt; - Max number of allowed counter promotions</p>
<p><b>--max-counter-promotions-per-loop=</b>&lt;uint&gt; - Max number counter promotions per loop to avoid increasing register pressure too much</p>
<p><b>--mc-relax-all</b> - When used with filetype=obj, relax all fixups in the emitted object file</p>
<p><b>--mcabac</b> - tbd</p>
<p><b>--merror-missing-parenthesis</b> - Error for missing parenthesis around predicate registers</p>
<p><b>--merror-noncontigious-register</b> - Error for register names that aren't contigious</p>
<p><b>--mhvx</b> - Enable Hexagon Vector eXtensions</p>
<p><b>--mhvx=</b>&lt;value&gt; - Enable Hexagon Vector eXtensions</p>
<dl> 
<dt>=v60</dt> 
<dd>- Build for HVX v60</dd> 
<dt>=v62</dt> 
<dd>- Build for HVX v62</dd> 
<dt>=v65</dt> 
<dd>- Build for HVX v65</dd> 
<dt>=v66</dt> 
<dd>- Build for HVX v66</dd> 
<dt>=v67</dt> 
<dd>- Build for HVX v67</dd> 
<dt>=v68</dt> 
<dd>- Build for HVX v68</dd> 
<dt>=v69</dt> 
<dd>- Build for HVX v69</dd> 
<dt>=v71</dt> 
<dd>- Build for HVX v71</dd> 
<dt>=v73</dt> 
<dd>- Build for HVX v73</dd> 
<dt>=v75</dt> 
<dd>- Build for HVX v75</dd> 
<dt>=v79</dt> 
<dd>- Build for HVX v79</dd> 
<dt>=v81</dt> 
<dd>- Build for HVX v81</dd>
</dl>
<p><b>--mips-compact-branches=</b>&lt;value&gt; - MIPS Specific: Compact branch policy.</p>
<dl> 
<dt>=never</dt> 
<dd>- Do not use compact branches if possible.</dd> 
<dt>=optimal</dt> 
<dd>- Use compact branches where appropriate (default).</dd> 
<dt>=always</dt> 
<dd>- Always use compact branches if possible.</dd>
</dl>
<p><b>--mips16-constant-islands</b> - Enable mips16 constant islands.</p>
<p><b>--mips16-hard-float</b> - Enable mips16 hard float.</p>
<p><b>--mir-strip-debugify-only</b> - Should mir-strip-debug only strip debug info from debugified modules by default</p>
<p><b>--misexpect-tolerance=</b>&lt;uint&gt; - Prevents emitting diagnostics when profile counts are within N% of the threshold..</p>
<p><b>--mno-compound</b> - Disable looking for compound instructions for Hexagon</p>
<p><b>--mno-fixup</b> - Disable fixing up resolved relocations for Hexagon</p>
<p><b>--mno-ldc1-sdc1</b> - Expand double precision loads and stores to their single precision counterparts</p>
<p><b>--mno-pairing</b> - Disable looking for duplex instructions for Hexagon</p>
<p><b>--module-map-path=</b>&lt;string&gt; - Turn on module map output and specify output path or file name. If no path is specified and if prefix option is specified, use prefix for file path.</p>
<p><b>--ms-secure-hotpatch-functions-file=</b>&lt;filename&gt; - A file containing list of mangled function names to mark for Windows Secure Hot-Patching</p>
<p><b>--ms-secure-hotpatch-functions-list=</b>&lt;list&gt; - A list of mangled function names to mark for Windows Secure Hot-Patching</p>
<p><b>--mwarn-missing-parenthesis</b> - Warn for missing parenthesis around predicate registers</p>
<p><b>--mwarn-noncontigious-register</b> - Warn for register names that aren't contigious</p>
<p><b>--mwarn-sign-mismatch</b> - Warn for mismatching a signed and unsigned value</p>
<p><b>--no-coverage-check</b> - Don't do the coverage check.</p>
<p><b>--no-deprecated-warn</b> - Suppress all deprecated warnings</p>
<p><b>--no-discriminators</b> - Disable generation of discriminator information.</p>
<p><b>--no-type-check</b> - Suppress type errors (Wasm)</p>
<p><b>--no-warn</b> - Suppress all warnings</p>
<p><b>--nvptx-approx-log2f32</b> - NVPTX Specific: whether to use lg2.approx for log2</p>
<p><b>--nvptx-sched4reg</b> - NVPTX Specific: schedule for register pressue</p>
<p><b>--object-size-offset-visitor-max-visit-instructions=</b>&lt;uint&gt; - Maximum number of instructions for ObjectSizeOffsetVisitor to look at</p>
<p><b>--pgo-block-coverage</b> - Use this option to enable basic block coverage instrumentation</p>
<p><b>--pgo-temporal-instrumentation</b> - Use this option to enable temporal instrumentation</p>
<p><b>--pgo-view-block-coverage-graph</b> - Create a dot file of CFGs with block coverage inference information</p>
<p><b>--prefix=</b>&lt;string&gt; - Prepend header file paths with this prefix. If not specified, the files are considered to be relative to the header list file.</p>
<p><b>--print-pipeline-passes</b> - Print a '-passes' compatible string describing the pipeline (best-effort only).</p>
<dl> 
<dt><b>--problem-files-list=</b>&lt;string&gt; - List of files with compilation or modularization problems for assistant mode.</dt> 
<dd>This will be excluded.</dd>
</dl>
<p><b>--profcheck-annotate-select</b> - Also inject (if missing) and verify MD_prof for `select` instructions</p>
<p><b>--profcheck-default-function-entry-count=</b>&lt;long&gt; -</p>
<p><b>--profcheck-default-select-false-weight=</b>&lt;uint&gt; - When annotating `select` instructions, this value will be used for the second ('false') case.</p>
<p><b>--profcheck-default-select-true-weight=</b>&lt;uint&gt; - When annotating `select` instructions, this value will be used for the first ('true') case.</p>
<p><b>--profcheck-weights-for-test</b> - Generate weights with small values for tests.</p>
<p><b>--profile-correlate=</b>&lt;value&gt; - Use debug info or binary file to correlate profiles.</p>
<dl> 
<dt>=&lt;empty&gt;</dt> 
<dd>- No profile correlation</dd> 
<dt>=debug-info</dt> 
<dd>- Use debug info to correlate</dd> 
<dt>=binary</dt> 
<dd>- Use binary to correlate</dd>
</dl>
<p><b>--promote-alloca-vector-loop-user-weight=</b>&lt;uint&gt; - The bonus weight of users of allocas within loop when sorting profitable allocas</p>
<p><b>--propeller-infer-threshold=</b>&lt;number&gt; - Threshold for infer stale profile</p>
<p><b>--r600-ir-structurize</b> - Use StructurizeCFG IR pass</p>
<p><b>--riscv-add-build-attributes</b> -</p>
<p><b>--riscv-use-aa</b> - Enable the use of AA during codegen.</p>
<p><b>--root-module=</b>&lt;string&gt; - Specify the name of the root module.</p>
<p><b>--runtime-counter-relocation</b> - Enable relocating counters at runtime.</p>
<p><b>--safepoint-ir-verifier-print-only</b> -</p>
<p><b>--sample-profile-check-record-coverage=</b>&lt;N&gt; - Emit a warning if less than N% of records in the input profile are matched to the IR.</p>
<p><b>--sample-profile-check-sample-coverage=</b>&lt;N&gt; - Emit a warning if less than N% of samples in the input profile are matched to the IR.</p>
<p><b>--sample-profile-max-propagate-iterations=</b>&lt;uint&gt; - Maximum number of iterations to go through when propagating sample block/edge weights through the CFG.</p>
<p><b>--sampled-instr-burst-duration=</b>&lt;uint&gt; - Set the profile instrumentation burst duration, which can range from 1 to the value of 'sampled-instr-period' (0 is invalid). This number of samples will be recorded for each 'sampled-instr-period' count update. Setting to 1 enables simple sampling, in which case it is recommended to set 'sampled-instr-period' to a prime number.</p>
<p><b>--sampled-instr-period=</b>&lt;uint&gt; - Set the profile instrumentation sample period. A sample period of 0 is invalid. For each sample period, a fixed number of consecutive samples will be recorded. The number is controlled by 'sampled-instr-burst-duration' flag. The default sample period of 65536 is optimized for generating efficient code that leverages unsigned short integer wrapping in overflow, but this is disabled under simple sampling (burst duration = 1).</p>
<p><b>--sampled-instrumentation</b> - Do PGO instrumentation sampling</p>
<p><b>--sanitizer-early-opt-ep</b> - Insert sanitizers on OptimizerEarlyEP.</p>
<p><b>--save-temp-labels</b> - Don't discard temporary labels</p>
<p><b>--skip-ret-exit-block</b> - Suppress counter promotion if exit blocks contain ret.</p>
<dl> 
<dt><b>--speculative-counter-promotion-max-exiting=</b>&lt;uint&gt; - The max number of exiting blocks of a loop to allow</dt> 
<dd>speculative counter promotion</dd> 
<dt><b>--speculative-counter-promotion-to-loop</b> - When the option is false, if the target block is in a loop, the promotion will be disallowed unless the promoted counter</dt> 
<dd>update can be further/iteratively promoted into an acyclic region.</dd>
</dl>
<p><b>--spirv-emit-op-names</b> - Emit OpName for all instructions</p>
<p><b>--spirv-ext=</b>&lt;value&gt; - Specify list of enabled SPIR-V extensions</p>
<p><b>--spv-allow-unknown-intrinsics[=</b>&lt;intrinsic_prefix_0,intrinsic_prefix_1&gt;] - Emit unknown intrinsics as calls to external functions. A comma-separated input list of intrinsic prefixes must be provided, and only intrinsics carrying a listed prefix get emitted as described.</p>
<p><b>--spv-dump-deps</b> - Dump MIR with SPIR-V dependencies info</p>
<p><b>--spv-emit-nonsemantic-debug-info</b> - Emit SPIR-V NonSemantic.Shader.DebugInfo.100 instructions</p>
<p><b>--summary-file=</b>&lt;string&gt; - The summary file to use for function importing.</p>
<dl> 
<dt><b>--sve-tail-folding=</b>&lt;string&gt; - Control the use of vectorisation using tail-folding for SVE where the option is specified in the form (Initial)[+(Flag1|Flag2|...)]:</dt> 
<dd>disabled (Initial) No loop types will vectorize using tail-folding default (Initial) Uses the default tail-folding settings for the target CPU all (Initial) All legal loop types will vectorize using tail-folding simple (Initial) Use tail-folding for simple loops (not reductions or recurrences) reductions Use tail-folding for loops containing reductions noreductions Inverse of above recurrences Use tail-folding for loops containing fixed order recurrences norecurrences Inverse of above reverse Use tail-folding for loops requiring reversed predicates noreverse Inverse of above</dd>
</dl>
<p><b>--tail-predication=</b>&lt;value&gt; - MVE tail-predication pass options</p>
<dl> 
<dt>=disabled</dt> 
<dd>- Don't tail-predicate loops</dd> 
<dt>=enabled-no-reductions</dt> 
<dd>- Enable tail-predication, but not for reduction loops</dd> 
<dt>=enabled</dt> 
<dd>- Enable tail-predication, including reduction loops</dd> 
<dt>=force-enabled-no-reductions</dt> 
<dd>- Enable tail-predication, but not for reduction loops, and force this which might be unsafe</dd> 
<dt>=force-enabled</dt> 
<dd>- Enable tail-predication, including reduction loops, and force this which might be unsafe</dd>
</dl>
<p><b>--target-abi=</b>&lt;string&gt; - The name of the ABI to be targeted from the backend.</p>
<p><b>--thinlto-assume-merged</b> - Assume the input has already undergone ThinLTO function importing and the other pre-optimization pipeline changes.</p>
<p><b>--threads=</b>&lt;int&gt; -</p>
<p><b>--translator-compatibility-mode</b> - SPIR-V Translator compatibility mode</p>
<p><b>--ubsan-guard-checks</b> - Guard UBSAN checks with `llvm.allow.ubsan.check()`.</p>
<p><b>--use-undef</b> - Use undef when generating programs.</p>
<p><b>--verify-region-info</b> - Verify region info (time consuming)</p>
<p><b>--vp-counters-per-site=</b>&lt;number&gt; - The average number of profile counters allocated per value profiling site.</p>
<p><b>--vp-static-alloc</b> - Do static counter allocation for value profiler</p>
<p><b>--wasm-enable-eh</b> - WebAssembly exception handling</p>
<p><b>--wasm-enable-sjlj</b> - WebAssembly setjmp/longjmp handling</p>
<p><b>--wasm-use-legacy-eh</b> - WebAssembly exception handling (legacy)</p>
<dl> 
<dt><b>--x86-align-branch=</b>&lt;string&gt; - Specify types of branches to align (plus separated list of types):</dt> 
<dd>jcc indicates conditional jumps fused indicates fused conditional jumps jmp indicates direct unconditional jumps call indicates direct and indirect calls ret indicates rets indirect indicates indirect unconditional jumps</dd>
</dl>
<p><b>--x86-align-branch-boundary=</b>&lt;uint&gt; - Control how the assembler should align branches with NOP. If the boundary's size is not 0, it should be a power of 2 and no less than 32. Branches will be aligned to prevent from being across or against the boundary of specified size. The default value 0 does not align branches.</p>
<dl> 
<dt><b>--x86-branches-within-32B-boundaries</b> - Align selected instructions to mitigate negative performance impact of Intel's micro code update for errata skx102.</dt> 
<dd>May break assumptions about labels corresponding to particular instructions, and should be used with caution.</dd>
</dl>
<p><b>--x86-enable-apx-for-relocation</b> - Enable APX features (EGPR, NDD and NF) for instructions with relocations on x86-64 ELF</p>
<p><b>--x86-pad-max-prefix-size=</b>&lt;uint&gt; - Maximum number of prefixes to use for padding</p>
<p><b>--x86-relax-relocations</b> - Emit GOTPCRELX/REX_GOTPCRELX/CODE_4_GOTPCRELX instead of GOTPCREL on x86-64 ELF</p>
<p><b>--x86-sse2avx</b> - Specify that the assembler should encode SSE instructions with VEX prefix</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>IR2Vec Options:</p>
<p><b>--ir2vec-arg-weight=</b>&lt;number&gt; - Weight for argument embeddings</p>
<p><b>--ir2vec-kind=</b>&lt;value&gt; - IR2Vec embedding kind</p>
<dl> 
<dt>=symbolic</dt> 
<dd>- Generate symbolic embeddings</dd> 
<dt>=flow-aware</dt> 
<dd>- Generate flow-aware embeddings</dd>
</dl>
<p><b>--ir2vec-opc-weight=</b>&lt;number&gt; - Weight for opcode embeddings</p>
<p><b>--ir2vec-type-weight=</b>&lt;number&gt; - Weight for type embeddings</p>
<p><b>--ir2vec-vocab-path=</b>&lt;string&gt; - Path to the vocabulary file for IR2Vec</p>
<p>MIR2Vec Options:</p>
<p><b>--mir2vec-common-operand-weight=</b>&lt;number&gt; - Weight for common operand embeddings</p>
<p><b>--mir2vec-kind=</b>&lt;value&gt; - MIR2Vec embedding kind</p>
<dl> 
<dt>=symbolic</dt> 
<dd>- Generate symbolic embeddings for MIR</dd>
</dl>
<p><b>--mir2vec-opc-weight=</b>&lt;number&gt; - Weight for machine opcode embeddings</p>
<p><b>--mir2vec-reg-operand-weight=</b>&lt;number&gt; - Weight for register operand embeddings</p>
<p><b>--mir2vec-vocab-path=</b>&lt;string&gt; - Path to the vocabulary file for MIR2Vec</p>
<p>Polly Options: Configure the polly loop optimizer</p>
<p><b>--polly</b> - Enable the polly optimizer (with <b>-O1</b>, <b>-O2</b> or <b>-O3</b>)</p>
<p><b>--polly-2nd-level-tiling</b> - Enable a 2nd level loop of loop tiling</p>
<p><b>--polly-annotate-metadata-vectorize</b> - Append vectorize enable/disable metadata from polly</p>
<p><b>--polly-ast-print-accesses</b> - Print memory access functions</p>
<p><b>--polly-context=</b>&lt;isl parameter set&gt; - Provide additional constraints on the context parameters</p>
<p><b>--polly-dce-precise-steps=</b>&lt;int&gt; - The number of precise steps between two approximating iterations. (A value of <b>-1</b> schedules another approximation stage before the actual dead code elimination.</p>
<p><b>--polly-delicm-max-ops=</b>&lt;int&gt; - Maximum number of isl operations to invest for lifetime analysis; 0=no limit</p>
<p><b>--polly-detect-full-functions</b> - Allow the detection of full functions</p>
<p><b>--polly-dump-after</b> - Dump module after Polly transformations into a file suffixed with &quot;-after&quot;</p>
<p><b>--polly-dump-after-file=</b>&lt;string&gt; - Dump module after Polly transformations to the given file</p>
<p><b>--polly-dump-before</b> - Dump module before Polly transformations into a file suffixed with &quot;-before&quot;</p>
<p><b>--polly-dump-before-file=</b>&lt;string&gt; - Dump module before Polly transformations to the given file</p>
<p><b>--polly-enable-simplify</b> - Simplify SCoP after optimizations</p>
<p><b>--polly-ignore-func=</b>&lt;string&gt; - Ignore functions that match a regex. Multiple regexes can be comma separated. Scop detection will ignore all functions that match ANY of the regexes provided.</p>
<p><b>--polly-isl-arg=</b>&lt;argument&gt; - Option passed to ISL</p>
<p><b>--polly-matmul-opt</b> - Perform optimizations of matrix multiplications based on pattern matching</p>
<p><b>--polly-on-isl-error-abort</b> - Abort if an isl error is encountered</p>
<p><b>--polly-only-func=</b>&lt;string&gt; - Only run on functions that match a regex. Multiple regexes can be comma separated. Scop detection will run on all functions that match ANY of the regexes provided.</p>
<p><b>--polly-only-region=</b>&lt;identifier&gt; - Only run on certain regions (The provided identifier must appear in the name of the region's entry block</p>
<p><b>--polly-only-scop-detection</b> - Only run scop detection, but no other optimizations</p>
<p><b>--polly-optimized-scops</b> - Polly - Dump polyhedral description of Scops optimized with the isl scheduling optimizer and the set of post-scheduling transformations is applied on the schedule tree</p>
<p><b>--polly-parallel</b> - Generate thread parallel code (isl codegen only)</p>
<p><b>--polly-parallel-force</b> - Force generation of thread parallel code ignoring any cost model</p>
<p><b>--polly-pattern-matching-based-opts</b> - Perform optimizations based on pattern matching</p>
<p><b>--polly-postopts</b> - Apply post-rescheduling optimizations such as tiling (requires <b>-polly-reschedule</b>)</p>
<p><b>--polly-pragma-based-opts</b> - Apply user-directed transformation from metadata</p>
<p><b>--polly-pragma-ignore-depcheck</b> - Skip the dependency check for pragma-based transformations</p>
<p><b>--polly-print-ast</b> - Print the ISL abstract syntax tree</p>
<p><b>--polly-print-delicm</b> - Polly - Print DeLICM/DePRE</p>
<p><b>--polly-print-deps</b> - Polly - Print dependences</p>
<p><b>--polly-print-detect</b> - Polly - Print static control parts (SCoPs)</p>
<p><b>--polly-print-flatten-schedule</b> - A polly pass</p>
<p><b>--polly-print-import-jscop</b> - Polly - Print Scop import result</p>
<p><b>--polly-print-mse</b> - Polly - Print Maximal static expansion of SCoP</p>
<p><b>--polly-print-opt-isl</b> - A polly pass</p>
<p><b>--polly-print-optree</b> - Polly - Print forward operand tree result</p>
<p><b>--polly-print-scops</b> - Print polyhedral description of all regions</p>
<p><b>--polly-print-simplify</b> - Polly - Print Simplify actions</p>
<p><b>--polly-process-unprofitable</b> - Process scops that are unlikely to benefit from Polly optimizations.</p>
<p><b>--polly-register-tiling</b> - Enable register tiling</p>
<p><b>--polly-report</b> - Print information about the activities of Polly</p>
<p><b>--polly-reschedule</b> - Optimize SCoPs using ISL</p>
<p><b>--polly-show</b> - Highlight the code regions that will be optimized in a (CFG BBs and LLVM-IR instructions)</p>
<p><b>--polly-show-only</b> - Highlight the code regions that will be optimized in a (CFG only BBs)</p>
<p><b>--polly-stmt-granularity=</b>&lt;value&gt; - Algorithm to use for splitting basic blocks into multiple statements</p>
<dl> 
<dt>=bb</dt> 
<dd>- One statement per basic block</dd> 
<dt>=scalar-indep</dt> 
<dd>- Scalar independence heuristic</dd> 
<dt>=store</dt> 
<dd>- Store-level granularity</dd>
</dl>
<p><b>--polly-tc-opt</b> - Perform optimizations of tensor contractions based on pattern matching</p>
<p><b>--polly-tiling</b> - Enable loop tiling</p>
<p><b>--polly-vectorizer=</b>&lt;value&gt; - Select the vectorization strategy</p>
<dl> 
<dt>=none</dt> 
<dd>- No Vectorization</dd> 
<dt>=stripmine</dt> 
<dd>- Strip-mine outer loops for the loop-vectorizer to trigger</dd>
</dl>
