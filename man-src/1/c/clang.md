---

title: "clang(1)"
name: "clang"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clang/"
description: "clang – the Clang C, C++, and Objective-C compiler"
---

<p>clang – the Clang C, C++, and Objective-C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>clang [options] filename …</code></pre><h2>DESCRIPTION</h2>
<p><b>clang</b> is a C, C++, and Objective-C compiler which encompasses preprocessing, parsing, optimization, code generation, assembly, and linking. Depending on which high-level mode setting is passed, Clang will stop before doing a full link. While Clang is highly integrated, it is important to understand the stages of compilation, to understand how to invoke it. These stages are:</p> <dl> 
<dt><b>Driver</b></dt> 
<dd>The clang executable is actually a small driver which controls the overall execution of other tools such as the compiler, assembler and linker. Typically you do not need to interact with the driver, but you transparently use it to run the other tools.</dd> 
<dt><b>Preprocessing</b></dt> 
<dd>This stage handles tokenization of the input source file, macro expansion, #include expansion and handling of other preprocessor directives. The output of this stage is typically called a “.i” (for C), “.ii” (for C++), “.mi” (for Objective-C), or “.mii” (for Objective-C++) file.</dd> 
<dt><b>Parsing and Semantic Analysis</b></dt> 
<dd>This stage parses the input file, translating preprocessor tokens into a parse tree. Once in the form of a parse tree, it applies semantic analysis to compute types for expressions as well and determine whether the code is well formed. This stage is responsible for generating most of the compiler warnings as well as parse errors. The output of this stage is an “Abstract Syntax Tree” (AST).</dd> 
<dt><b>Code Generation and Optimization</b></dt> 
<dd>This stage translates an AST into low-level intermediate code (known as “LLVM IR”) and ultimately to machine code. This phase is responsible for optimizing the generated code and handling target-specific code generation. The output of this stage is typically called a “.s” file or “assembly” file. <p>Clang also supports the use of an integrated assembler, in which the code generator produces object files directly. This avoids the overhead of generating the “.s” file and of calling the target assembler.</p> </dd> 
<dt><b>Assembler</b></dt> 
<dd>This stage runs the target assembler to translate the output of the compiler into a target object file. The output of this stage is typically called a “.o” file or “object” file.</dd> 
<dt><b>Linker</b></dt> 
<dd>This stage runs the target linker to merge multiple object files into an executable or dynamic library. The output of this stage is typically called an “a.out”, “.dylib” or “.so” file.</dd>
</dl><p><b>Clang Static Analyzer</b></p>
<p>The Clang Static Analyzer is a tool that scans source code to try to find bugs through code analysis. This tool uses many parts of Clang and is built into the same driver. Please see &lt;&lt;https://clang-analyzer.llvm.org&gt;&gt; for more details on how to use the static analyzer.</p> <h2>OPTIONS</h2> <h3>Stage Selection Options</h3> <dl> 
<dt><b>-E</b></dt> 
<dd>Run the preprocessor stage.</dd>
</dl><dl> 
<dt><b>-fsyntax-only</b></dt> 
<dd>Run the preprocessor, parser and semantic analysis stages.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Run the previous stages as well as LLVM generation and optimization stages and target-specific code generation, producing an assembly file.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Run all of the above, plus the assembler, generating a target “.o” object file.</dd>
</dl><dl> 
<dt><b>no stage selection option</b></dt> 
<dd>If no stage selection option is specified, all stages above are run, and the linker is run to combine the results into an executable or shared library.</dd>
</dl><h3>Language Selection and Mode Options</h3> <dl> 
<dt><b>-x &lt;language&gt;</b></dt> 
<dd>Treat subsequent input files as having type language.</dd>
</dl><dl> 
<dt><b>-std=&lt;standard&gt;</b></dt> 
<dd>Specify the language standard to compile for. <p>Supported values for the C language are:</p> </dd>
</dl> <pre><b>c89</b>
<b>c90</b>
<b>iso9899:1990</b></pre>
 <p>ISO C 1990</p><pre><b>iso9899:199409</b></pre>
 <p>ISO C 1990 with amendment 1</p><pre><b>gnu89</b>
<b>gnu90</b></pre>
 <p>ISO C 1990 with GNU extensions</p><pre><b>c99</b>
<b>iso9899:1999</b></pre>
 <p>ISO C 1999</p><pre><b>gnu99</b></pre>
 <p>ISO C 1999 with GNU extensions</p><pre><b>c11</b>
<b>iso9899:2011</b></pre>
 <p>ISO C 2011</p><pre><b>gnu11</b></pre>
 <p>ISO C 2011 with GNU extensions</p><pre><b>c17</b>
<b>iso9899:2017</b></pre>
 <p>ISO C 2017</p><pre><b>gnu17</b></pre>
 <p>ISO C 2017 with GNU extensions</p><pre><b>c23</b>
<b>iso9899:2024</b></pre>
 <p>ISO C 2023</p><pre><b>gnu23</b></pre>
 <p>ISO C 2023 with GNU extensions</p><pre><b>c2y</b></pre>
 <p>ISO C 202y</p><pre><b>gnu2y</b></pre>
 <p>ISO C 202y with GNU extensions</p><p>The default C language standard is <b>gnu17</b>, except on PS4, where it is <b>gnu99</b>.</p>
<p>Supported values for the C++ language are:</p> <pre><b>c++98</b>
<b>c++03</b></pre>
 <p>ISO C++ 1998 with amendments</p><pre><b>gnu++98</b>
<b>gnu++03</b></pre>
 <p>ISO C++ 1998 with amendments and GNU extensions</p><pre><b>c++11</b></pre>
 <p>ISO C++ 2011 with amendments</p><pre><b>gnu++11</b></pre>
 <p>ISO C++ 2011 with amendments and GNU extensions</p><pre><b>c++14</b></pre>
 <p>ISO C++ 2014 with amendments</p><pre><b>gnu++14</b></pre>
 <p>ISO C++ 2014 with amendments and GNU extensions</p><pre><b>c++17</b></pre>
 <p>ISO C++ 2017 with amendments</p><pre><b>gnu++17</b></pre>
 <p>ISO C++ 2017 with amendments and GNU extensions</p><pre><b>c++20</b></pre>
 <p>ISO C++ 2020 with amendments</p><pre><b>gnu++20</b></pre>
 <p>ISO C++ 2020 with amendments and GNU extensions</p><pre><b>c++23</b></pre>
 <p>ISO C++ 2023 with amendments</p><pre><b>gnu++23</b></pre>
 <p>ISO C++ 2023 with amendments and GNU extensions</p><pre><b>c++2c</b></pre>
 <p>Working draft for C++2c</p><pre><b>gnu++2c</b></pre>
 <p>Working draft for C++2c with GNU extensions</p><p>The default C++ language standard is <b>gnu++17</b>.</p>
<p>Supported values for the OpenCL language are:</p> <pre><b>cl1.0</b></pre>
 <p>OpenCL 1.0</p><pre><b>cl1.1</b></pre>
 <p>OpenCL 1.1</p><pre><b>cl1.2</b></pre>
 <p>OpenCL 1.2</p><pre><b>cl2.0</b></pre>
 <p>OpenCL 2.0</p><p>The default OpenCL language standard is <b>cl1.0</b>.</p>
<p>Supported values for the CUDA language are:</p> <pre><b>cuda</b></pre>
 <p>NVIDIA CUDA(tm)</p><dl> 
<dt><b>-stdlib=&lt;library&gt;</b></dt> 
<dd>Specify the C++ standard library to use; supported options are libstdc++ and libc++. If not specified, platform default will be used.</dd>
</dl><dl> 
<dt><b>-rtlib=&lt;library&gt;</b></dt> 
<dd>Specify the compiler runtime library to use; supported options are libgcc and compiler-rt. If not specified, platform default will be used.</dd>
</dl><dl> 
<dt><b>-ansi</b></dt> 
<dd>Same as -std=c89.</dd>
</dl><dl> 
<dt><b>-ObjC, -ObjC++</b></dt> 
<dd>Treat source input files as Objective-C and Object-C++ inputs respectively.</dd>
</dl><dl> 
<dt><b>-trigraphs</b></dt> 
<dd>Enable trigraphs.</dd>
</dl><dl> 
<dt><b>-ffreestanding</b></dt> 
<dd>Indicate that the file should be compiled for a freestanding, not a hosted, environment. Note that a freestanding build still requires linking against a C Standard Library which supports the freestanding interfaces for the specified language mode and target environment. This includes functions like <i>memcpy</i>, <i>memmove</i>, and <i>memset</i>.</dd>
</dl><dl> 
<dt><b>-fno-builtin</b></dt> 
<dd>Disable special handling and optimizations of well-known library functions, like <b>strlen()</b> and <b>malloc()</b>.</dd>
</dl><dl> 
<dt><b>-fno-builtin-&lt;function&gt;</b></dt> 
<dd>Disable special handling and optimizations for the specific library function. For example, <b>-fno-builtin-strlen</b> removes any special handling for the <b>strlen()</b> library function.</dd>
</dl><dl> 
<dt><b>-fno-builtin-std-&lt;function&gt;</b></dt> 
<dd>Disable special handling and optimizations for the specific C++ standard library function in namespace <b>std</b>. For example, <b>-fno-builtin-std-move_if_noexcept</b> removes any special handling for the <b>std::move_if_noexcept()</b> library function. <p>For C standard library functions that the C++ standard library also provides in namespace <b>std</b>, use <b>-fno-builtin-&lt;function&gt;</b> instead.</p> </dd>
</dl><dl> 
<dt><b>-fmath-errno</b></dt> 
<dd>Indicate that math functions should be treated as updating <b>errno</b>.</dd>
</dl><dl> 
<dt><b>-fpascal-strings</b></dt> 
<dd>Enable support for Pascal-style strings with “\pfoo”.</dd>
</dl><dl> 
<dt><b>-fms-extensions</b></dt> 
<dd>Enable support for Microsoft extensions.</dd>
</dl><dl> 
<dt><b>-fmsc-version=</b></dt> 
<dd>Set <b>_MSC_VER</b>. When on Windows, this defaults to either the same value as the currently installed version of cl.exe, or <b>1933</b>. Not set otherwise.</dd>
</dl><dl> 
<dt><b>-fborland-extensions</b></dt> 
<dd>Enable support for Borland extensions.</dd>
</dl><dl> 
<dt><b>-fwritable-strings</b></dt> 
<dd>Make all string literals default to writable. This disables uniquing of strings and other optimizations.</dd>
</dl><dl> 
<dt><b>-flax-vector-conversions, -flax-vector-conversions=&lt;kind&gt;, -fno-lax-vector-conversions</b></dt> 
<dd>Allow loose type checking rules for implicit vector conversions. Possible values of &lt;kind&gt;:</dd>
</dl> <ul> <li><b>none</b>: allow no implicit conversions between vectors</li> <li><b>integer</b>: allow implicit bitcasts between integer vectors of the same overall bit-width</li> <li><b>all</b>: allow implicit bitcasts between any vectors of the same overall bit-width</li>
</ul>
<p>&lt;kind&gt; defaults to <b>integer</b> if unspecified.</p><dl> 
<dt><b>-fblocks</b></dt> 
<dd>Enable the “Blocks” language feature.</dd>
</dl><dl> 
<dt><b>-fobjc-abi-version=version</b></dt> 
<dd>Select the Objective-C ABI version to use. Available versions are 1 (legacy “fragile” ABI), 2 (non-fragile ABI 1), and 3 (non-fragile ABI 2).</dd>
</dl><dl> 
<dt><b>-fobjc-nonfragile-abi-version=&lt;version&gt;</b></dt> 
<dd>Select the Objective-C non-fragile ABI version to use by default. This will only be used as the Objective-C ABI when the non-fragile ABI is enabled (either via <b>-fobjc-nonfragile-abi</b>, or because it is the platform default).</dd>
</dl><dl> 
<dt><b>-fobjc-nonfragile-abi, -fno-objc-nonfragile-abi</b></dt> 
<dd>Enable use of the Objective-C non-fragile ABI. On platforms for which this is the default ABI, it can be disabled with <b>-fno-objc-nonfragile-abi</b>.</dd>
</dl><h3>Target Selection Options</h3>
<p>Clang fully supports cross compilation as an inherent part of its design. Depending on how your version of Clang is configured, it may have support for a number of cross compilers, or may only support a native target.</p> <dl> 
<dt><b>-target &lt;architecture&gt;</b></dt> 
<dd>Specify the architecture to build for (all platforms).</dd>
</dl><dl> 
<dt><b>--print-supported-cpus</b></dt> 
<dd>Print out a list of supported processors for the given target (specified through <b>--target=&lt;architecture&gt;</b> or <b>-arch</b> <b>&lt;architecture&gt;</b>). If no target is specified, the system default target will be used.</dd>
</dl><dl> 
<dt><b>-mcpu=?, -mtune=?</b></dt> 
<dd>Acts as an alias for <b>--print-supported-cpus</b>.</dd>
</dl><dl> 
<dt><b>-mcpu=help, -mtune=help</b></dt> 
<dd>Acts as an alias for <b>--print-supported-cpus</b>.</dd>
</dl><dl> 
<dt><b>-march=&lt;cpu&gt;</b></dt> 
<dd>Specify that Clang should generate code for a specific processor family member and later. For example, if you specify -march=i486, the compiler is allowed to generate instructions that are valid on i486 and later processors, but which may not exist on earlier ones.</dd>
</dl><dl> 
<dt><b>--print-enabled-extensions</b></dt> 
<dd>Prints the list of extensions that are enabled for the target specified by the combination of <i>–target</i>, <i>-march</i>, and <i>-mcpu</i> values. Currently, this option is only supported on AArch64 and RISC-V. On RISC-V, this option also prints out the ISA string of enabled extensions.</dd>
</dl><dl> 
<dt><b>--print-supported-extensions</b></dt> 
<dd>Prints the list of all extensions that are supported for every CPU target for an architecture (specified through <b>--target=&lt;architecture&gt;</b> or <b>-arch</b> <b>&lt;architecture&gt;</b>). If no target is specified, the system default target will be used. Currently, this option is only supported on AArch64 and RISC-V.</dd>
</dl><h3>Code Generation Options</h3> <dl> 
<dt><b>-O0, -O1, -O2, -O3, -Ofast, -Os, -Oz, -Og, -O, -O4</b></dt> 
<dd>Specify which optimization level to use:</dd>
</dl> <p><b>-O0</b> Means “no optimization”: this level compiles the fastest and generates the most debuggable code.</p><p><b>-O1</b> Somewhere between <b>-O0</b> and <b>-O2</b>.</p>
<p><b>-O2</b> Moderate level of optimization which enables most optimizations.</p>
<p><b>-O3</b> Like <b>-O2</b>, except that it enables optimizations that take longer to perform or that may generate larger code (in an attempt to make the program run faster).</p>
<p><b>-Ofast</b> Enables all the optimizations from <b>-O3</b> along with other aggressive optimizations that may violate strict compliance with language standards. This is deprecated in Clang 19 and a warning is emitted that <b>-O3</b> in combination with <b>-ffast-math</b> &lt;#cmdoption-ffast-math&gt; should be used instead if the request for non-standard math behavior is intended. There is no timeline yet for removal; the aim is to discourage use of <b>-Ofast</b> due to the surprising behavior of an optimization flag changing the observable behavior of correct code.</p>
<p><b>-Os</b> Like <b>-O2</b> with extra optimizations to reduce code size.</p>
<p><b>-Oz</b> Like <b>-Os</b> (and thus <b>-O2</b>), but reduces code size further.</p>
<p><b>-Og</b> Similar to <b>-O1</b>, but with slightly reduced optimization and better variable visibility. The same optimizations are run as at <b>-O1</b>, but the <b>-fextend-variable-liveness</b> flag is also set, which tries to prevent optimizations from reducing the liveness of user variables, improving their availability when debugging.</p>
<p><b>-O</b> Equivalent to <b>-O1</b>.</p>
<p><b>-O4</b> and higher</p> <p>Currently equivalent to <b>-O3</b></p><dl> 
<dt><b>-g, -gline-tables-only, -gmodules</b></dt> 
<dd>Control debug information output. Note that Clang debug information works best at <b>-O0</b>. When more than one option starting with <i>-g</i> is specified, the last one wins:</dd>
</dl> <p><b>-g</b> Generate debug information.</p><p><b>-gline-tables-only</b> Generate only line table debug information. This allows for symbolicated backtraces with inlining information, but does not include any information about variables, their locations or types.</p>
<p><b>-gmodules</b> Generate debug information that contains external references to types defined in Clang modules or precompiled headers instead of emitting redundant debug type information into every object file. This option transparently switches the Clang module format to object file containers that hold the Clang module together with the debug information. When compiling a program that uses Clang modules or precompiled headers, this option produces complete debug information with faster compile times and much smaller object files.</p>
<p>This option should not be used when building static libraries for distribution to other machines because the debug info will contain references to the module cache on the machine the object files in the library were built on.</p>
<dl> 
<dt><b>-fstandalone-debug -fno-standalone-debug</b></dt> 
<dd>Clang supports a number of optimizations to reduce the size of debug information in the binary. They work based on the assumption that the debug type information can be spread out over multiple compilation units. For instance, Clang will not emit type definitions for types that are not needed by a module and could be replaced with a forward declaration. Further, Clang will only emit type info for a dynamic C++ class in the module that contains the vtable for the class. <p>The <b>-fstandalone-debug</b> option turns off these optimizations. This is useful when working with 3rd-party libraries that don’t come with debug information. This is the default on Darwin. Note that Clang will never emit type information for types that are not referenced at all by the program.</p> </dd>
</dl><dl> 
<dt><b>-feliminate-unused-debug-types</b></dt> 
<dd>By default, Clang does not emit type information for types that are defined but not used in a program. To retain the debug info for these unused types, the negation <b>-fno-eliminate-unused-debug-types</b> can be used.</dd>
</dl><dl> 
<dt><b>-fexceptions</b></dt> 
<dd>Allow exceptions to be thrown through Clang compiled stack frames (on many targets, this will enable unwind information for functions that might have an exception thrown through them). For most targets, this is enabled by default for C++.</dd>
</dl><dl> 
<dt><b>-ftrapv</b></dt> 
<dd>Generate code to catch integer overflow errors. Signed integer overflow is undefined in C. With this flag, extra code is generated to detect this and abort when it happens.</dd>
</dl><dl> 
<dt><b>-fvisibility</b></dt> 
<dd>This flag sets the default visibility level.</dd>
</dl><dl> 
<dt><b>-fcommon, -fno-common</b></dt> 
<dd>This flag specifies that variables without initializers get common linkage. It can be disabled with <b>-fno-common</b>.</dd>
</dl><dl> 
<dt><b>-ftls-model=&lt;model&gt;</b></dt> 
<dd>Set the default thread-local storage (TLS) model to use for thread-local variables. Valid values are: “global-dynamic”, “local-dynamic”, “initial-exec” and “local-exec”. The default is “global-dynamic”. The default model can be overridden with the tls_model attribute. The compiler will try to choose a more efficient model if possible.</dd>
</dl><dl> 
<dt><b>-flto, -flto=full, -flto=thin, -emit-llvm</b></dt> 
<dd>Generate output files in LLVM formats, suitable for link time optimization. When used with <b>-S</b> this generates LLVM intermediate language assembly files, otherwise this generates LLVM bitcode format object files (which may be passed to the linker depending on the stage selection options). <p>The default for <b>-flto</b> is “full”, in which the LLVM bitcode is suitable for monolithic Link Time Optimization (LTO), where the linker merges all such modules into a single combined module for optimization. With “thin”, ThinLTO &lt;&gt; compilation is invoked instead.</p> <p><b>Note:</b></p> </dd>
</dl> <p>On Darwin, when using <b>-flto</b> along with <b>-g</b> and compiling and linking in separate steps, you also need to pass <b>-Wl,-object_path_lto,&lt;lto-filename&gt;.o</b> at the linking step to instruct the ld64 linker not to delete the temporary object file generated during Link Time Optimization (this flag is automatically passed to the linker by Clang if compilation and linking are done in a single step). This allows debugging the executable as well as generating the <b>.dSYM</b> bundle using <b>dsymutil(1)</b>.</p><h3>Driver Options</h3> <dl> 
<dt><b>-###</b></dt> 
<dd>Print (but do not run) the commands to run for this compilation.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Display available options.</dd>
</dl><dl> 
<dt><b>-Qunused-arguments</b></dt> 
<dd>Do not emit any warnings for unused driver arguments.</dd>
</dl><dl> 
<dt><b>-Wa,&lt;args&gt;</b></dt> 
<dd>Pass the comma separated arguments in args to the assembler.</dd>
</dl><dl> 
<dt><b>-Wl,&lt;args&gt;</b></dt> 
<dd>Pass the comma separated arguments in args to the linker.</dd>
</dl><dl> 
<dt><b>-Wp,&lt;args&gt;</b></dt> 
<dd>Pass the comma separated arguments in args to the preprocessor.</dd>
</dl><dl> 
<dt><b>-Xanalyzer &lt;arg&gt;</b></dt> 
<dd>Pass arg to the static analyzer.</dd>
</dl><dl> 
<dt><b>-Xassembler &lt;arg&gt;</b></dt> 
<dd>Pass arg to the assembler.</dd>
</dl><dl> 
<dt><b>-Xlinker &lt;arg&gt;</b></dt> 
<dd>Pass arg to the linker.</dd>
</dl><dl> 
<dt><b>-Xpreprocessor &lt;arg&gt;</b></dt> 
<dd>Pass arg to the preprocessor.</dd>
</dl><dl> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Write output to file.</dd>
</dl><dl> 
<dt><b>-print-file-name=&lt;file&gt;</b></dt> 
<dd>Print the full library path of file.</dd>
</dl><dl> 
<dt><b>-print-libgcc-file-name</b></dt> 
<dd>Print the library path for the currently used compiler runtime library (“libgcc.a” or “libclang_rt.builtins.*.a”).</dd>
</dl><dl> 
<dt><b>-print-prog-name=&lt;name&gt;</b></dt> 
<dd>Print the full program path of name.</dd>
</dl><dl> 
<dt><b>-print-search-dirs</b></dt> 
<dd>Print the paths used for finding libraries and programs.</dd>
</dl><dl> 
<dt><b>-save-temps</b></dt> 
<dd>Save intermediate compilation results.</dd>
</dl><dl> 
<dt><b>-save-stats, -save-stats=cwd, -save-stats=obj</b></dt> 
<dd>Save internal code generation (LLVM) statistics to a file in the current directory (<b>-save-stats</b>/”-save-stats=cwd”) or the directory of the output file (“-save-stats=obj”). <p>You can also use environment variables to control the statistics reporting. Setting <b>CC_PRINT_INTERNAL_STAT</b> to <b>1</b> enables the feature, the report goes to stdout in JSON format.</p> <p>Setting <b>CC_PRINT_INTERNAL_STAT_FILE</b> to a file path makes it report statistics to the given file in the JSON format.</p> <p>Note that <b>-save-stats</b> take precedence over <b>CC_PRINT_INTERNAL_STAT</b> and <b>CC_PRINT_INTERNAL_STAT_FILE</b>.</p> </dd>
</dl><dl> 
<dt><b>-integrated-as, -no-integrated-as</b></dt> 
<dd>Used to enable and disable, respectively, the use of the integrated assembler. Whether the integrated assembler is on by default is target dependent.</dd>
</dl><dl> 
<dt><b>-time</b></dt> 
<dd>Time individual commands.</dd>
</dl><dl> 
<dt><b>-ftime-report</b></dt> 
<dd>Print timing summary of each stage of compilation.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Show commands to run and use verbose output.</dd>
</dl><h3>Diagnostics Options</h3> <dl> 
<dt><b>-fshow-column, -fshow-source-location, -fcaret-diagnostics, -fdiagnostics-fixit-info, -fdiagnostics-parseable-fixits, -fdiagnostics-print-source-range-info, -fprint-source-range-info, -fdiagnostics-show-option, -fmessage-length</b></dt> 
<dd>These options control how Clang prints out information about diagnostics (errors and warnings). Please see the Clang User’s Manual for more information.</dd>
</dl><h3>Preprocessor Options</h3> <dl> 
<dt><b>-D&lt;macroname&gt;=&lt;value&gt;</b></dt> 
<dd>Adds an implicit #define into the predefines buffer which is read before the source file is preprocessed.</dd>
</dl><dl> 
<dt><b>-U&lt;macroname&gt;</b></dt> 
<dd>Adds an implicit #undef into the predefines buffer which is read before the source file is preprocessed.</dd>
</dl><dl> 
<dt><b>-include &lt;filename&gt;</b></dt> 
<dd>Adds an implicit #include into the predefines buffer which is read before the source file is preprocessed.</dd>
</dl><dl> 
<dt><b>-I&lt;directory&gt;</b></dt> 
<dd>Add the specified directory to the search path for include files.</dd>
</dl><dl> 
<dt><b>-F&lt;directory&gt;</b></dt> 
<dd>Add the specified directory to the search path for framework include files.</dd>
</dl><dl> 
<dt><b>-nostdinc</b></dt> 
<dd>Do not search the standard system directories or compiler builtin directories for include files.</dd>
</dl><dl> 
<dt><b>-nostdlibinc</b></dt> 
<dd>Do not search the standard system directories for include files, but do search compiler builtin include directories.</dd>
</dl><dl> 
<dt><b>-nobuiltininc</b></dt> 
<dd>Do not search clang’s builtin directory for include files.</dd>
</dl><dl> 
<dt><b>-nostdinc++</b></dt> 
<dd>Do not search the system C++ standard library directory for include files.</dd>
</dl><dl> 
<dt><b>-fkeep-system-includes</b></dt> 
<dd>Usable only with <b>-E</b>. Do not copy the preprocessed content of “system” headers to the output; instead, preserve the #include directive. This can greatly reduce the volume of text produced by <b>-E</b> which can be helpful when trying to produce a “small” reproduceable test case. <p>This option does not guarantee reproduceability, however. If the including source defines preprocessor symbols that influence the behavior of system headers (for example, <b>_XOPEN_SOURCE</b>) the operation of <b>-E</b> will remove that definition and thus can change the semantics of the included header. Also, using a different version of the system headers (especially a different version of the STL) may result in different behavior. Always verify the preprocessed file by compiling it separately.</p> </dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>TMPDIR, TEMP, TMP</b></dt> 
<dd>These environment variables are checked, in order, for the location to write temporary files used during the compilation process.</dd>
</dl><dl> 
<dt><b>CPATH</b></dt> 
<dd>This environment variable specifies additional (non-system) header search paths to be used to find included header files. These paths are searched after paths specified with the <b>-I&lt;directory&gt;</b> option, but before any system header search paths. Paths are delimited by the platform dependent delimiter as used in the <b>PATH</b> environment variable. Empty entries in the delimited path list, including those at the beginning or end of the list, are treated as specifying the compiler’s current working directory.</dd>
</dl><dl> 
<dt><b>C_INCLUDE_PATH, OBJC_INCLUDE_PATH, CPLUS_INCLUDE_PATH, OBJCPLUS_INCLUDE_PATH</b></dt> 
<dd>These environment variables specify additional system header file search paths to be used when processing the corresponding language. Search paths are delimited as for the <b>CPATH</b> environment variable.</dd>
</dl><h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/issues/&gt;&gt;. Most bug reports should include preprocessed source files (use the <b>-E</b> option) and the full output of the compiler, along with information to reproduce.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-as/">as</a>(1)</b>, <b><a href="/docs/linux/man/1-ld/">ld</a>(1)</b></p> <h2>Author</h2>
<p>Maintained by the Clang / LLVM Team (&lt;http://clang.llvm.org&gt;)</p> <h2>Copyright</h2>
<p>2007-2026, The Clang Team</p>
