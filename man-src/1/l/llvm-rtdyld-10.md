---

title: "llvm-rtdyld-10(1)"
name: "llvm-rtdyld-10"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-rtdyld-10/"
description: "llvm-rtdyld – manual page for llvm-rtdyld 10"
---

<p> llvm-rtdyld &#8211; manual page for llvm-rtdyld 10 </p>
<h2>DESCRIPTION</h2>
<p> OVERVIEW: llvm MC-JIT tool </p>
<p> USAGE: llvm-rtdyld [options] &lt;input files&gt; <code>--args</code> &lt;program arguments&gt;&#8230; </p>
<p> OPTIONS: </p>
<p> Color Options:</p>
<dl>
<dt> <code>--color</code> &#8211; Use colors in output (default=autodetect)</dt></dl>
<dd>General options:</dd>
<dl>
<dt> <code>--aarch64-neon-syntax=</code>&lt;value&gt; &#8211; Choose style of NEON code to emit from AArch64 backend:</dt>
<dt>=generic</dt>
<dd> &#8211; Emit generic NEON assembly</dd>
<dt>=apple</dt>
<dd> &#8211; Emit Apple-style NEON assembly</dd>
<dt> <code>--amdgpu-disable-loop-alignment</code> &#8211; Do not align and prefetch loops</dt>
<dt> <code>--amdgpu-disable-power-sched</code> &#8211; Disable scheduling to minimize mAI power bursts</dt>
<dt> <code>--amdgpu-dpp-combine</code> &#8211; Enable DPP combiner</dt>
<dt> <code>--amdgpu-dump-hsa-metadata</code> &#8211; Dump AMDGPU HSA Metadata</dt>
<dt> <code>--amdgpu-enable-global-sgpr-addr</code> &#8211; Enable use of SGPR regs for GLOBAL LOAD/STORE instructions</dt>
<dt> <code>--amdgpu-enable-merge-m0</code> &#8211; Merge and hoist M0 initializations</dt>
<dt> <code>--amdgpu-sdwa-peephole</code> &#8211; Enable SDWA peepholer</dt>
<dt> <code>--amdgpu-verify-hsa-metadata</code> &#8211; Verify AMDGPU HSA Metadata</dt>
<dt> <code>--amdgpu-vgpr-index-mode</code> &#8211; Use GPR indexing mode instead of movrel for vector indexing</dt>
<dt> <code>--args</code> &lt;string&gt;&#8230; &#8211; &lt;program arguments&gt;&#8230;</dt>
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
<dt><code>--atomic-counter-update-promoted</code> &#8211; Do counter update using atomic fetch add</dt>
<dd>for promoted counters only</dd>
<dt> <code>--bounds-checking-single-trap</code> &#8211; Use one trap block per function</dt>
<dt> <code>--check=</code>&lt;string&gt; &#8211; File containing RuntimeDyld verifier checks.</dt>
<dt> <code>--cost-kind=</code>&lt;value&gt; &#8211; Target cost kind</dt>
<dt>=throughput</dt>
<dd> &#8211; Reciprocal throughput</dd>
<dt>=latency</dt>
<dd> &#8211; Instruction latency</dd>
<dt>=code-size</dt>
<dd> &#8211; Code size</dd>
<dt> <code>--cvp-dont-add-nowrap-flags</code> &#8211;</dt>
<dt> <code>--debugify-quiet</code> &#8211; Suppress verbose debugify output</dt>
<dt> <code>--disable-promote-alloca-to-lds</code> &#8211; Disable promote alloca to LDS</dt>
<dt> <code>--disable-promote-alloca-to-vector</code> &#8211; Disable promote alloca to vector</dt>
<dt> <code>--do-counter-promotion</code> &#8211; Do counter register promotion</dt>
<dt> <code>--dylib=</code>&lt;string&gt; &#8211; Add library.</dt>
<dt> <code>--emscripten-cxx-exceptions-whitelist=</code>&lt;string&gt; &#8211; The list of function names in which Emscripten-style exception handling is enabled (see emscripten EMSCRIPTEN_CATCHING_WHITELIST options)</dt>
<dt> <code>--enable-cse-in-irtranslator</code> &#8211; Should enable CSE in irtranslator</dt>
<dt> <code>--enable-cse-in-legalizer</code> &#8211; Should enable CSE in Legalizer</dt>
<dt> <code>--enable-emscripten-cxx-exceptions</code> &#8211; WebAssembly Emscripten-style exception handling</dt>
<dt> <code>--enable-emscripten-sjlj</code> &#8211; WebAssembly Emscripten-style setjmp/longjmp handling</dt>
<dt> <code>--enable-gvn-memdep</code> &#8211;</dt>
<dt> <code>--enable-load-pre</code> &#8211;</dt>
<dt> <code>--enable-loop-simplifycfg-term-folding</code> &#8211;</dt>
<dt> <code>--enable-name-compression</code> &#8211; Enable name string compression</dt>
<dt> <code>--entry=</code>&lt;string&gt; &#8211; Function to call as entry point.</dt>
<dd>Action to perform:</dd>
<dt> <code>--execute</code> &#8211; Load, link, and execute the inputs.</dt>
<dt> <code>--printline</code> &#8211; Load, link, and print line information for each function.</dt>
<dt> <code>--printdebugline</code> &#8211; Load, link, and print line information for each function using the debug object</dt>
<dt> <code>--printobjline</code> &#8211; Like <code>-printlineinfo</code> but does not load the object first</dt>
<dt> <code>--verify</code> &#8211; Load, link and verify the resulting memory image.</dt>
<dt> <code>--expensive-combines</code> &#8211; Enable expensive instruction combines</dt>
<dt><code>--gpsize=</code>&lt;uint&gt; &#8211; Global Pointer Addressing Size.</dt>
<dd>The default size is 8.</dd>
<dt> <code>--hash-based-counter-split</code> &#8211; Rename counter variable of a comdat function based on cfg hash</dt>
<dt> <code>--import-all-index</code> &#8211; Import all external functions in index.</dt>
<dt> <code>--instcombine-code-sinking</code> &#8211; Enable code sinking</dt>
<dt> <code>--instcombine-guard-widening-window=</code>&lt;uint&gt; &#8211; How wide an instruction window to bypass looking for another guard</dt>
<dt> <code>--instcombine-max-iterations=</code>&lt;uint&gt; &#8211; Limit the maximum number of instruction combining iterations</dt>
<dt> <code>--instcombine-max-num-phis=</code>&lt;uint&gt; &#8211; Maximum number phis to handle in intptr/ptrint folding</dt>
<dt> <code>--instcombine-maxarray-size=</code>&lt;uint&gt; &#8211; Maximum array size considered when doing a combine</dt>
<dt> <code>--instrprof-atomic-counter-update-all</code> &#8211; Make all profile counter updates atomic (for testing only)</dt>
<dt> <code>--internalize-public-api-file=</code>&lt;filename&gt; &#8211; A file containing list of symbol names to preserve</dt>
<dt> <code>--internalize-public-api-list=</code>&lt;list&gt; &#8211; A list of symbol names to preserve</dt>
<dt> <code>--iterative-counter-promotion</code> &#8211; Allow counter promotion across the whole loop nest.</dt>
<dt> <code>--lto-embed-bitcode</code> &#8211; Embed LLVM bitcode in object files produced by LTO</dt>
<dt> <code>--lto-pass-remarks-filter=</code>&lt;regex&gt; &#8211; Only record optimization remarks from passes whose names match the given regular expression</dt>
<dt> <code>--lto-pass-remarks-format=</code>&lt;format&gt; &#8211; The format used for serializing remarks (default: YAML)</dt>
<dt> <code>--lto-pass-remarks-output=</code>&lt;filename&gt; &#8211; Output filename for pass remarks</dt>
<dt> <code>--matrix-propagate-shape</code> &#8211;</dt>
<dt> <code>--max-counter-promotions=</code>&lt;int&gt; &#8211; Max number of allowed counter promotions</dt>
<dt> <code>--max-counter-promotions-per-loop=</code>&lt;uint&gt; &#8211; Max number counter promotions per loop to avoid increasing register pressure too much</dt>
<dt> <code>--mcpu=</code>&lt;cpu-name&gt; &#8211; Target a specific cpu type (<code>-mcpu</code>=<i>help</i> for details)</dt>
<dt> <code>--memop-size-large=</code>&lt;uint&gt; &#8211; Set large value thresthold in memory intrinsic size profiling. Value of 0 disables the large value profiling.</dt>
<dt> <code>--memop-size-range=</code>&lt;string&gt; &#8211; Set the range of size in memory intrinsic calls to be profiled precisely, in a format of &lt;start_val&gt;:&lt;end_val&gt;</dt>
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
<dt> <code>--mips-compact-branches=</code>&lt;value&gt; &#8211; MIPS Specific: Compact branch policy.</dt>
<dt>=never</dt>
<dd> &#8211; Do not use compact branches if possible.</dd>
<dt>=optimal</dt>
<dd> &#8211; Use compact branches where appropiate (default).</dd>
<dt>=always</dt>
<dd> &#8211; Always use compact branches if possible.</dd>
<dt> <code>--mips16-constant-islands</code> &#8211; Enable mips16 constant islands.</dt>
<dt> <code>--mips16-hard-float</code> &#8211; Enable mips16 hard float.</dt>
<dt> <code>--mno-compound</code> &#8211; Disable looking for compound instructions for Hexagon</dt>
<dt> <code>--mno-fixup</code> &#8211; Disable fixing up resolved relocations for Hexagon</dt>
<dt> <code>--mno-ldc1-sdc1</code> &#8211; Expand double precision loads and stores to their single precision counterparts</dt>
<dt> <code>--mno-pairing</code> &#8211; Disable looking for duplex instructions for Hexagon</dt>
<dt> <code>--mwarn-missing-parenthesis</code> &#8211; Warn for missing parenthesis around predicate registers</dt>
<dt> <code>--mwarn-noncontigious-register</code> &#8211; Warn for register names that arent contigious</dt>
<dt> <code>--mwarn-sign-mismatch</code> &#8211; Warn for mismatching a signed and unsigned value</dt>
<dt> <code>--no-discriminators</code> &#8211; Disable generation of discriminator information.</dt>
<dt> <code>--nvptx-sched4reg</code> &#8211; NVPTX Specific: schedule for register pressue</dt>
<dt> <code>--poison-checking-function-local</code> &#8211; Check that returns are non-poison (for testing)</dt>
<dt> <code>--preallocate=</code>&lt;ulong&gt; &#8211; Allocate memory upfront rather than on-demand</dt>
<dt> <code>--r600-ir-structurize</code> &#8211; Use StructurizeCFG IR pass</dt>
<dt> <code>--rdf-dump</code> &#8211;</dt>
<dt> <code>--rdf-limit=</code>&lt;uint&gt; &#8211;</dt>
<dt> <code>--safepoint-ir-verifier-print-only</code> &#8211;</dt>
<dt> <code>--sample-profile-check-record-coverage=</code>&lt;N&gt; &#8211; Emit a warning if less than N% of records in the input profile are matched to the IR.</dt>
<dt> <code>--sample-profile-check-sample-coverage=</code>&lt;N&gt; &#8211; Emit a warning if less than N% of samples in the input profile are matched to the IR.</dt>
<dt> <code>--sample-profile-max-propagate-iterations=</code>&lt;uint&gt; &#8211; Maximum number of iterations to go through when propagating sample block/edge weights through the CFG.</dt>
<dt> <code>--show-times</code> &#8211; Show times for llvm-rtdyld phases</dt>
<dt><code>--speculative-counter-promotion-max-exiting=</code>&lt;uint&gt; &#8211; The max number of exiting blocks of a loop to allow</dt>
<dd>speculative counter promotion</dd>
<dt><code>--speculative-counter-promotion-to-loop</code> &#8211; When the option is false, if the target block is in a loop, the promotion will be disallowed unless the promoted counter</dt>
<dd> update can be further/iteratively promoted into an acyclic region.</dd>
<dt> <code>--summary-file=</code>&lt;string&gt; &#8211; The summary file to use for function importing.</dt>
<dt> <code>--threads=</code>&lt;int&gt; &#8211;</dt>
<dt> <code>--triple=</code>&lt;string&gt; &#8211; Target triple for disassembler</dt>
<dt> <code>--verify-region-info</code> &#8211; Verify region info (time consuming)</dt>
<dt> <code>--vp-counters-per-site=</code>&lt;number&gt; &#8211; The average number of profile counters allocated per value profiling site.</dt>
<dt> <code>--vp-static-alloc</code> &#8211; Do static counter allocation for value profiler</dt>
<dt> <code>--x86-align-branch=</code>&lt;(plus separated list of types)&gt; &#8211; Specify types of branches to align. The branches&#8217;s types are combination of jcc, fused, jmp, call, ret, indirect. jcc indicates conditional jumps, fused indicates fused conditional jumps, jmp indicates unconditional jumps, call indicates direct and indirect calls, ret indicates rets, indirect indicates indirect jumps.</dt>
<dt> <code>--x86-align-branch-boundary=</code>&lt;uint&gt; &#8211; Control how the assembler should align branches with NOP. If the boundary&#8217;s size is not 0, it should be a power of 2 and no less than 32. Branches will be aligned to prevent from being across or against the boundary of specified size. The default value 0 does not align branches.</dt>
<dt><code>--x86-branches-within-32B-boundaries</code> &#8211; Align selected instructions to mitigate negative performance impact of Intel&#8217;s micro code update for errata skx102.</dt>
<dd>May break assumptions about labels corresponding to particular instructions, and should be used with caution.</dd></dl>
<p> Generic Options:</p>
<dl>
<dt> <code>--help</code> &#8211; Display available options (<code>--help-hidden</code> for more)</dt>
<dt> <code>--help-list</code> &#8211; Display list of available options (<code>--help-list-hidden</code> for more)</dt>
<dt> <code>--version</code> &#8211; Display the version of this program </dt>
</dl>
