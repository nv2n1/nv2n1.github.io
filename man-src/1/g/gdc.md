---

title: "gdc(1)"
name: "gdc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdc/"
description: "gdc – A GCC-based compiler for the D language"
---

<p>gdc – A GCC-based compiler for the D language</p> <h2>SYNOPSIS</h2>
<p>gdc [-c|-S] [-g] [-pg] [-Olevel] [-Wwarn...] [-Idir...] [-Ldir...] [-foption...] [-mmachine-option...] [-o outfile] [@file] infile...</p><p>Only the most useful options are listed here; see below for the remainder.</p><h2>DESCRIPTION</h2>
<p>The <b>gdc</b> command is the GNU compiler for the D language and supports many of the same options as <b>gcc</b>. This manual only documents the options specific to <b>gdc</b>.</p> <h2>OPTIONS</h2> <h3>Input and Output files</h3>
<p>For any given input file, the file name suffix determines what kind of compilation is done. The following kinds of input file names are supported:</p>
<dl> 
<dt><i>file</i><b>.d</b></dt> 
<dd>D source files.</dd> 
<dt><i>file</i><b>.dd</b></dt> 
<dd>Ddoc source files.</dd> 
<dt><i>file</i><b>.di</b></dt> 
<dd>D interface files.</dd>
</dl>
<p>You can specify more than one input file on the <b>gdc</b> command line, each being compiled separately in the compilation process. If you specify a &quot;-o <i>file</i>&quot; option, all the input files are compiled together, producing a single output file, named <i>file</i>. This is allowed even when using &quot;-S&quot; or &quot;-c&quot;.</p>
<p>A D interface file contains only what an import of the module needs, rather than the whole implementation of that module. They can be created by <b>gdc</b> from a D source file by using the &quot;-H&quot; option. When the compiler resolves an import declaration, it searches for matching <i>.di</i> files first, then for <i>.d</i>.</p>
<p>A Ddoc source file contains code in the D macro processor language. It is primarily designed for use in producing user documentation from embedded comments, with a slight affinity towards HTML generation. If a <i>.d</i> source file starts with the string &quot;Ddoc&quot; then it is treated as general purpose documentation, not as a D source file.</p> <h3>Runtime Options</h3>
<p>These options affect the runtime behavior of programs compiled with <b>gdc</b>.</p>
<dl> 
<dt><b>-fall-instantiations</b></dt> 
<dd>Generate code for all template instantiations. The default template emission strategy is to not generate code for declarations that were either instantiated speculatively, such as from &quot;__traits(compiles, ...)&quot;, or that come from an imported module not being compiled.</dd> 
<dt><b>-fno-assert</b></dt> 
<dd>Turn off code generation for &quot;assert&quot; contracts.</dd> 
<dt><b>-fno-bounds-check</b></dt> 
<dd>Turns off array bounds checking for all functions, which can improve performance for code that uses arrays extensively. Note that this can result in unpredictable behavior if the code in question actually does violate array bounds constraints. It is safe to use this option if you are sure that your code never throws a &quot;RangeError&quot;.</dd> 
<dt><b>-fbounds-check=</b><i>value</i></dt> 
<dd>An alternative to <b>-fbounds-check</b> that allows more control as to where bounds checking is turned on or off. The following values are supported:</dd>
</dl> <dl> 
<dt><b>on</b></dt> 
<dd>Turns on array bounds checking for all functions.</dd> 
<dt><b>safeonly</b></dt> 
<dd>Turns on array bounds checking only for @safe functions.</dd> 
<dt><b>off</b></dt> 
<dd>Turns off array bounds checking completely.</dd>
</dl> 
<dl> 
<dt><b>-fno-builtin</b></dt> 
<dd>Don't recognize built-in functions unless they begin with the prefix <b>__builtin_</b>. By default, the compiler will recognize when a function in the &quot;core.stdc&quot; package is a built-in function.</dd> 
<dt><b>-fcheckaction=</b><i>value</i></dt> 
<dd>This option controls what code is generated on an assertion, bounds check, or final switch failure. The following values are supported:</dd>
</dl> <dl> 
<dt><b>context</b></dt> 
<dd>Throw an &quot;AssertError&quot; with extra context information.</dd> 
<dt><b>halt</b></dt> 
<dd>Halt the program execution.</dd> 
<dt><b>throw</b></dt> 
<dd>Throw an &quot;AssertError&quot; (the default).</dd>
</dl> 
<dl> 
<dt><b>-fdebug</b></dt> 
 
<dt><b>-fdebug=</b><i>value</i></dt> 
<dd>Turn on compilation of conditional &quot;debug&quot; code into the program. The <b>-fdebug</b> option itself sets the debug level to 1, while <b>-fdebug=</b> enables &quot;debug&quot; code that are identified by any of the following values:</dd>
</dl> <dl> 
<dt><b>ident</b></dt> 
<dd>Turns on compilation of any &quot;debug&quot; code identified by <i>ident</i>.</dd>
</dl> 
<dl> 
<dt><b>-fno-druntime</b></dt> 
<dd>Implements &lt;<b>https://dlang.org/spec/betterc.html</b>&gt;. Assumes that compilation targets an environment without a D runtime library. <p>This is equivalent to compiling with the following options:</p>  <pre>        gdc -nophoboslib -fno-exceptions -fno-moduleinfo -fno-rtti
    </pre> </dd> 
<dt><b>-fextern-std=</b><i>standard</i></dt> 
<dd>Sets the C++ name mangling compatibility to the version identified by <i>standard</i>. The following values are supported:</dd>
</dl> <dl> 
<dt><b>c++98</b></dt> 
 
<dt><b>c++03</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 199711.</dd> 
<dt><b>c++11</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 201103.</dd> 
<dt><b>c++14</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 201402.</dd> 
<dt><b>c++17</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 201703. This is the default.</dd> 
<dt><b>c++20</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 202002.</dd> 
<dt><b>c++23</b></dt> 
<dd>Sets &quot;__traits(getTargetInfo, &quot;cppStd&quot;)&quot; to 202302.</dd>
</dl> 
<dl> 
<dt><b>-finclude-imports</b></dt> 
<dd>Include imported modules in the compilation, as if they were given on the command line. When this option is enabled, all imported modules are compiled except those that are part of libphobos.</dd> 
<dt><b>-fno-invariants</b></dt> 
<dd>Turns off code generation for class &quot;invariant&quot; contracts.</dd> 
<dt><b>-fmain</b></dt> 
<dd>Generates a default main() function when compiling. This is useful when unittesting a library, as it enables running the unittests in a library without having to manually define an entry-point function. This option does nothing when &quot;main&quot; is already defined in user code.</dd> 
<dt><b>-fno-moduleinfo</b></dt> 
<dd>Turns off generation of the &quot;ModuleInfo&quot; and related functions that would become unreferenced without it, which may allow linking to programs not written in D. Functions that are not be generated include module constructors and destructors (&quot;static this&quot; and &quot;static ~this&quot;), &quot;unittest&quot; code, and &quot;DSO&quot; registry functions for dynamically linked code.</dd> 
<dt><b>-fonly=</b><i>filename</i></dt> 
<dd>Tells the compiler to parse and run semantic analysis on all modules on the command line, but only generate code for the module specified by <i>filename</i>.</dd> 
<dt><b>-fno-postconditions</b></dt> 
<dd>Turns off code generation for postcondition &quot;out&quot; contracts.</dd> 
<dt><b>-fno-preconditions</b></dt> 
<dd>Turns off code generation for precondition &quot;in&quot; contracts.</dd> 
<dt><b>-fpreview=</b><i>id</i></dt> 
<dd>Turns on an upcoming D language change identified by <i>id</i>. The following values are supported:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Turns on all upcoming D language features.</dd> 
<dt><b>bitfields</b></dt> 
<dd>Implements bit-fields in D.</dd> 
<dt><b>dip1000</b></dt> 
<dd>Implements &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/other/DIP1000.md</b>&gt; (Scoped pointers).</dd> 
<dt><b>dip1008</b></dt> 
<dd>Implements &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/other/DIP1008.md</b>&gt; (Allow exceptions in @nogc code).</dd> 
<dt><b>dip1021</b></dt> 
<dd>Implements &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/accepted/DIP1021.md</b>&gt; (Mutable function arguments).</dd> 
<dt><b>dip25</b></dt> 
<dd>Implements &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/archive/DIP25.md</b>&gt; (Sealed references).</dd> 
<dt><b>dtorfields</b></dt> 
<dd>Turns on generation for destructing fields of partially constructed objects.</dd> 
<dt><b>fieldwise</b></dt> 
<dd>Turns on generation of struct equality to use field-wise comparisons.</dd> 
<dt><b>fixaliasthis</b></dt> 
<dd>Implements new lookup rules that check the current scope for &quot;alias this&quot; before searching in upper scopes.</dd> 
<dt><b>fiximmutableconv</b></dt> 
<dd>Disallows unsound immutable conversions that were formerly incorrectly permitted.</dd> 
<dt><b>in</b></dt> 
<dd>Implements &quot;in&quot; parameters to mean &quot;scope const [ref]&quot; and accepts rvalues.</dd> 
<dt><b>inclusiveincontracts</b></dt> 
<dd>Implements &quot;in&quot; contracts of overridden methods to be a superset of parent contract.</dd> 
<dt><b>nosharedaccess</b></dt> 
<dd>Turns off and disallows all access to shared memory objects.</dd> 
<dt><b>rvaluerefparam</b></dt> 
<dd>Implements rvalue arguments to &quot;ref&quot; parameters.</dd> 
<dt><b>systemvariables</b></dt> 
<dd>Disables access to variables marked @system from @safe code.</dd>
</dl> 
<dl> 
<dt><b>-frelease</b></dt> 
<dd>Turns on compiling in release mode, which means not emitting runtime checks for contracts and asserts. Array bounds checking is not done for @system and @trusted functions, and assertion failures are undefined behavior. <p>This is equivalent to compiling with the following options:</p>  <pre>        gdc -fno-assert -fbounds-check=safe -fno-invariants \
            -fno-postconditions -fno-preconditions -fno-switch-errors
    </pre> </dd> 
<dt><b>-frevert=</b></dt> 
<dd>Turns off a D language feature identified by <i>id</i>. The following values are supported:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Turns off all revertable D language features.</dd> 
<dt><b>dip1000</b></dt> 
<dd>Reverts &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/other/DIP1000.md</b>&gt; (Scoped pointers).</dd> 
<dt><b>dip25</b></dt> 
<dd>Reverts &lt;<b>https://github.com/dlang/DIPs/blob/master/DIPs/archive/DIP25.md</b>&gt; (Sealed references).</dd> 
<dt><b>dtorfields</b></dt> 
<dd>Turns off generation for destructing fields of partially constructed objects.</dd> 
<dt><b>intpromote</b></dt> 
<dd>Turns off C-style integral promotion for unary &quot;+&quot;, &quot;-&quot; and &quot;~&quot; expressions.</dd>
</dl> 
<dl> 
<dt><b>-fno-rtti</b></dt> 
<dd>Turns off generation of run-time type information for all user defined types. Any code that uses features of the language that require access to this information will result in an error.</dd> 
<dt><b>-fno-switch-errors</b></dt> 
<dd>This option controls what code is generated when no case is matched in a &quot;final switch&quot; statement. The default run time behavior is to throw a &quot;SwitchError&quot;. Turning off <b>-fswitch-errors</b> means that instead the execution of the program is immediately halted.</dd> 
<dt><b>-funittest</b></dt> 
<dd>Turns on compilation of &quot;unittest&quot; code, and turns on the version(unittest) identifier. This implies <b>-fassert</b>.</dd> 
<dt><b>-fversion=</b><i>value</i></dt> 
<dd>Turns on compilation of conditional &quot;version&quot; code into the program identified by any of the following values:</dd>
</dl> <dl> 
<dt><b>ident</b></dt> 
<dd>Turns on compilation of &quot;version&quot; code identified by <i>ident</i>.</dd>
</dl> 
<dl> 
<dt><b>-fno-weak-templates</b></dt> 
<dd>Turns off emission of declarations that can be defined in multiple objects as weak symbols. The default is to emit all public symbols as weak, unless the target lacks support for weak symbols. Disabling this option means that common symbols are instead put in COMDAT or become private.</dd>
</dl> <h3>Options for Directory Search</h3>
<p>These options specify directories to search for files, libraries, and other parts of the compiler:</p>
<dl> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>Specify a directory to use when searching for imported modules at compile time. Multiple <b>-I</b> options can be used, and the paths are searched in the same order.</dd> 
<dt><b>-J</b><i>dir</i></dt> 
<dd>Specify a directory to use when searching for files in string imports at compile time. This switch is required in order to use import(file) expressions. Multiple <b>-J</b> options can be used, and the paths are searched in the same order.</dd> 
<dt><b>-L</b><i>dir</i></dt> 
<dd>When linking, specify a library search directory, as with <b>gcc</b>.</dd> 
<dt><b>-B</b><i>dir</i></dt> 
<dd>This option specifies where to find the executables, libraries, source files, and data files of the compiler itself, as with <b>gcc</b>.</dd> 
<dt><b>-fmodule-file=</b><i>module</i><b>=</b><i>spec</i></dt> 
<dd>This option manipulates file paths of imported modules, such that if an imported module matches all or the leftmost part of <i>module</i>, the file path in <i>spec</i> is used as the location to search for D sources. This is used when the source file path and names are not the same as the package and module hierarchy. Consider the following examples:  <pre>        gdc test.d -fmodule-file=A.B=foo.d -fmodule-file=C=bar
    </pre> <p>This will tell the compiler to search in all import paths for the source file <i>foo.d</i> when importing <i>A.B</i>, and the directory <i>bar/</i> when importing <i>C</i>, as annotated in the following D code:</p>  <pre>        module test;
        import A.B;     // Matches A.B, searches for foo.d
        import C.D.E;   // Matches C, searches for bar/D/E.d
        import A.B.C;   // No match, searches for A/B/C.d
    </pre> </dd> 
<dt><b>-imultilib</b> <i>dir</i></dt> 
<dd>Use <i>dir</i> as a subdirectory of the gcc directory containing target-specific D sources and interfaces.</dd> 
<dt><b>-iprefix</b> <i>prefix</i></dt> 
<dd>Specify <i>prefix</i> as the prefix for the gcc directory containing target-specific D sources and interfaces. If the <i>prefix</i> represents a directory, you should include the final '/'.</dd> 
<dt><b>-nostdinc</b></dt> 
<dd>Do not search the standard system directories for D source and interface files. Only the directories that have been specified with <b>-I</b> options (and the directory of the current file, if appropriate) are searched.</dd>
</dl> <h3>Code Generation</h3>
<p>In addition to the many <b>gcc</b> options controlling code generation, <b>gdc</b> has several options specific to itself.</p>
<dl> 
<dt><b>-H</b></dt> 
<dd>Generates D interface files for all modules being compiled. The compiler determines the output file based on the name of the input file, removes any directory components and suffix, and applies the <i>.di</i> suffix.</dd> 
<dt><b>-Hd</b> <i>dir</i></dt> 
<dd>Same as <b>-H</b>, but writes interface files to directory <i>dir</i>. This option can be used with <b>-Hf</b> <i>file</i> to independently set the output file and directory path.</dd> 
<dt><b>-Hf</b> <i>file</i></dt> 
<dd>Same as <b>-H</b> but writes interface files to <i>file</i>. This option can be used with <b>-Hd</b> <i>dir</i> to independently set the output file and directory path.</dd> 
<dt><b>-M</b></dt> 
<dd>Output the module dependencies of all source files being compiled in a format suitable for <b>make</b>. The compiler outputs one <b>make</b> rule containing the object file name for that source file, a colon, and the names of all imported files.</dd> 
<dt><b>-MM</b></dt> 
<dd>Like <b>-M</b> but does not mention imported modules from the D standard library package directories.</dd> 
<dt><b>-MF</b> <i>file</i></dt> 
<dd>When used with <b>-M</b> or <b>-MM</b>, specifies a <i>file</i> to write the dependencies to. When used with the driver options <b>-MD</b> or <b>-MMD</b>, <b>-MF</b> overrides the default dependency output file.</dd> 
<dt><b>-MG</b></dt> 
<dd>This option is for compatibility with <b>gcc</b>, and is ignored by the compiler.</dd> 
<dt><b>-MP</b></dt> 
<dd>Outputs a phony target for each dependency other than the modules being compiled, causing each to depend on nothing.</dd> 
<dt><b>-MT</b> <i>target</i></dt> 
<dd>Change the <i>target</i> of the rule emitted by dependency generation to be exactly the string you specify. If you want multiple targets, you can specify them as a single argument to <b>-MT</b>, or use multiple <b>-MT</b> options.</dd> 
<dt><b>-MQ</b> <i>target</i></dt> 
<dd>Same as <b>-MT</b>, but it quotes any characters which are special to <b>make</b>.</dd> 
<dt><b>-MD</b></dt> 
<dd>This option is equivalent to <b>-M -MF</b> <i>file</i>. The driver determines <i>file</i> by removing any directory components and suffix from the input file, and then adding a <i>.deps</i> suffix.</dd> 
<dt><b>-MMD</b></dt> 
<dd>Like <b>-MD</b> but does not mention imported modules from the D standard library package directories.</dd> 
<dt><b>-X</b></dt> 
<dd>Output information describing the contents of all source files being compiled in JSON format to a file. The driver determines <i>file</i> by removing any directory components and suffix from the input file, and then adding a <i>.json</i> suffix.</dd> 
<dt><b>-Xf</b> <i>file</i></dt> 
<dd>Same as <b>-X</b>, but writes all JSON contents to the specified <i>file</i>.</dd> 
<dt><b>-fdoc</b></dt> 
<dd>Generates &quot;Ddoc&quot; documentation and writes it to a file. The compiler determines <i>file</i> by removing any directory components and suffix from the input file, and then adding a <i>.html</i> suffix.</dd> 
<dt><b>-fdoc-dir=</b><i>dir</i></dt> 
<dd>Same as <b>-fdoc</b>, but writes documentation to directory <i>dir</i>. This option can be used with <b>-fdoc-file=</b><i>file</i> to independently set the output file and directory path.</dd> 
<dt><b>-fdoc-file=</b><i>file</i></dt> 
<dd>Same as <b>-fdoc</b>, but writes documentation to <i>file</i>. This option can be used with <b>-fdoc-dir=</b><i>dir</i> to independently set the output file and directory path.</dd> 
<dt><b>-fdoc-inc=</b><i>file</i></dt> 
<dd>Specify <i>file</i> as a <i>Ddoc</i> macro file to be read. Multiple <b>-fdoc-inc</b> options can be used, and files are read and processed in the same order.</dd> 
<dt><b>-fdump-c++-spec=</b><i>file</i></dt> 
<dd>For D source files, generate corresponding C++ declarations in <i>file</i>.</dd> 
<dt><b>-fdump-c++-spec-verbose</b></dt> 
<dd>In conjunction with <b>-fdump-c++-spec=</b> above, add comments for ignored declarations in the generated C++ header.</dd> 
<dt><b>-fsave-mixins=</b><i>file</i></dt> 
<dd>Generates code expanded from D &quot;mixin&quot; statements and writes the processed sources to <i>file</i>. This is useful to debug errors in compilation and provides source for debuggers to show when requested.</dd>
</dl> <h3>Warnings</h3>
<p>Warnings are diagnostic messages that report constructions that are not inherently erroneous but that are risky or suggest there is likely to be a bug in the program. Unless <b>-Werror</b> is specified, they do not prevent compilation of the program.</p>
<dl> 
<dt><b>-Wall</b></dt> 
<dd>Turns on all warnings messages. Warnings are not a defined part of the D language, and all constructs for which this may generate a warning message are valid code.</dd> 
<dt><b>-Walloca</b></dt> 
<dd>This option warns on all uses of &quot;alloca&quot; in the source.</dd> 
<dt><b>-Walloca-larger-than=</b><i>n</i></dt> 
<dd>Warn on unbounded uses of alloca, and on bounded uses of alloca whose bound can be larger than <i>n</i> bytes. <b>-Wno-alloca-larger-than</b> disables <b>-Walloca-larger-than</b> warning and is equivalent to <b>-Walloca-larger-than=</b><i>SIZE_MAX</i> or larger.</dd> 
<dt><b>-Wno-builtin-declaration-mismatch</b></dt> 
<dd>Warn if a built-in function is declared with an incompatible signature.</dd> 
<dt><b>-Wcast-result</b></dt> 
<dd>Warn about casts that will produce a null or zero result. Currently this is only done for casting between an imaginary and non-imaginary data type, or casting between a D and C++ class.</dd> 
<dt><b>-Wno-deprecated</b></dt> 
<dd>Do not warn about usage of deprecated features and symbols with &quot;deprecated&quot; attributes.</dd> 
<dt><b>-Werror</b></dt> 
<dd>Turns all warnings into errors.</dd> 
<dt><b>-Wextra</b></dt> 
<dd>This enables some extra warning flags that are not enabled by <b>-Wall</b>. <p><b>-Waddress</b> <b>-Wcast-result</b> <b>-Wmismatched-special-enum</b> <b>-Wunknown-pragmas</b></p> </dd> 
<dt><b>-Wmismatched-special-enum</b></dt> 
<dd>Warn when an enum the compiler recognizes as special is declared with a different size to the built-in type it is representing.</dd> 
<dt><b>-Wspeculative</b></dt> 
<dd>List all error messages from speculative compiles, such as &quot;__traits(compiles, ...)&quot;. This option does not report messages as warnings, and these messages therefore never become errors when the <b>-Werror</b> option is also used.</dd> 
<dt><b>-Wunknown-pragmas</b></dt> 
<dd>Warn when a pragma() is encountered that is not understood by <b>gdc</b>. This differs from <b>-fignore-unknown-pragmas</b> where a pragma that is part of the D language, but not implemented by the compiler, won't get reported.</dd> 
<dt><b>-Wno-varargs</b></dt> 
<dd>Do not warn upon questionable usage of the macros used to handle variable arguments like &quot;va_start&quot;.</dd> 
<dt><b>-fno-ignore-unknown-pragmas</b></dt> 
<dd>Do not recognize unsupported pragmas. Any pragma() encountered that is not part of the D language will result in an error. This option is now deprecated and will be removed in a future release.</dd> 
<dt><b>-fmax-errors=</b><i>n</i></dt> 
<dd>Limits the maximum number of error messages to <i>n</i>, at which point <b>gdc</b> bails out rather than attempting to continue processing the source code. If <i>n</i> is 0 (the default), there is no limit on the number of error messages produced.</dd> 
<dt><b>-fsyntax-only</b></dt> 
<dd>Check the code for syntax errors, but do not actually compile it. This can be used in conjunction with <b>-fdoc</b> or <b>-H</b> to generate files for each module present on the command-line, but no other output file.</dd> 
<dt><b>-ftransition=</b><i>id</i></dt> 
<dd>Report additional information about D language changes identified by <i>id</i>. The following values are supported:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>List information on all D language transitions.</dd> 
<dt><b>complex</b></dt> 
<dd>List all usages of complex or imaginary types.</dd> 
<dt><b>field</b></dt> 
<dd>List all non-mutable fields which occupy an object instance.</dd> 
<dt><b>in</b></dt> 
<dd>List all usages of &quot;in&quot; on parameter.</dd> 
<dt><b>nogc</b></dt> 
<dd>List all hidden GC allocations.</dd> 
<dt><b>templates</b></dt> 
<dd>List statistics on template instantiations.</dd> 
<dt><b>tls</b></dt> 
<dd>List all variables going into thread local storage.</dd>
</dl>  <h3>Options for Linking</h3>
<p>These options come into play when the compiler links object files into an executable output file. They are meaningless if the compiler is not doing a link step.</p>
<dl> 
<dt><b>-defaultlib=</b><i>libname</i></dt> 
<dd>Specify the library to use instead of libphobos when linking. Options specifying the linkage of libphobos, such as <b>-static-libphobos</b> or <b>-shared-libphobos</b>, are ignored.</dd> 
<dt><b>-debuglib=</b><i>libname</i></dt> 
<dd>Specify the debug library to use instead of libphobos when linking. This option has no effect unless the <b>-g</b> option was also given on the command line. Options specifying the linkage of libphobos, such as <b>-static-libphobos</b> or <b>-shared-libphobos</b>, are ignored.</dd> 
<dt><b>-nophoboslib</b></dt> 
<dd>Do not use the Phobos or D runtime library when linking. Options specifying the linkage of libphobos, such as <b>-static-libphobos</b> or <b>-shared-libphobos</b>, are ignored. The standard system libraries are used normally, unless <b>-nostdlib</b> or <b>-nodefaultlibs</b> is used.</dd> 
<dt><b>-shared-libphobos</b></dt> 
<dd>On systems that provide <i>libgphobos</i> and <i>libgdruntime</i> as a shared and a static library, this option forces the use of the shared version. If no shared version was built when the compiler was configured, this option has no effect.</dd> 
<dt><b>-static-libphobos</b></dt> 
<dd>On systems that provide <i>libgphobos</i> and <i>libgdruntime</i> as a shared and a static library, this option forces the use of the static version. If no static version was built when the compiler was configured, this option has no effect.</dd>
</dl> <h3>Developer Options</h3>
<p>This section describes command-line options that are primarily of interest to developers or language tooling.</p>
<dl> 
<dt><b>-fdump-d-original</b></dt> 
<dd>Output the internal front-end AST after the &quot;semantic3&quot; stage. This option is only useful for debugging the GNU D compiler itself.</dd> 
<dt><b>-v</b></dt> 
<dd>Dump information about the compiler language processing stages as the source program is being compiled. This includes listing all modules that are processed through the &quot;parse&quot;, &quot;semantic&quot;, &quot;semantic2&quot;, and &quot;semantic3&quot; stages; all &quot;import&quot; modules and their file paths; and all &quot;function&quot; bodies that are being compiled.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gpl/">gpl</a></b>(7), <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7), <b><a href="/docs/linux/man/7-fsf-funding/">fsf-funding</a></b>(7), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) and the Info entries for <i>gdc</i> and <i>gcc</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is included in the man page <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7).</p>
