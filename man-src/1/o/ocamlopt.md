---

title: "ocamlopt(1)"
name: "ocamlopt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlopt/"
description: "ocamlopt – The OCaml native-code compiler"
---

<p>ocamlopt – The OCaml native-code compiler</p>
 <h2>SYNOPSIS</h2>
<p>ocamlopt [ options ] filename ...</p><pre><code>ocamlopt.opt (same options)</code></pre><h2>DESCRIPTION</h2>
<p>The OCaml high-performance native-code compiler <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) compiles OCaml source files to native code object files and link these object files to produce standalone executables.</p>
<p>The <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) command has a command-line interface very close to that of <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1). It accepts the same types of arguments and processes them sequentially, after all options have been processed:</p>
<p>Arguments ending in .mli are taken to be source files for compilation unit interfaces. Interfaces specify the names exported by compilation units: they declare value names with their types, define public data types, declare abstract data types, and so on. From the file <i>x</i>.mli, the <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) compiler produces a compiled interface in the file <i>x</i>.cmi. The interface produced is identical to that produced by the bytecode compiler <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</p>
<p>Arguments ending in .ml are taken to be source files for compilation unit implementations. Implementations provide definitions for the names exported by the unit, and also contain expressions to be evaluated for their side-effects. From the file <i>x</i>.ml, the <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) compiler produces two files: <i>x</i>.o, containing native object code, and <i>x</i>.cmx, containing extra information for linking and optimization of the clients of the unit. The compiled implementation should always be referred to under the name <i>x</i>.cmx (when given a .o file, <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) assumes that it contains code compiled from C, not from OCaml).</p>
<p>The implementation is checked against the interface file <i>x</i>.mli (if it exists) as described in the manual for <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</p>
<p>Arguments ending in .cmx are taken to be compiled object code. These files are linked together, along with the object files obtained by compiling .ml arguments (if any), and the OCaml standard library, to produce a native-code executable program. The order in which .cmx and .ml arguments are presented on the command line is relevant: compilation units are initialized in that order at run-time, and it is a link-time error to use a component of a unit before having initialized it. Hence, a given <i>x</i>.cmx file must come before all .cmx files that refer to the unit <i>x</i>.</p>
<p>Arguments ending in .cmxa are taken to be libraries of object code. Such a library packs in two files <i>lib</i>.cmxa and <i>lib</i>.a a set of object files (.cmx/.o files). Libraries are build with <b>ocamlopt -a</b> (see the description of the <b>-a</b> option below). The object files contained in the library are linked as regular .cmx files (see above), in the order specified when the library was built. The only difference is that if an object file contained in a library is not referenced anywhere in the program, then it is not linked in.</p>
<p>Arguments ending in .c are passed to the C compiler, which generates a .o object file. This object file is linked with the program.</p>
<p>Arguments ending in .o or .a are assumed to be C object files and libraries. They are linked with the program.</p>
<p>The output of the linking phase is a regular Unix executable file. It does not need <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1) to run.</p>
<p><b>ocamlopt.opt</b> is the same compiler as <b>ocamlopt</b>, but compiled with itself instead of with the bytecode compiler <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1). Thus, it behaves exactly like <b>ocamlopt</b>, but compiles faster. <b>ocamlopt.opt</b> is not available in all installations of OCaml.</p>
 <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1).</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Build a library (.cmxa/.a file) with the object files (.cmx/.o files) given on the command line, instead of linking them into an executable file. The name of the library must be set with the <b>-o</b> option. <p>If <b>-cclib</b> or <b>-ccopt</b> options are passed on the command line, these options are stored in the resulting .cmxa library. Then, linking with this library automatically adds back the <b>-cclib</b> and <b>-ccopt</b> options as if they had been provided on the command line, unless the <b>-noautolink</b> option is given. Additionally, a substring <b>$CAMLORIGIN</b> inside a <b> -ccopt</b> options will be replaced by the full path to the .cma library, excluding the filename.</p> </dd> 
<dt><b>-absname</b></dt> 
<dd>Show absolute filenames in error messages.</dd> 
<dt><b>-no-absname</b></dt> 
<dd>Do not try to show absolute filenames in error messages.</dd> 
<dt><b>-annot</b></dt> 
<dd>Deprecated since OCaml 4.11. Please use <b>-bin-annot</b> instead.</dd> 
<dt><b>-bin-annot</b></dt> 
<dd>Dump detailed information about the compilation (types, bindings, tail-calls, etc) in binary format. The information for file <i>src</i>.ml is put into file <i>src</i>.cmt. In case of a type error, dump all the information inferred by the type-checker before the error. The annotation files produced by <b>-bin-annot</b> contain more information and are much more compact than the files produced by <b>-annot</b>.</dd> 
<dt><b>-c</b></dt> 
<dd>Compile only. Suppress the linking phase of the compilation. Source code files are turned into compiled files, but no executable file is produced. This option is useful to compile modules separately.</dd> 
<dt><b>-cc</b><i> ccomp</i></dt> 
<dd>Use <i>ccomp</i> as the C linker called to build the final executable and as the C compiler for compiling .c source files.</dd> 
<dt><b>-cclib -l</b><i>libname</i></dt> 
<dd>Pass the <b>-l</b><i>libname</i> option to the linker. This causes the given C library to be linked with the program.</dd> 
<dt><b>-ccopt</b><i> option</i></dt> 
<dd>Pass the given option to the C compiler and linker. For instance, <b>-ccopt -L</b><i>dir</i> causes the C linker to search for C libraries in directory <i>dir</i>.</dd> 
<dt><b>-color</b><i> mode</i></dt> 
<dd>Enable or disable colors in compiler messages (especially warnings and errors). The following modes are supported: <p><b>auto</b> use heuristics to enable colors only if the output supports them (an ANSI-compatible tty terminal);</p> <p><b>always</b> enable colors unconditionally;</p> <p><b>never</b> disable color output.</p> <p>The environment variable &quot;OCAML_COLOR&quot; is considered if -color is not provided. Its values are auto/always/never as above.</p> <p>If -color is not provided, &quot;OCAML_COLOR&quot; is not set and the environment variable &quot;NO_COLOR&quot; is set, then color output is disabled. Otherwise, the default setting is <b>auto,</b> and the current heuristic checks that the &quot;TERM&quot; environment variable exists and is not empty or &quot;dumb&quot;, and that isatty(stderr) holds.</p>  </dd> 
<dt><b>-error-style</b><i> mode</i></dt> 
<dd>Control the way error messages and warnings are printed. The following modes are supported: <p><b>short</b> only print the error and its location;</p> <p><b>contextual</b> like &quot;short&quot;, but also display the source code snippet corresponding to the location of the error.</p> <p>The default setting is <b>contextual.</b></p> <p>The environment variable &quot;OCAML_ERROR_STYLE&quot; is considered if -error-style is not provided. Its values are short/contextual as above.</p>  </dd> 
<dt><b>-compact</b></dt> 
<dd>Optimize the produced code for space rather than for time. This results in smaller but slightly slower programs. The default is to optimize for speed.</dd> 
<dt><b>-config</b></dt> 
<dd>Print the version number of <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) and a detailed summary of its configuration, then exit.</dd> 
<dt><b>-config-var</b></dt> 
<dd>Print the value of a specific configuration variable from the <b>-config</b> output, then exit. If the variable does not exist, the exit code is non-zero.</dd> 
<dt><b>-depend</b><i> ocamldep-args</i></dt> 
<dd>Compute dependencies, as ocamldep would do.</dd> 
<dt><b>-for-pack</b><i> module-path</i></dt> 
<dd>Generate an object file (.cmx and .o files) that can later be included as a sub-module (with the given access path) of a compilation unit constructed with <b>-pack</b>. For instance, <b>ocamlopt -for-pack P -c A.ml</b> will generate a.cmx and a.o files that can later be used with <b>ocamlopt -pack -o P.cmx a.cmx</b>.</dd> 
<dt><b>-g</b></dt> 
<dd>Add debugging information while compiling and linking. This option is required in order to produce stack backtraces when the program terminates on an uncaught exception (see <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1)).</dd> 
<dt><b>-no-g</b></dt> 
<dd>Do not record debugging information (default).</dd> 
<dt><b>-i</b></dt> 
<dd>Cause the compiler to print all defined names (with their inferred types or their definitions) when compiling an implementation (.ml file). No compiled files (.cmo and .cmi files) are produced. This can be useful to check the types inferred by the compiler. Also, since the output follows the syntax of interfaces, it can help in writing an explicit interface (.mli file) for a file: just redirect the standard output of the compiler to a .mli file, and edit that file to remove all declarations of unexported names.</dd> 
<dt><b>-cmi-file</b><i> filename</i></dt> 
<dd>Type-check the source implementation to be compiled against the specified interface file (by-passes the normal lookup for .mli and .cmi files).</dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add the given directory to the list of directories searched for compiled interface files (.cmi), compiled object code files (.cmx), and libraries (.cmxa). By default, the current directory is searched first, then the standard library directory. Directories added with -I are searched after the current directory, in the order in which they were given on the command line, but before the standard library directory. See also option <b>-nostdlib</b>. <p>If the given directory starts with <b>+</b>, it is taken relative to the standard library directory. For instance, <b>-I +compiler-libs</b> adds the subdirectory <b>compiler-libs</b> of the standard library to the search path.</p> </dd> 
<dt><b>-impl</b><i> filename</i></dt> 
<dd>Compile the file <i>filename</i> as an implementation file, even if its extension is not .ml.</dd> 
<dt><b>-inline</b><i> n</i></dt> 
<dd>Set aggressiveness of inlining to <i>n</i>, where <i>n</i> is a positive integer. Specifying <b>-inline 0</b> prevents all functions from being inlined, except those whose body is smaller than the call site. Thus, inlining causes no expansion in code size. The default aggressiveness, <b>-inline</b> 1<b>,</b> allows slightly larger functions to be inlined, resulting in a slight expansion in code size. Higher values for the <b>-inline</b> option cause larger and larger functions to become candidate for inlining, but can result in a serious increase in code size.</dd> 
<dt><b>-insn-sched</b></dt> 
<dd>Enables the instruction scheduling pass in the compiler backend.</dd> 
<dt><b>-intf</b><i> filename</i></dt> 
<dd>Compile the file <i>filename</i> as an interface file, even if its extension is not .mli.</dd> 
<dt><b>-intf-suffix</b><i> string</i></dt> 
<dd>Recognize file names ending with <i>string</i> as interface files (instead of the default .mli).</dd> 
<dt><b>-keep-docs</b></dt> 
<dd>Keep documentation strings in generated .cmi files.</dd> 
<dt><b>-keep-locs</b></dt> 
<dd>Keep locations in generated .cmi files.</dd> 
<dt><b>-labels</b></dt> 
<dd>Labels are not ignored in types, labels may be used in applications, and labelled parameters can be given in any order. This is the default.</dd> 
<dt><b>-linkall</b></dt> 
<dd>Force all modules contained in libraries to be linked in. If this flag is not given, unreferenced modules are not linked in. When building a library (<b>-a</b> flag), setting the <b>-linkall</b> flag forces all subsequent links of programs involving that library to link all the modules contained in the library. When compiling a module (option <b>-c</b>), setting the <b>-linkall</b> option ensures that this module will always be linked if it is put in a library and this library is linked.</dd> 
<dt><b>-linscan</b></dt> 
<dd>Use linear scan register allocation. Compiling with this allocator is faster than with the usual graph coloring allocator, sometimes quite drastically so for long functions and modules. On the other hand, the generated code can be a bit slower.</dd> 
<dt><b>-match-context-rows</b></dt> 
<dd>Set number of rows of context used during pattern matching compilation. Lower values cause faster compilation, but less optimized code. The default value is 32.</dd> 
<dt><b>-no-alias-deps</b></dt> 
<dd>Do not record dependencies for module aliases.</dd> 
<dt><b>-no-app-funct</b></dt> 
<dd>Deactivates the applicative behaviour of functors. With this option, each functor application generates new types in its result and applying the same functor twice to the same argument yields two incompatible structures.</dd> 
<dt><b>-noassert</b></dt> 
<dd>Do not compile assertion checks. Note that the special form <b>assert false</b> is always compiled because it is typed specially. This flag has no effect when linking already-compiled files.</dd> 
<dt><b>-noautolink</b></dt> 
<dd>When linking .cmxa libraries, ignore <b>-cclib</b> and <b>-ccopt</b> options potentially contained in the libraries (if these options were given when building the libraries). This can be useful if a library contains incorrect specifications of C libraries or C options; in this case, during linking, set <b>-noautolink</b> and pass the correct C libraries and options on the command line.</dd> 
<dt><b>-nodynlink</b></dt> 
<dd>Allow the compiler to use some optimizations that are valid only for code that is never dynlinked.</dd> 
<dt><b>-no-insn-sched</b></dt> 
<dd>Disables the instruction scheduling pass in the compiler backend.</dd> 
<dt><b>-nostdlib</b></dt> 
<dd>Do not automatically add the standard library directory to the list of directories searched for compiled interface files (.cmi), compiled object code files (.cmx), and libraries (.cmxa). See also option <b>-I</b>.</dd> 
<dt><b>-nolabels</b></dt> 
<dd>Ignore non-optional labels in types. Labels cannot be used in applications, and parameter order becomes strict.</dd> 
<dt><b>-o</b><i> exec-file</i></dt> 
<dd>Specify the name of the output file produced by the linker. The default output name is a.out, in keeping with the Unix tradition. If the <b>-a</b> option is given, specify the name of the library produced. If the <b>-pack</b> option is given, specify the name of the packed object file produced. If the <b>-output-obj</b> option is given, specify the name of the output file produced. If the <b>-shared</b> option is given, specify the name of plugin file produced. This can also be used when compiling an interface or implementation file, without linking, in which case it sets the name of the cmi or cmo file, and also sets the module name to the file name up to the first dot.</dd> 
<dt><b>-opaque</b></dt> 
<dd>When compiling a .mli interface file, this has the same effect as the <b>-opaque</b> option of the bytecode compiler. When compiling a .ml implementation file, this produces a .cmx file without cross-module optimization information, which reduces recompilation on module change.</dd> 
<dt><b>-open</b><i> module</i></dt> 
<dd>Opens the given module before processing the interface or implementation files. If several <b>-open</b> options are given, they are processed in order, just as if the statements open! module1;; ... open! moduleN;; were added at the top of each file.</dd> 
<dt><b>-output-obj</b></dt> 
<dd>Cause the linker to produce a C object file instead of an executable file. This is useful to wrap OCaml code as a C library, callable from any C program. The name of the output object file must be set with the <b>-o</b> option. This option can also be used to produce a compiled shared/dynamic library (.so extension). <b>-output-complete-obj</b> Same as <b>-output-obj</b> except the object file produced includes the runtime and autolink libraries.</dd> 
<dt><b>-pack</b></dt> 
<dd>Build an object file (.cmx and .o files) and its associated compiled interface (.cmi) that combines the .cmx object files given on the command line, making them appear as sub-modules of the output .cmx file. The name of the output .cmx file must be given with the <b>-o</b> option. For instance, <b>ocamlopt -pack -o P.cmx A.cmx B.cmx C.cmx</b> generates compiled files P.cmx, P.o and P.cmi describing a compilation unit having three sub-modules A, B and C, corresponding to the contents of the object files A.cmx, B.cmx and C.cmx. These contents can be referenced as P.A, P.B and P.C in the remainder of the program. <p>The .cmx object files being combined must have been compiled with the appropriate <b>-for-pack</b> option. In the example above, A.cmx, B.cmx and C.cmx must have been compiled with <b>ocamlopt -for-pack P</b>.</p> <p>Multiple levels of packing can be achieved by combining <b>-pack</b> with <b>-for-pack</b>. See <i>The OCaml user's manual</i>, chapter &quot;Native-code compilation&quot; for more details.</p> </dd> 
<dt><b>-pp</b><i> command</i></dt> 
<dd>Cause the compiler to call the given <i>command</i> as a preprocessor for each source file. The output of <i>command</i> is redirected to an intermediate file, which is compiled. If there are no compilation errors, the intermediate file is deleted afterwards.</dd> 
<dt><b>-ppx</b><i> command</i></dt> 
<dd>After parsing, pipe the abstract syntax tree through the preprocessor <i>command</i>. The module <b>Ast_mapper</b>(3) implements the external interface of a preprocessor.</dd> 
<dt><b>-principal</b></dt> 
<dd>Check information path during type-checking, to make sure that all types are derived in a principal way. All programs accepted in <b>-principal</b> mode are also accepted in default mode with equivalent types, but different binary signatures.</dd> 
<dt><b>-no-principal</b></dt> 
<dd>Do not check principality of type inference. This is the default.</dd> 
<dt><b>-rectypes</b></dt> 
<dd>Allow arbitrary recursive types during type-checking. By default, only recursive types where the recursion goes through an object type are supported. Note that once you have created an interface using this flag, you must use it again for all dependencies.</dd> 
<dt><b>-no-rectypes</b></dt> 
<dd>Do no allow arbitrary recursive types during type-checking. This is the default.</dd> 
<dt><b>-runtime-variant</b><i> suffix</i></dt> 
<dd>Add <i>suffix</i> to the name of the runtime library that will be used by the program. If OCaml was configured with option <b>-with-debug-runtime</b>, then the <b>d</b> suffix is supported and gives a debug version of the runtime.</dd> 
<dt><b>-S</b></dt> 
<dd>Keep the assembly code produced during the compilation. The assembly code for the source file <i>x</i>.ml is saved in the file <i>x</i>.s.</dd> 
<dt><b>-safe-string</b></dt> 
<dd>Enforce the separation between types <b>string</b> and <b>bytes</b>, thereby making strings read-only. This is the default.</dd> 
<dt><b>-safer-matching</b></dt> 
<dd>Do not use type information to optimize pattern-matching. This allows to detect match failures even if a pattern-matching was wrongly assumed to be exhaustive. This only impacts GADT and polymorphic variant compilation.</dd> 
<dt><b>-save-ir-after</b><i> pass</i></dt> 
<dd>Save intermediate representation after the given compilation pass. The currently supported passes are: <b>scheduling</b>.</dd> 
<dt><b>-shared</b></dt> 
<dd>Build a plugin (usually .cmxs) that can be dynamically loaded with the <b>Dynlink</b> module. The name of the plugin must be set with the <b>-o</b> option. A plugin can include a number of OCaml modules and libraries, and extra native objects (.o, .a files). Building native plugins is only supported for some operating system. Under some systems (currently, only Linux AMD 64), all the OCaml code linked in a plugin must have been compiled without the <b>-nodynlink</b> flag. Some constraints might also apply to the way the extra native objects have been compiled (under Linux AMD 64, they must contain only position-independent code).</dd> 
<dt><b>-short-paths</b></dt> 
<dd>When a type is visible under several module-paths, use the shortest one when printing the type's name in inferred interfaces and error and warning messages.</dd> 
<dt><b>-stop-after</b><i> pass</i></dt> 
<dd>Stop compilation after the given compilation pass. The currently supported passes are: <b>parsing</b>, <b>typing</b>, <b>scheduling</b>, <b>emit</b>.</dd> 
<dt><b>-strict-sequence</b></dt> 
<dd>The left-hand part of a sequence must have type unit.</dd> 
<dt><b>-no-strict-sequence</b></dt> 
<dd>Left-hand part of a sequence need not have type unit. This is the default.</dd> 
<dt><b>-unboxed-types</b></dt> 
<dd>When a type is unboxable (i.e. a record with a single argument or a concrete datatype with a single constructor of one argument) it will be unboxed unless annotated with <b>[@@ocaml.boxed]</b>.</dd> 
<dt><b>-no-unboxed-types</b></dt> 
<dd>When a type is unboxable it will be boxed unless annotated with <b>[@@ocaml.unboxed]</b>. This is the default.</dd> 
<dt><b>-unsafe</b></dt> 
<dd>Turn bound checking off for array and string accesses (the <b>v.(i)</b> and <b>s.[i]</b> constructs). Programs compiled with <b>-unsafe</b> are therefore faster, but unsafe: anything can happen if the program accesses an array or string outside of its bounds. Additionally, turn off the check for zero divisor in integer division and modulus operations. With <b>-unsafe</b>, an integer division (or modulus) by zero can halt the program or continue with an unspecified result instead of raising a <b>Division_by_zero</b> exception.</dd> 
<dt><b>-unsafe-string</b></dt> 
<dd>Identify the types <b>string</b> and <b>bytes</b>, thereby making strings writable. This is intended for compatibility with old source code and should not be used with new software.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number of the compiler and the location of the standard library directory, then exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print all external commands before they are executed, in particular invocations of the assembler, C compiler, and linker.</dd> 
<dt><b>-version</b> or <b>-vnum</b></dt> 
<dd>Print the version number of the compiler in short form (e.g. &quot;3.11.0&quot;), then exit.</dd> 
<dt><b>-w</b><i> warning-list</i></dt> 
<dd>Enable, disable, or mark as fatal the warnings specified by the argument <i>warning-list</i>. See <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) for the syntax of <i>warning-list</i>.</dd> 
<dt><b>-warn-error</b><i> warning-list</i></dt> 
<dd>Mark as fatal the warnings specified in the argument <i>warning-list</i>. The compiler will stop with an error when one of these warnings is emitted. The <i>warning-list</i> has the same meaning as for the <b>-w</b> option: a <b>+</b> sign (or an uppercase letter) marks the corresponding warnings as fatal, a <b>-</b> sign (or a lowercase letter) turns them back into non-fatal warnings, and a <b>@</b> sign both enables and marks as fatal the corresponding warnings. <p>Note: it is not recommended to use the <b>-warn-error</b> option in production code, because it will almost certainly prevent compiling your program with later versions of OCaml when they add new warnings or modify existing warnings.</p> <p>The default setting is <b>-warn-error -a</b> (no warning is fatal).</p> </dd> 
<dt><b>-warn-help</b></dt> 
<dd>Show the description of all available warning numbers.</dd> 
<dt><b>-where</b></dt> 
<dd>Print the location of the standard library, then exit.</dd> 
<dt><b>-with-runtime</b></dt> 
<dd>Include the runtime system in the generated program. This is the default.</dd> 
<dt><b>-without-runtime</b></dt> 
<dd>The compiler does not include the runtime system (nor a reference to it) in the generated program; it must be supplied separately.</dd> 
<dt><b>-</b><i> file</i></dt> 
<dd>Process <i>file</i> as a file name, even if it starts with a dash (-) character.</dd> 
<dt><b>-help</b> or <b>--help</b></dt> 
<dd>Display a short usage summary and exit.  </dd>
</dl> <h2>OPTIONS FOR THE FLAMBDA MIDDLE-END</h2>
<p>When the Flambda code generator has been enabled at configuration time, its behavior may be tuned up with the following additional options:</p>
<dl> 
<dt><b>-02</b></dt> 
<dd>Perform more optimisation than usual. Compilation times may be lengthened.</dd> 
<dt><b>-03</b></dt> 
<dd>Perform even more optimisation than usual, possibly including unrolling of recursive functions. Compilation times may be significantly lengthened.</dd> 
<dt><b>-Oclassic</b></dt> 
<dd>Makes inlining decisions at the point of definition of a function rather than at the call site(s). This mirrors the behaviour of OCaml compilers not using Flambda. Compared to compilation using the new Flambda inlining heuristics (for example at -O2) it produces smaller .cmx files, shorter compilation times and code that probably runs rather slower.</dd> 
<dt><b>-inlining-report</b></dt> 
<dd>Emit .inlining files (one per round of optimisation) showing all of the inliner's decisions.  </dd>
</dl> <h2>OPTIONS FOR THE AMD64 ARCHITECTURE</h2>
<p>The AMD64 code generator (64-bit versions of Intel Pentium and AMD Athlon) supports the following additional options:</p>
<dl> 
<dt><b>-fPIC</b></dt> 
<dd>Generate position-independent machine code. This is the default.</dd> 
<dt><b>-fno-PIC</b></dt> 
<dd>Generate position-dependent machine code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;Native-code compilation&quot;.</p>
