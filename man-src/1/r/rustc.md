---

title: "rustc(1)"
name: "rustc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rustc/"
description: "rustc – The Rust compiler"
---

<p>rustc – The Rust compiler</p> <h2>SYNOPSIS</h2>
<pre><code>rustc [OPTIONS] INPUT</code></pre><h2>DESCRIPTION</h2>
<p>This program is a compiler for the Rust language, available at https://www.rust-lang.org.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--cfg</b> <i>SPEC</i></dt> 
<dd>Configure the compilation environment.</dd> 
<dt><b>-L</b> [<i>KIND</i>=]<i>PATH</i></dt> 
<dd>Add a directory to the library search path. The optional <i>KIND</i> can be one of:</dd>
</dl> <dl> 
<dt><b>dependency</b></dt> 
<dd>only lookup transitive dependencies here</dd> 
<dt><b>crate</b></dt> 
<dd>only lookup local `extern crate` directives here</dd> 
<dt><b>native</b></dt> 
<dd>only lookup native libraries here</dd> 
<dt><b>framework</b></dt> 
<dd>only look for OSX frameworks here</dd> 
<dt><b>all</b></dt> 
<dd>look for anything here (the default)</dd>
</dl> <dl> 
<dt><b>-l</b> [<i>KIND</i>=]<i>NAME</i></dt> 
<dd>Link the generated crate(s) to the specified library <i>NAME</i>. The optional <i>KIND</i> can be one of <i>static</i>, <i>dylib</i>, or <i>framework</i>. If omitted, <i>dylib</i> is assumed.</dd> 
<dt><b>--crate-type</b> [bin|lib|rlib|dylib|cdylib|staticlib|proc-macro]</dt> 
<dd>Comma separated list of types of crates for the compiler to emit.</dd> 
<dt><b>--crate-name</b> <i>NAME</i></dt> 
<dd>Specify the name of the crate being built.</dd> 
<dt><b>--emit</b> [asm|llvm-bc|llvm-ir|obj|metadata|link|dep-info|mir][=<i>PATH</i>]</dt> 
<dd>Configure the output that <b>rustc</b> will produce. Each emission may also have an optional explicit output <i>PATH</i> specified for that particular emission kind. This path takes precedence over the <b>-o</b> option.</dd> 
<dt><b>--print</b> [crate-name|file-names|sysroot|target-libdir|cfg|target-list|target-cpus|target-features|relocation-models|code-models|tls-models|target-spec-json|native-static-libs|stack-protector-strategies|link-args]</dt> 
<dd>Comma separated list of compiler information to print on stdout.</dd> 
<dt><b>-g</b></dt> 
<dd>Equivalent to <i>-C debuginfo=2</i>.</dd> 
<dt><b>-O</b></dt> 
<dd>Equivalent to <i>-C opt-level=2</i>.</dd> 
<dt><b>-o</b> <i>FILENAME</i></dt> 
<dd>Write output to <i>FILENAME</i>. Ignored if multiple <i>--emit</i> outputs are specified which don't have an explicit path otherwise.</dd> 
<dt><b>--out-dir</b> <i>DIR</i></dt> 
<dd>Write output to compiler‐chosen filename in <i>DIR</i>. Ignored if <i>-o</i> is specified. Defaults to the current directory.</dd> 
<dt><b>--explain</b> <i>OPT</i></dt> 
<dd>Provide a detailed explanation of an error message.</dd> 
<dt><b>--test</b></dt> 
<dd>Build a test harness.</dd> 
<dt><b>--target</b> <i>TARGET</i></dt> 
<dd>Target tuple for which the code is compiled. This option defaults to the host’s target tuple. The target tuple has the general format &lt;arch&gt;&lt;sub&gt;-&lt;vendor&gt;-&lt;sys&gt;-&lt;abi&gt;, where:</dd>
</dl> <dl> 
<dt><b>&lt;arch&gt;</b></dt> 
<dd>x86, arm, thumb, mips, etc.</dd> 
<dt><b>&lt;sub&gt;</b></dt> 
<dd>for example on ARM: v5, v6m, v7a, v7m, etc.</dd> 
<dt><b>&lt;vendor&gt;</b></dt> 
<dd>pc, apple, nvidia, ibm, etc.</dd> 
<dt><b>&lt;sys&gt;</b></dt> 
<dd>none, linux, win32, darwin, cuda, etc.</dd> 
<dt><b>&lt;abi&gt;</b></dt> 
<dd>eabi, gnu, android, macho, elf, etc.</dd>
</dl> <dl> 
<dt><b>-W help</b></dt> 
<dd>Print 'lint' options and default settings.</dd> 
<dt><b>-W</b> <i>OPT</i>, <b>--warn</b> <i>OPT</i></dt> 
<dd>Set lint warnings.</dd> 
<dt><b>-A</b> <i>OPT</i>, <b>--allow</b> <i>OPT</i></dt> 
<dd>Set lint allowed.</dd> 
<dt><b>-D</b> <i>OPT</i>, <b>--deny</b> <i>OPT</i></dt> 
<dd>Set lint denied.</dd> 
<dt><b>-F</b> <i>OPT</i>, <b>--forbid</b> <i>OPT</i></dt> 
<dd>Set lint forbidden.</dd> 
<dt><b>-C</b> <i>FLAG</i>[=<i>VAL</i>], <b>--codegen</b> <i>FLAG</i>[=<i>VAL</i>]</dt> 
<dd>Set a codegen‐related flag to the value specified. Use <i>-C help</i> to print available flags. See CODEGEN OPTIONS below.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use verbose output.</dd> 
<dt><b>--remap-path-prefix</b> <i>from</i>=<i>to</i></dt> 
<dd>Remap source path prefixes in all output, including compiler diagnostics, debug information, macro expansions, etc. The <i>from</i>=<i>to</i> parameter is scanned from right to left, so <i>from</i> may contain '=', but <i>to</i> may not. <p>This is useful for normalizing build products, for example by removing the current directory out of pathnames emitted into the object files. The replacement is purely textual, with no consideration of the current system's pathname syntax. For example <i>--remap-path-prefix foo=bar</i> will match <b>foo/lib.rs</b> but not <b>./foo/lib.rs</b>.</p> </dd> 
<dt><b>--extern</b> <i>NAME</i>=<i>PATH</i></dt> 
<dd>Specify where an external rust library is located. These should match <i>extern</i> declarations in the crate's source code.</dd> 
<dt><b>--sysroot</b> <i>PATH</i></dt> 
<dd>Override the system root.</dd> 
<dt><b>-Z</b> <i>FLAG</i></dt> 
<dd>Set unstable / perma-unstable options. Use <i>-Z help</i> to print available options.</dd> 
<dt><b>--color</b> auto|always|never</dt> 
<dd>Configure coloring of output:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>colorize, if output goes to a tty (default);</dd> 
<dt><b>always</b></dt> 
<dd>always colorize output;</dd> 
<dt><b>never</b></dt> 
<dd>never colorize output.</dd>
</dl>  <h2>CODEGEN OPTIONS</h2>
<dl> 
<dt><b>linker</b>=<i>/path/to/cc</i></dt> 
<dd>Path to the linker utility to use when linking libraries, executables, and objects.</dd> 
<dt><b>link-args</b>='<i>-flag1 -flag2</i>'</dt> 
<dd>A space‐separated list of extra arguments to pass to the linker when the linker is invoked.</dd> 
<dt><b>lto</b></dt> 
<dd>Perform LLVM link‐time optimizations.</dd> 
<dt><b>target-cpu</b>=<i>help</i></dt> 
<dd>Selects a target processor. If the value is 'help', then a list of available CPUs is printed.</dd> 
<dt><b>target-feature</b>='<i>+feature1</i>,<i>-feature2</i>'</dt> 
<dd>A comma‐separated list of features to enable or disable for the target. A preceding '+' enables a feature while a preceding '-' disables it. Available features can be discovered through <i>llc -mcpu=help</i>.</dd> 
<dt><b>passes</b>=<i>val</i></dt> 
<dd>A space‐separated list of extra LLVM passes to run. A value of 'list' will cause <b>rustc</b> to print all known passes and exit. The passes specified are appended at the end of the normal pass manager.</dd> 
<dt><b>llvm-args</b>='<i>-arg1</i> <i>-arg2</i>'</dt> 
<dd>A space‐separated list of arguments to pass through to LLVM.</dd> 
<dt><b>save-temps</b></dt> 
<dd>If specified, the compiler will save more files (.bc, .o, .no-opt.bc) generated throughout compilation in the output directory.</dd> 
<dt><b>rpath</b></dt> 
<dd>If specified, then the rpath value for dynamic libraries will be set in either dynamic library or executable outputs.</dd> 
<dt><b>no-prepopulate-passes</b></dt> 
<dd>Suppresses pre‐population of the LLVM pass manager that is run over the module.</dd> 
<dt><b>no-vectorize-loops</b></dt> 
<dd>Suppresses running the loop vectorization LLVM pass, regardless of optimization level.</dd> 
<dt><b>no-vectorize-slp</b></dt> 
<dd>Suppresses running the LLVM SLP vectorization pass, regardless of optimization level.</dd> 
<dt><b>soft-float</b></dt> 
<dd>Generates software floating point library calls instead of hardware instructions.</dd> 
<dt><b>prefer-dynamic</b></dt> 
<dd>Prefers dynamic linking to static linking.</dd> 
<dt><b>no-integrated-as</b></dt> 
<dd>Force usage of an external assembler rather than LLVM's integrated one.</dd> 
<dt><b>no-redzone</b></dt> 
<dd>Disable the use of the redzone.</dd> 
<dt><b>relocation-model</b>=[pic,static,dynamic-no-pic]</dt> 
<dd>The relocation model to use. (Default: <i>pic</i>)</dd> 
<dt><b>code-model</b>=[small,kernel,medium,large]</dt> 
<dd>Choose the code model to use.</dd> 
<dt><b>metadata</b>=<i>val</i></dt> 
<dd>Metadata to mangle symbol names with.</dd> 
<dt><b>extra-filename</b>=<i>val</i></dt> 
<dd>Extra data to put in each output filename.</dd> 
<dt><b>codegen-units</b>=<i>n</i></dt> 
<dd>Divide crate into <i>n</i> units to optimize in parallel.</dd> 
<dt><b>remark</b>=<i>val</i></dt> 
<dd>Print remarks for these optimization passes (space separated, or &quot;all&quot;).</dd> 
<dt><b>no-stack-check</b></dt> 
<dd>Disable checks for stack exhaustion (a memory‐safety hazard!).</dd> 
<dt><b>debuginfo</b>=<i>val</i></dt> 
<dd>Debug info emission level:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>no debug info;</dd> 
<dt><b>1</b></dt> 
<dd>line‐tables only (for stacktraces and breakpoints);</dd> 
<dt><b>2</b></dt> 
<dd>full debug info with variable and type information.</dd>
</dl> <dl> 
<dt><b>opt-level</b>=<i>VAL</i></dt> 
<dd>Optimize with possible levels 0–3, s (optimize for size), or z (for minimal size)  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Some of these affect only test harness programs (generated via rustc --test); others affect all programs which link to the Rust standard library.</p>

<dl> 
<dt><b>RUST_TEST_THREADS</b></dt> 
<dd>The test framework Rust provides executes tests in parallel. This variable sets the maximum number of threads used for this purpose. This setting is overridden by the --test-threads option.  </dd> 
<dt><b>RUST_TEST_NOCAPTURE</b></dt> 
<dd>If set to a value other than &quot;0&quot;, a synonym for the --nocapture flag.  </dd> 
<dt><b>RUST_MIN_STACK</b></dt> 
<dd>Sets the minimum stack size for new threads.  </dd> 
<dt><b>RUST_BACKTRACE</b></dt> 
<dd>If set to a value different than &quot;0&quot;, produces a backtrace in the output of a program which panics.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To build an executable from a source file with a main function: <br/> $ rustc -o hello hello.rs</p>
<p>To build a library from a source file: <br/> $ rustc --crate-type=lib hello-lib.rs</p>
<p>To build either with a crate (.rs) file: <br/> $ rustc hello.rs</p>
<p>To build an executable with debug info: <br/> $ rustc -g -o hello hello.rs</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rustdoc/">rustdoc</a></b>(1)</p>
 <h2>BUGS</h2>
<p>See https://github.com/rust-lang/rust/issues for issues.</p>
 <h2>AUTHOR</h2>
<p>See https://github.com/rust-lang/rust/graphs/contributors or use `git log --all --format='%cN &lt;%cE&gt;' | sort -u` in the rust source distribution.</p>
 <h2>COPYRIGHT</h2>
<p>This work is dual‐licensed under Apache 2.0 and MIT terms. See <i>COPYRIGHT</i> file in the rust source distribution.</p>
