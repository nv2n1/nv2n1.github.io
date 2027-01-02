---
title: "ldc2(1)"
name: "ldc2"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldc2/"
description: "LDC2 – LLVM D Compiler"
---

<p>LDC2 – LLVM D Compiler</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: LDC - the LLVM D compiler</p>
<p>USAGE: ldc2 [options] files <b>--run</b> Runs the resulting program, passing the remaining arguments to it</p>
<p>OPTIONS:</p>
<p>General options:</p>
<p><b>-D</b> - Generate documentation</p>
<p><b>--Dd=</b>&lt;directory&gt; - Write documentation file to &lt;directory&gt;</p>
<p><b>--Df=</b>&lt;filename&gt; - Write documentation file to &lt;filename&gt;</p>
<p><b>-H</b> - Generate 'header' file</p>
<dl> 
<dt><b>--HC</b> - Write C++ 'header' equivalent to stdout</dt> 
<dd>Use <b>-HC</b>=<i>verbose</i> to add comments for ignored declarations (e.g. extern(D))</dd>
</dl>
<p><b>--HCd=</b>&lt;directory&gt; - Write C++ 'header' file to &lt;directory&gt;</p>
<p><b>--HCf=</b>&lt;filename&gt; - Write C++ 'header' file to &lt;filename&gt; instead of stdout</p>
<p><b>--Hd=</b>&lt;directory&gt; - Write 'header' file to &lt;directory&gt;</p>
<p><b>--Hf=</b>&lt;filename&gt; - Write 'header' file to &lt;filename&gt;</p>
<p><b>--Hkeep-all-bodies</b> - Keep all function bodies in .di files</p>
<p><b>-I</b> &lt;directory&gt; - Look for imports also in &lt;directory&gt;</p>
<p><b>-J</b> &lt;directory&gt; - Look for string imports also in &lt;directory&gt;</p>
<dl> 
 
<dd>Setting the optimization level:</dd>
</dl>
<p><b>-O</b> - Equivalent to <b>-O3</b></p>
<p><b>--O0</b> - No optimizations (default)</p>
<p><b>--O1</b> - Simple optimizations</p>
<p><b>--O2</b> - Good optimizations</p>
<p><b>--O3</b> - Aggressive optimizations</p>
<p><b>--O4</b> - Equivalent to <b>-O3</b></p>
<p><b>--O5</b> - Equivalent to <b>-O3</b></p>
<p><b>--Os</b> - Like <b>-O2</b> with extra optimizations for size</p>
<p><b>--Oz</b> - Like <b>-Os</b> but reduces code size further</p>
<p><b>-P</b> &lt;cppflag&gt; - Pass &lt;cppflag&gt; to C preprocessor</p>
<p><b>-X</b> - Generate JSON file</p>
<p><b>--Xf=</b>&lt;filename&gt; - Write JSON file to &lt;filename&gt;</p>
<p><b>--allinst</b> - Generate code for all template instantiations</p>
<p><b>--betterC</b> - Omit generating some runtime information and helper functions</p>
<p><b>--boundscheck=</b>&lt;value&gt; - Array bounds check</p>
<dl> 
<dt>=off</dt> 
<dd>- Disabled</dd> 
<dt>=safeonly</dt> 
<dd>- Enabled for @safe functions only</dd> 
<dt>=on</dt> 
<dd>- Enabled for all functions</dd>
</dl>
<p><b>-c</b> - Compile only, do not link</p>
<p><b>--cache=</b>&lt;cache dir&gt; - Enable compilation cache, using &lt;cache dir&gt; to store cache files</p>
<p><b>--cache-prune</b> - Enable cache pruning.</p>
<p><b>--cache-prune-expiration=</b>&lt;dur&gt; - Sets the pruning expiration time of cache files to &lt;dur&gt; seconds (default: 1 week). Implies <b>-cache-prune</b>.</p>
<p><b>--cache-prune-interval=</b>&lt;dur&gt; - Sets the cache pruning interval to &lt;dur&gt; seconds (default: 20 min). Set to 0 to force pruning. Implies <b>-cache-prune</b>.</p>
<p><b>--cache-prune-maxbytes=</b>&lt;size&gt; - Sets the maximum cache size to &lt;size&gt; bytes. Implies <b>-cache-prune</b>.</p>
<p><b>--cache-prune-maxpercentage=</b>&lt;perc&gt; - Sets the cache size limit to &lt;perc&gt; percent of the available space (default: 75%). Implies <b>-cache-prune</b>.</p>
<p><b>--cache-retrieval=</b>&lt;value&gt; - Set the cache retrieval mechanism (default: copy).</p>
<dl> 
<dt>=copy</dt> 
<dd>- Make a copy of the cache file</dd> 
<dt>=hardlink</dt> 
<dd>- Create a hard link to the cache file (recommended)</dd> 
<dt>=link</dt> 
<dd>- Equal to 'hardlink' on Windows, but 'symlink' on Unix and OS X</dd> 
<dt>=symlink</dt> 
<dd>- Create a symbolic link to the cache file</dd>
</dl>
<p><b>--checkaction=</b>&lt;value&gt; - Action to take when an assert/boundscheck/final-switch fails</p>
<dl> 
<dt>=D</dt> 
<dd>- Usual D behavior of throwing an AssertError</dd> 
<dt>=C</dt> 
<dd>- Call the C runtime library assert failure function</dd> 
<dt>=halt</dt> 
<dd>- Halt the program execution (very lightweight)</dd> 
<dt>=context</dt> 
<dd>- Use D assert with context information (when available)</dd>
</dl>
<p><b>--conf=</b>&lt;filename&gt; - Use configuration file &lt;filename&gt;</p>
<dl> 
<dt><b>--cov</b> - Compile-in code coverage analysis and .lst file generation</dt> 
<dd>Use <b>-cov=</b>&lt;n&gt; for n% minimum required coverage Use <b>-cov</b>=<i>ctfe</i> to include code executed during CTFE</dd>
</dl>
<p><b>--cov-increment=</b>&lt;value&gt; - Set the type of coverage line count increment instruction</p>
<dl> 
<dt>=default</dt> 
<dd>- Use the default (atomic)</dd> 
<dt>=atomic</dt> 
<dd>- Atomic increment</dd> 
<dt>=non-atomic</dt> 
<dd>- Non-atomic increment (not thread safe)</dd> 
<dt>=boolean</dt> 
<dd>- Don't read, just set counter to 1</dd>
</dl>
<p><b>--cs-profile-generate</b> - Perform context sensitive PGO instrumentation</p>
<p><b>--cs-profile-path=</b>&lt;string&gt; - Context sensitive profile file path</p>
<p><b>--d-debug[=</b>&lt;level/idents&gt;] - Compile in debug code &gt;= &lt;level&gt; or identified by &lt;idents&gt;</p>
<p><b>--d-version=</b>&lt;level/idents&gt; - Compile in version code &gt;= &lt;level&gt; or identified by &lt;idents&gt;</p>
<dl> 
 
<dd>Allow deprecated language features and symbols:</dd>
</dl>
<p><b>-d</b> - Silently allow deprecated features and symbols</p>
<p><b>--dw</b> - Issue a message when deprecated features or symbols are used (default)</p>
<p><b>--de</b> - Issue an error when deprecated features or symbols are used (halt compilation)</p>
<p><b>--deps[=</b>&lt;filename&gt;] - Write module dependencies to &lt;filename&gt; (only imports). '-deps' alone prints module dependencies (imports/file/version/debug/lib)</p>
<p><b>--enable-asserts=</b>&lt;value&gt; - (*) Enable assertions</p>
<p><b>--enable-color=</b>&lt;value&gt; - (*) Force colored console output</p>
<p><b>--enable-contracts=</b>&lt;value&gt; - (*) Enable function pre- and post-conditions</p>
<p><b>--disable-d-passes</b> - Disable all D-specific passes</p>
<p><b>--disable-gc2stack</b> - Disable promotion of GC allocations to stack memory</p>
<p><b>--enable-inlining=</b>&lt;value&gt; - (*) Enable function inlining (default in <b>-O2</b> and higher)</p>
<p><b>--enable-invariants=</b>&lt;value&gt; - (*) Enable invariants</p>
<p><b>--disable-loop-unrolling</b> - Disable loop unrolling in all relevant passes</p>
<p><b>--disable-loop-vectorization</b> - Disable the loop vectorization pass</p>
<p><b>--enable-preconditions=</b>&lt;value&gt; - (*) Enable function preconditions</p>
<p><b>--disable-red-zone</b> - Do not emit code that uses the red zone.</p>
<p><b>--disable-simplify-drtcalls</b> - Disable simplification of druntime calls</p>
<p><b>--disable-simplify-libcalls</b> - Disable simplification of well-known C runtime calls</p>
<p><b>--dllimport=</b>&lt;value&gt; - Windows only: which extern(D) global variables to dllimport implicitly if not defined in a root module</p>
<dl> 
<dt>=none</dt> 
<dd>- None (default with <b>-link-defaultlib-shared</b>=<i>false</i>)</dd> 
<dt>=externalOnly</dt> 
<dd>- Only symbols from modules imported from an <b>-extI</b> import root</dd> 
<dt>=defaultLibsOnly</dt> 
<dd>- Only druntime/Phobos symbols and symbols from modules imported from an <b>-extI</b> import root (default with <b>-link-defaultlib-shared</b> and <b>-fvisibility</b>=<i>hidden</i>)</dd> 
<dt>=all</dt> 
<dd>- All (default with <b>-link-defaultlib-shared</b> and <b>-fvisibility</b>=<i>public</i>)</dd>
</dl>
<p><b>--dwarf-version=</b>&lt;int&gt; - Dwarf version</p>
<p><b>--edition=</b>&lt;NNNN[filename]&gt; - Set language edition to edition year NNNN, optionally only applying to filename</p>
<p><b>--enable-postconditions=</b>&lt;value&gt; - (*) Enable function postconditions</p>
<p><b>--enable-switch-errors=</b>&lt;value&gt; - (*) Enable runtime errors for unhandled switch cases</p>
<p><b>--extI=</b>&lt;directory&gt; - Look also in &lt;directory&gt; for imports that are external to the currently compiling binary. This affects the <b>-dllimport</b> behavior for data symbols from these binary-external modules.</p>
<p><b>--extern-std=</b>&lt;value&gt; - C++ standard for name mangling compatibility</p>
<dl> 
<dt>=c++98</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `199711`</dd> 
<dt>=c++11</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `201103` (default)</dd> 
<dt>=c++14</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `201402`</dd> 
<dt>=c++17</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `201703`</dd> 
<dt>=c++20</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `202002`</dd> 
<dt>=c++23</dt> 
<dd>- Sets `__traits(getTargetInfo, &quot;cppStd&quot;)` to `202302`</dd>
</dl>
<p><b>--fcf-protection</b> - Instrument control-flow architecture protection</p>
<p><b>--fcf-protection=</b>&lt;value&gt; - Instrument control-flow architecture protection</p>
<dl> 
 
<dd>=none =branch =return =full</dd>
</dl>
<p><b>--fdebug-prefix-map=</b>&lt;&lt;old&gt;=&lt;new&gt;&gt; - Prefix map for filenames in DWARF debuginfo</p>
<p><b>--fdmd-trace-functions</b> - DMD-style runtime performance profiling of generated code</p>
<p><b>--ffast-math</b> - Set @fastmath for all functions.</p>
<p><b>--ffat-lto-objects</b> - Include both IR and object code in object file output; only effective when compiling with <b>-flto</b>.</p>
<p><b>--finstrument-functions</b> - Instrument function entry and exit with GCC-compatible profiling calls</p>
<p><b>--float-abi=</b>&lt;value&gt; - ABI/operations to use for floating-point types:</p>
<dl> 
<dt>=default</dt> 
<dd>- Target default floating-point ABI</dd> 
<dt>=soft</dt> 
<dd>- Software floating-point ABI and operations</dd> 
<dt>=softfp</dt> 
<dd>- Soft-float ABI, but hardware floating-point instructions</dd> 
<dt>=hard</dt> 
<dd>- Hardware floating-point ABI and instructions</dd>
</dl>
<p><b>--flto=</b>&lt;value&gt; - Set LTO mode, requires linker support</p>
<dl> 
<dt>=full</dt> 
<dd>- Merges all input into a single module</dd> 
<dt>=thin</dt> 
<dd>- Parallel importing and codegen (faster than 'full')</dd>
</dl>
<p><b>--flto-binary=</b>&lt;file&gt; - Set the linker LTO plugin library file (e.g. LLVMgold.so (Unixes) or libLTO.dylib (Darwin))</p>
<p><b>--fno-delete-null-pointer-checks</b> - Treat null pointer dereference as defined behavior when optimizing (instead of _un_defined behavior). This prevents the optimizer from assuming that any dereferenced pointer must not have been null and optimize away the branches accordingly.</p>
<p><b>--fno-discard-value-names</b> - Do not discard value names in LLVM IR</p>
<p><b>--fno-exceptions</b> - Disable generation of exception stack unwinding code, assuming no Exceptions will be thrown</p>
<p><b>--fno-moduleinfo</b> - Disable generation of ModuleInfos</p>
<p><b>--fno-plt</b> - Do not use the PLT to make function calls</p>
<p><b>--fno-rtti</b> - Disable generation of TypeInfos</p>
<p><b>--fp-contract=</b>&lt;value&gt; - Enable aggressive formation of fused FP ops</p>
<dl> 
<dt>=fast</dt> 
<dd>- Fuse FP ops whenever profitable</dd> 
<dt>=on</dt> 
<dd>- Only fuse 'blessed' FP ops.</dd> 
<dt>=off</dt> 
<dd>- Only fuse FP ops when the result won't be affected.</dd>
</dl>
<p><b>--fprofile-generate[=</b>&lt;filename&gt;] - Generate instrumented code to collect a runtime profile into default.profraw (overriden by '=&lt;filename&gt;' or LLVM_PROFILE_FILE env var)</p>
<p><b>--fprofile-instr-generate[=</b>&lt;filename&gt;] - Generate instrumented code to collect a runtime profile into default.profraw (overriden by '=&lt;filename&gt;' or LLVM_PROFILE_FILE env var)</p>
<p><b>--fprofile-instr-use=</b>&lt;filename&gt; - Use instrumentation data for profile-guided optimization</p>
<p><b>--fprofile-sample-use=</b>&lt;filename&gt; - Use instrumentation data for sample-based profile guided optimizations</p>
<p><b>--fprofile-use=</b>&lt;filename&gt; - Use instrumentation data for profile-guided optimization</p>
<p><b>--frame-pointer=</b>&lt;value&gt; - Specify frame pointer elimination optimization</p>
<dl> 
<dt>=all</dt> 
<dd>- Disable frame pointer elimination</dd> 
<dt>=non-leaf</dt> 
<dd>- Disable frame pointer elimination for non-leaf frame</dd> 
<dt>=reserved</dt> 
<dd>- Enable frame pointer elimination, but reserve the frame pointer register</dd> 
<dt>=none</dt> 
<dd>- Enable frame pointer elimination</dd>
</dl>
<p><b>--fsanitize=</b>&lt;checks&gt; - Turn on runtime checks for various forms of undefined or suspicious behavior.</p>
<p><b>--fsanitize-address-use-after-return=</b>&lt;value&gt; - Select the mode of detecting stack use-after-return (UAR) in AddressSanitizer: never | runtime (default) | always</p>
<dl> 
<dt>=never</dt> 
<dd>- Completely disables detection of UAR errors (reduces code size).</dd> 
<dt>=runtime</dt> 
<dd>- Adds the code for detection, but it can be disabled via the runtime environment (ASAN_OPTIONS=detect_stack_use_after_return=0). Requires druntime support.</dd> 
<dt>=always</dt> 
<dd>- Enables detection of UAR errors in all cases. (reduces code size, but not as much as never). Requires druntime support.</dd>
</dl>
<p><b>--fsanitize-blacklist=</b>&lt;file&gt; - Add &lt;file&gt; to the blacklist files for the sanitizers.</p>
<p><b>--fsanitize-coverage=</b>&lt;type&gt; - Specify the type of coverage instrumentation for <b>-fsanitize</b></p>
<p><b>--fsanitize-memory-track-origins=</b>&lt;int&gt; - Enable origins tracking in MemorySanitizer (0=disabled, default)</p>
<p><b>--fsanitize-recover=</b>&lt;name&gt; - Enable recovery for specified sanitizers ('all' = enable for all supported sanitizers).</p>
<p><b>--fsave-optimization-record[=</b>&lt;filename&gt;] - Generate a YAML optimization record file of optimizations performed by LLVM</p>
<p><b>--fsplit-stack</b> - Use segmented stack (see Clang documentation)</p>
<p><b>--fthread-model=</b>&lt;value&gt; - Thread model</p>
<dl> 
<dt>=global-dynamic</dt> 
<dd>- Global dynamic TLS model (default)</dd> 
<dt>=local-dynamic</dt> 
<dd>- Local dynamic TLS model</dd> 
<dt>=initial-exec</dt> 
<dd>- Initial exec TLS model</dd> 
<dt>=local-exec</dt> 
<dd>- Local exec TLS model</dd>
</dl>
<p><b>--ftime-trace</b> - Turn on time profiler. Generates JSON file based on the output filename (also see <b>--ftime-trace-file</b>).</p>
<p><b>--ftime-trace-file=</b>&lt;filename&gt; - Specify time trace file destination</p>
<p><b>--ftime-trace-granularity=</b>&lt;uint&gt; - Minimum time granularity (in microseconds) traced by time profiler</p>
<p><b>--fvisibility=</b>&lt;value&gt; - Default visibility of symbols</p>
<dl> 
<dt>=default</dt> 
<dd>- Hidden for Windows targets without <b>-shared</b>, otherwise public</dd> 
<dt>=hidden</dt> 
<dd>- Only export symbols marked with 'export'</dd> 
<dt>=public</dt> 
<dd>- Export all symbols</dd>
</dl>
<p><b>--fwarn-stack-size=</b>&lt;threshold&gt; - Warn for stack size bigger than the given number</p>
<p><b>--fxray-instruction-threshold=</b>&lt;value&gt; - Sets the minimum function size to instrument with XRay</p>
<p><b>--fxray-instrument</b> - Generate XRay instrumentation sleds on function entry and exit</p>
<p><b>--gdwarf</b> - Emit DWARF debuginfo (instead of CodeView) for MSVC targets</p>
<dl> 
 
<dd>Generating debug information:</dd>
</dl>
<p><b>-g</b> - Add symbolic debug info</p>
<p><b>--gc</b> - Add symbolic debug info, optimize for non D debuggers</p>
<p><b>--gline-tables-only</b> - Add line tables only</p>
<p><b>--hash-threshold=</b>&lt;uint&gt; - Hash symbol names longer than this threshold (experimental)</p>
<p><b>-i[=</b>&lt;pattern&gt;] - Include imported modules in the compilation</p>
<p><b>--identifiers=</b>&lt;value&gt; - Specify the non-ASCII tables for D identifiers</p>
<dl> 
<dt>=c99</dt> 
<dd>- C99</dd> 
<dt>=c11</dt> 
<dd>- C11</dd> 
<dt>=UAX31</dt> 
<dd>- UAX31</dd> 
<dt>=all</dt> 
<dd>- All, the least restrictive set, which comes with all others (default)</dd>
</dl>
<p><b>--identifiers-importc=</b>&lt;value&gt; - Specify the non-ASCII tables for ImportC identifiers</p>
<dl> 
<dt>=c99</dt> 
<dd>- C99</dd> 
<dt>=c11</dt> 
<dd>- C11 (default)</dd> 
<dt>=UAX31</dt> 
<dd>- UAX31</dd> 
<dt>=all</dt> 
<dd>- All, the least restrictive set, which comes with all others</dd>
</dl>
<p><b>--ignore</b> - Ignore unsupported pragmas (default)</p>
<p><b>--lib</b> - Create static library</p>
<p><b>--linkonce-templates</b> - Use discardable linkonce_odr linkage for template symbols and lazily &amp; recursively define all referenced instantiated symbols in each object file</p>
<p><b>--linkonce-templates-aggressive</b> - Experimental, more aggressive variant</p>
<p><b>--lowmem</b> - Enable the garbage collector for the LDC front-end. This reduces the compiler memory requirements but increases compile times.</p>
<p><b>--lto-aix-system-assembler=</b>&lt;path&gt; - Path to a system assembler, picked up on AIX only</p>
<p><b>--lto-pass-remarks-filter=</b>&lt;regex&gt; - Only record optimization remarks from passes whose names match the given regular expression</p>
<p><b>--lto-pass-remarks-format=</b>&lt;format&gt; - The format used for serializing remarks (default: YAML)</p>
<p><b>--lto-pass-remarks-output=</b>&lt;filename&gt; - Output filename for pass remarks</p>
<p><b>--m32</b> - 32 bit target</p>
<p><b>--m64</b> - 64 bit target</p>
<p><b>--mabi=</b>&lt;string&gt; - The name of the ABI to be targeted from the backend</p>
<p><b>--main</b> - Add default main() if not present already (e.g. for unittesting)</p>
<p><b>--makedeps[=</b>&lt;filename&gt;] - Write module dependencies in Makefile compatible format to &lt;filename&gt;/stdout (only imports)</p>
<p><b>--march=</b>&lt;string&gt; - Architecture to generate code for (see <b>--version</b>)</p>
<p><b>--mattr=</b>&lt;a1,+a2,-a3,...&gt; - Target specific attributes (<b>-mattr</b>=<i>help</i> for details)</p>
<p><b>--mcpu=</b>&lt;cpu-name&gt; - Target a specific cpu type (<b>-mcpu</b>=<i>help</i> for details)</p>
<p><b>--mdcompute-file-prefix=</b>&lt;prefix&gt; - Prefix to prepend to the generated kernel files.</p>
<p><b>--mdcompute-targets=</b>&lt;targets&gt; - Generates code for the specified DCompute target list. Use 'ocl-xy0' for OpenCL x.y, and 'cuda-xy0' for CUDA CC x.y</p>
<p><b>--mixin=</b>&lt;filename&gt; - Expand and save mixins to &lt;filename&gt;</p>
<p><b>--mtriple=</b>&lt;string&gt; - Override target triple</p>
<p><b>--mv=</b>&lt;&lt;package.module&gt;=&lt;filespec&gt;&gt; - Use &lt;filespec&gt; as source file for &lt;package.module&gt;</p>
<p><b>--noasm</b> - Disallow use of inline assembler</p>
<p><b>--nogc</b> - Do not allow code that generates implicit garbage collector calls</p>
<p><b>--o-</b> - Do not write object file</p>
<p><b>--od=</b>&lt;directory&gt; - Write object files to &lt;directory&gt;</p>
<p><b>--of=</b>&lt;filename&gt; - Use &lt;filename&gt; as output file name</p>
<p><b>--op</b> - Preserve source path for output files</p>
<p><b>--oq</b> - Write object files with fully qualified names</p>
<p><b>--output-bc</b> - Write LLVM bitcode</p>
<p><b>--output-ll</b> - Write LLVM IR</p>
<p><b>--output-mlir</b> - Write MLIR</p>
<p><b>--output-o</b> - Write native object</p>
<p><b>--output-s</b> - Write native assembly</p>
<p><b>--plugin=</b>&lt;dynamic_library.so,lib2.so&gt; - Pass plugins to load.</p>
<p><b>--preview=</b>&lt;name&gt; - Enable an upcoming language change identified by &lt;name&gt;, use ? for list</p>
<p><b>--release</b> - Compile release version, defaulting to disabled asserts/contracts/invariants, and bounds checks in @safe functions only</p>
<p><b>--relocation-model=</b>&lt;value&gt; - Choose relocation model</p>
<dl> 
<dt>=static</dt> 
<dd>- Non-relocatable code</dd> 
<dt>=pic</dt> 
<dd>- Fully relocatable, position independent code</dd> 
<dt>=dynamic-no-pic</dt> 
<dd>- Relocatable external references, non-relocatable code</dd> 
<dt>=ropi</dt> 
<dd>- Code and read-only data relocatable, accessed PC-relative</dd> 
<dt>=rwpi</dt> 
<dd>- Read-write data relocatable, accessed relative to static base</dd> 
<dt>=ropi-rwpi</dt> 
<dd>- Combination of ropi and rwpi</dd>
</dl>
<p><b>--revert=</b>&lt;name&gt; - Revert language change identified by &lt;name&gt;, use ? for list</p>
<p><b>--run</b> &lt;string&gt;... - Runs the resulting program, passing the remaining arguments to it</p>
<p><b>--shared</b> - Create shared library (DLL)</p>
<p><b>--singleobj</b> - Create only a single output object file</p>
<p><b>--template-depth=</b>&lt;uint&gt; - Set maximum number of nested template instantiations</p>
<p><b>--threads=</b>&lt;int&gt; -</p>
<p><b>--transition=</b>&lt;name&gt; - Help with language change identified by &lt;name&gt;, use ? for list</p>
<p><b>--unittest</b> - Compile in unit tests</p>
<p><b>--use-undef</b> - Use undef when generating programs.</p>
<p><b>-v</b> - Verbose</p>
<p><b>--v-cg</b> - Verbose codegen</p>
<p><b>--vcolumns</b> - Print character (column) numbers in diagnostics</p>
<p><b>--verror-style=</b>&lt;value&gt; - Set the style for file/line number annotations on compiler messages</p>
<dl> 
<dt>=digitalmars</dt> 
<dd>- 'file(line[,column]): message' (default)</dd> 
<dt>=gnu</dt> 
<dd>- 'file:line[:column]: message', conforming to the GNU standard used by gcc and clang</dd> 
<dt>=sarif</dt> 
<dd>- Generate JSON output conforming to the SARIF (Static Analysis Results Interchange Format) standard, useful for integration with tools like GitHub and other SARIF readers</dd>
</dl>
<p><b>--verror-supplements=</b>&lt;uint&gt; - Limit the number of supplemental messages for each error (0 means unlimited)</p>
<p><b>--verrors=</b>&lt;uint&gt; - Limit the number of error/deprecation messages (0 means unlimited)</p>
<p><b>--verrors-context</b> - Show error messages with the context of the erroring source line (including caret)</p>
<p><b>--verrors-spec</b> - Show errors from speculative compiles such as __traits(compiles,...)</p>
<p><b>--vgc</b> - List all gc allocations including hidden ones</p>
<dl> 
<dt><b>--vtemplates</b> - List statistics on template instantiations</dt> 
<dd>Use <b>-vtemplates</b>=<i>list-instances</i> to additionally show all instantiation contexts for each template</dd>
</dl>
<p><b>--vv</b> - Print front-end/glue code debug log</p>
<dl> 
 
<dd>Warnings:</dd>
</dl>
<p><b>-w</b> - Enable warnings as errors (compilation will halt)</p>
<p><b>--wi</b> - Enable warnings as messages (compilation will continue)</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>Linking options:</p>
<p><b>-L</b> &lt;linkerflag&gt; - Pass &lt;linkerflag&gt; to the linker</p>
<p><b>--Xcc=</b>&lt;ccflag&gt; - Pass &lt;ccflag&gt; to GCC/Clang for linking/preprocessing</p>
<p><b>--defaultlib=</b>&lt;lib1,lib2,...&gt; - Default libraries to link with (overrides previous)</p>
<p><b>--disable-linker-strip-dead</b> - Do not try to remove unused symbols during linking</p>
<p><b>--gcc=</b>&lt;gcc|clang|...&gt; - C compiler to use for linking (and external assembling). Defaults to the CC environment variable if set, otherwise to `cc`.</p>
<p><b>--link-defaultlib-debug</b> - Link with debug versions of default libraries</p>
<p><b>--link-defaultlib-shared</b> - Link with shared versions of default libraries. Defaults to true when generating a shared library (<b>-shared</b>).</p>
<p><b>--linker=</b>&lt;lld-link|lld|gold|bfd|...&gt; - Set the linker to use. When explicitly set to '' (nothing), prevents LDC from passing `-fuse-ld` to `cc`.</p>
<p><b>--mscrtlib=</b>&lt;libcmt[d]|msvcrt[d]&gt; - MS C runtime library to link with</p>
<p><b>--platformlib=</b>&lt;lib1,lib2,...&gt; - Platform libraries to link with (overrides previous)</p>
<p><b>--static</b> - Create a statically linked binary, including all system dependencies</p>
<p>Polly Options: Configure the polly loop optimizer</p>
<p><b>--polly</b> - Enable the polly optimizer (with <b>-O1</b>, <b>-O2</b> or <b>-O3</b>)</p>
<p><b>--polly-2nd-level-tiling</b> - Enable a 2nd level loop of loop tiling</p>
<p><b>--polly-ast-print-accesses</b> - Print memory access functions</p>
<p><b>--polly-context=</b>&lt;isl parameter set&gt; - Provide additional constraints on the context parameters</p>
<p><b>--polly-dce-precise-steps=</b>&lt;int&gt; - The number of precise steps between two approximating iterations. (A value of <b>-1</b> schedules another approximation stage before the actual dead code elimination.</p>
<p><b>--polly-delicm-max-ops=</b>&lt;int&gt; - Maximum number of isl operations to invest for lifetime analysis; 0=no limit</p>
<p><b>--polly-detect-full-functions</b> - Allow the detection of full functions</p>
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
<p><b>-d-debug</b> can also be specified without options, in which case it enables all debug checks (i.e. asserts, boundschecks, contracts and invariants) as well as acting as <b>-d-debug</b>=<i>1</i>.</p>
<p>Boolean options can take an optional value, e.g., <b>-link-defaultlib-shared=</b>&lt;true,false&gt;. Boolean options marked with (*) also have a <b>-disable-FOO</b> variant with inverted meaning.</p>
<dl> 
 
<dd>based on DMD v2.112.1 and LLVM 19.1.7 built with LDC - the LLVM D compiler (1.42.0) Default target: x86_64-pc-linux-gnu Host CPU: skylake https://dlang.org - https://wiki.dlang.org/LDC</dd> 
 
<dd>Registered Targets:</dd>
</dl>
<dl> 
<dt>aarch64</dt> 
<dd>- AArch64 (little endian)</dd> 
<dt>aarch64_32</dt> 
<dd>- AArch64 (little endian ILP32)</dd> 
<dt>aarch64_be</dt> 
<dd>- AArch64 (big endian)</dd> 
<dt>amdgcn</dt> 
<dd>- AMD GCN GPUs</dd> 
<dt>arm</dt> 
<dd>- ARM</dd> 
<dt>arm64</dt> 
<dd>- ARM64 (little endian)</dd> 
<dt>arm64_32</dt> 
<dd>- ARM64 (little endian ILP32)</dd> 
<dt>armeb</dt> 
<dd>- ARM (big endian)</dd> 
<dt>avr</dt> 
<dd>- Atmel AVR Microcontroller</dd> 
<dt>bpf</dt> 
<dd>- BPF (host endian)</dd> 
<dt>bpfeb</dt> 
<dd>- BPF (big endian)</dd> 
<dt>bpfel</dt> 
<dd>- BPF (little endian)</dd> 
<dt>hexagon</dt> 
<dd>- Hexagon</dd> 
<dt>lanai</dt> 
<dd>- Lanai</dd>
<dd>loongarch32 - 32-bit LoongArch loongarch64 - 64-bit LoongArch m68k - Motorola 68000 family mips - MIPS (32-bit big endian) mips64 - MIPS (64-bit big endian) mips64el - MIPS (64-bit little endian) mipsel - MIPS (32-bit little endian) msp430 - MSP430 [experimental] nvptx - NVIDIA PTX 32-bit nvptx64 - NVIDIA PTX 64-bit ppc32 - PowerPC 32 ppc32le - PowerPC 32 LE ppc64 - PowerPC 64 ppc64le - PowerPC 64 LE r600 - AMD GPUs HD2XXX-HD6XXX riscv32 - 32-bit RISC-V riscv64 - 64-bit RISC-V sparc - Sparc sparcel - Sparc LE sparcv9 - Sparc V9 systemz - SystemZ thumb - Thumb thumbeb - Thumb (big endian) ve - VE wasm32 - WebAssembly 32-bit wasm64 - WebAssembly 64-bit x86 - 32-bit X86: Pentium-Pro and above x86-64 - 64-bit X86: EM64T and AMD64 xcore - XCore xtensa - Xtensa 32</dd></dl>
