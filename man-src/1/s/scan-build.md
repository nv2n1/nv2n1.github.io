---

title: "scan-build(1)"
name: "scan-build"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan-build/"
description: "scan-build – Clang static analyzer"
---

<p><code>scan-build</code> – Clang static analyzer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scan-build</code></td> <td>[<code>-ohkvV</code>] [<code>-analyze-headers</code>] [<code>-enable-checker</code> [<var>checker_name</var>]] [<code>-disable-checker</code> [<var>checker_name</var>]] [<code>--help</code>] [<code>--help-checkers</code>] [<code>--html-title</code> [<var>=title</var>]] [<code>--keep-going</code>] [<code>-plist</code>] [<code>-plist-html</code>] [<code>--status-bugs</code>] [<code>--use-c++</code> [<var>=compiler_path</var>]] [<code>--use-cc</code> [<var>=compiler_path</var>]] [<code>--view</code>] [<code>-constraints</code> [<var>model</var>]] [<code>-maxloop</code> <var>N</var>] [<code>-no-failure-reports</code>] [<code>-stats</code>] [<code>-store</code> [<var>model</var>]] <var>build_command</var> [build_options]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>scan-build</code> is a Perl script that invokes the Clang static analyzer. Options used by <code>scan-build</code> or by the analyzer appear first, followed by the <var>build_command</var> and any <var>build_options</var> normally used to build the target system.</p>
<p>The static analyzer employs a long list of checking algorithms, see CHECKERS. Output can be written in standard <code>.plist</code> and/or HTML format.</p>
<p>The following options are supported:</p>
<dl> 
<dt><code>-analyze-headers</code></dt> 
<dd>Also analyze functions in #included files.</dd> 
<dt><code>-enable-checker</code> <var>checker_name</var>, <code>-disable-checker</code> <var>checker_name</var></dt> 
<dd>Enable/disable <var>checker_name</var>. See CHECKERS.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this message.</dd> 
<dt><code>--help-checkers</code></dt> 
<dd>List default checkers, see CHECKERS.</dd> 
<dt><code>--html-title</code>[=<var>title</var>]</dt> 
<dd>Specify the title used on generated HTML pages. A default title is generated if <var>title</var> is not specified.</dd> 
<dt><code>-k</code>, <code>--keep-going</code></dt> 
<dd>Add a “keep on going” option to <var>build_command</var>. Currently supports make and xcodebuild. This is a convenience option; one can specify this behavior directly using build options.</dd> 
<dt><code>-o</code></dt> 
<dd>Target directory for HTML report files. Subdirectories will be created as needed to represent separate invocations of the analyzer. If this option is not specified, a directory is created in /tmp (TMPDIR on Mac OS X) to store the reports.</dd> 
<dt><code>-plist</code></dt> 
<dd>Output the results as a set of <code>.plist</code> files. (By default the output of <code>scan-build</code> is a set of HTML files.)</dd> 
<dt><code>-plist-html</code></dt> 
<dd>Output the results as a set of HTML and .plist files</dd> 
<dt><code>--status-bugs</code></dt> 
<dd>Set exit status to 1 if it found potential bugs and 0 otherwise. By default the exit status of <code>scan-build</code> is that returned by <var>build_command</var>.</dd> 
<dt><code>--use-c++</code>[=<var>compiler_path</var>]</dt> 
<dd>Guess the default compiler for your C++ and Objective-C++ code. Use this option to specify an alternate compiler.</dd> 
<dt><code>--use-cc</code>[=<var>compiler_path</var>]</dt> 
<dd>Guess the default compiler for your C and Objective-C code. Use this option to specify an alternate compiler.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose output from <code>scan-build</code> and the analyzer. A second and third <var>v</var> increases verbosity.</dd> 
<dt><code>-V</code>, <code>--view</code></dt> 
<dd>View analysis results in a web browser when the build completes.</dd> 
<dt><code>-constraints</code> [<var>model</var>]</dt> 
<dd>Specify the constraint engine used by the analyzer. By default the ‘<code>range</code>’ model is used. Specifying ‘<code>basic</code>’ uses a simpler, less powerful constraint model used by checker-0.160 and earlier.</dd> 
<dt><code>-maxloop</code> <var>N</var></dt> 
<dd>Specify the number of times a block can be visited before giving up. Default is 4. Increase for more comprehensive coverage at a cost of speed.</dd> 
<dt><code>-no-failure-reports</code></dt> 
<dd>Do not create a ‘<code>failures</code>’ subdirectory that includes analyzer crash reports and preprocessed source files.</dd> 
<dt><code>-stats</code></dt> 
<dd>Generates visitation statistics for the project being analyzed.</dd> 
<dt><code>-store</code> [<var>model</var>]</dt> 
<dd>Specify the store model used by the analyzer. By default, the ‘<code>region</code>’ store model is used. ‘<code>region</code>’ specifies a field- sensitive store model. Users can also specify ‘<code>basic</code>’ which is far less precise but can more quickly analyze code. ‘<code>basic</code>’ was the default store model for checker-0.221 and earlier.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>scan-build</code> returns the value returned by <var>build_command</var> unless <code>--status-bugs</code> or <code>--keep-going</code> is used.</p> <h2>CHECKERS</h2>
<p>The checkers listed below may be enabled/disabled using the <code>-enable-checker</code> and <code>-disable-checker</code> options. A default group of checkers is run unless explicitly disabled. Exactly which checkers constitute the default group is a function of the operating system in use; they are listed with <code>--help-checkers</code>.</p>
<dl> 
<dt>core.AdjustedReturnValue</dt> 
<dd>Check to see if the return value of a function call is different than the caller expects (e.g., from calls through function pointers).</dd> 
<dt>core.AttributeNonNull</dt> 
<dd>Check for null pointers passed as arguments to a function whose arguments are marked with the ‘<code>nonnull</code>’ attribute.</dd> 
<dt>core.CallAndMessage</dt> 
<dd>Check for logical errors for function calls and Objective-C message expressions (e.g., uninitialized arguments, null function pointers).</dd> 
<dt>core.DivideZero</dt> 
<dd>Check for division by zero.</dd> 
<dt>core.NullDereference</dt> 
<dd>Check for dereferences of null pointers.</dd> 
<dt>core.StackAddressEscape</dt> 
<dd>Check that addresses to stack memory do not escape the function.</dd> 
<dt>core.UndefinedBinaryOperatorResult</dt> 
<dd>Check for undefined results of binary operators.</dd> 
<dt>core.VLASize</dt> 
<dd>Check for declarations of VLA of undefined or zero size.</dd> 
<dt>core.builtin.BuiltinFunctions</dt> 
<dd>Evaluate compiler builtin functions, e.g. <code>alloca</code>().</dd> 
<dt>core.builtin.NoReturnFunctions</dt> 
<dd>Evaluate ‘<code>panic</code>’ functions that are known to not return to the caller.</dd> 
<dt>core.uninitialized.ArraySubscript</dt> 
<dd>Check for uninitialized values used as array subscripts.</dd> 
<dt>core.uninitialized.Assign</dt> 
<dd>Check for assigning uninitialized values.</dd> 
<dt>core.uninitialized.Branch</dt> 
<dd>Check for uninitialized values used as branch conditions.</dd> 
<dt>core.uninitialized.CapturedBlockVariable</dt> 
<dd>Check for blocks that capture uninitialized values.</dd> 
<dt>core.uninitialized.UndefReturn</dt> 
<dd>Check for uninitialized values being returned to the caller.</dd> 
<dt>deadcode.DeadStores</dt> 
<dd>Check for values stored to variables that are never read afterwards.</dd> 
<dt>debug.DumpCFG</dt> 
<dd>Display Control-Flow Graphs.</dd> 
<dt>debug.DumpCallGraph</dt> 
<dd>Display Call Graph.</dd> 
<dt>debug.DumpDominators</dt> 
<dd>Print the dominance tree for a given Control-Flow Graph.</dd> 
<dt>debug.DumpLiveVars</dt> 
<dd>Print results of live variable analysis.</dd> 
<dt>debug.Stats</dt> 
<dd>Emit warnings with analyzer statistics.</dd> 
<dt>debug.TaintTest</dt> 
<dd>Mark tainted symbols as such.</dd> 
<dt>debug.ViewCFG</dt> 
<dd>View Control-Flow Graphs using <code>GraphViz</code>.</dd> 
<dt>debug.ViewCallGraph</dt> 
<dd>View Call Graph using <code>GraphViz</code>.</dd> 
<dt>llvm.Conventions</dt> 
<dd>Check code for LLVM codebase conventions.</dd> 
<dt>osx.API</dt> 
<dd>Check for proper uses of various Mac OS X APIs.</dd> 
<dt>osx.AtomicCAS</dt> 
<dd>Evaluate calls to <var>OSAtomic</var> functions.</dd> 
<dt>osx.SecKeychainAPI</dt> 
<dd>Check for proper uses of Secure Keychain APIs.</dd> 
<dt>osx.cocoa.AtSync</dt> 
<dd>Check for null pointers used as mutexes for @synchronized.</dd> 
<dt>osx.cocoa.ClassRelease</dt> 
<dd>Check for sending ‘<code>retain</code>’, ‘<code>release,</code>’ or ‘<code>autorelease</code>’ directly to a Class.</dd> 
<dt>osx.cocoa.IncompatibleMethodTypes</dt> 
<dd>Warn about Objective-C method signatures with type incompatibilities.</dd> 
<dt>osx.cocoa.NSAutoreleasePool</dt> 
<dd>Warn for suboptimal uses of <var>NSAutoreleasePool</var> in Objective-C GC mode.</dd> 
<dt>osx.cocoa.NSError</dt> 
<dd>Check usage of NSError** parameters.</dd> 
<dt>osx.cocoa.NilArg</dt> 
<dd>Check for prohibited nil arguments to Objective-C method calls.</dd> 
<dt>osx.cocoa.RetainCount</dt> 
<dd>Check for leaks and improper reference count management.</dd> 
<dt>osx.cocoa.SelfInit</dt> 
<dd>Check that ‘<code>self</code>’ is properly initialized inside an initializer method.</dd> 
<dt>osx.cocoa.UnusedIvars</dt> 
<dd>Warn about private ivars that are never used.</dd> 
<dt>osx.cocoa.VariadicMethodTypes</dt> 
<dd>Check for passing non-Objective-C types to variadic methods that expect only Objective-C types.</dd> 
<dt>osx.coreFoundation.CFError</dt> 
<dd>Check usage of CFErrorRef* parameters.</dd> 
<dt>osx.coreFoundation.CFNumber</dt> 
<dd>Check for proper uses of <code>CFNumberCreate</code>().</dd> 
<dt>osx.coreFoundation.CFRetainRelease</dt> 
<dd>Check for null arguments to <code>CFRetain</code>(), <code>CFRelease</code>(), and <code>CFMakeCollectable</code>().</dd> 
<dt>osx.coreFoundation.containers.OutOfBounds</dt> 
<dd>Checks for index out-of-bounds when using the <var>CFArray</var> API.</dd> 
<dt>osx.coreFoundation.containers.PointerSizedValues</dt> 
<dd>Warns if <var>CFArray</var>, <var>CFDictionary</var>, or <var>CFSet</var> are created with non-pointer-size values.</dd> 
<dt>security.FloatLoopCounter</dt> 
<dd>Warn on using a floating point value as a loop counter (CERT: FLP30-C, FLP30-CPP).</dd> 
<dt>security.insecureAPI.UncheckedReturn</dt> 
<dd>Warn on uses of functions whose return values must be always checked.</dd> 
<dt>security.insecureAPI.getpw</dt> 
<dd>Warn on uses of <code>getpw</code>().</dd> 
<dt>security.insecureAPI.gets</dt> 
<dd>Warn on uses of <code>gets</code>().</dd> 
<dt>security.insecureAPI.mkstemp</dt> 
<dd>Warn when <code>mkstemp</code>() is passed fewer than 6 X's in the format string.</dd> 
<dt>security.insecureAPI.mktemp</dt> 
<dd>Warn on uses of <code>mktemp</code>().</dd> 
<dt>security.insecureAPI.rand</dt> 
<dd>Warn on uses of <code>rand</code>(), <code>random</code>(), and related functions.</dd> 
<dt>security.insecureAPI.strcpy</dt> 
<dd>Warn on uses of <code>strcpy</code>() and <code>strcat</code>().</dd> 
<dt>security.insecureAPI.vfork</dt> 
<dd>Warn on uses of <code>vfork</code>().</dd> 
<dt>unix.API</dt> 
<dd>Check calls to various UNIX/Posix functions.</dd> 
<dt>unix.Malloc</dt> 
<dd>Check for memory leaks, double free, and use-after-free.</dd> 
<dt>unix.cstring.BadSizeArg</dt> 
<dd>Check the size argument passed into C string functions for common erroneous patterns.</dd> 
<dt>unix.cstring.NullArg</dt> 
<dd>Check for null pointers being passed as arguments to C string functions.</dd>
</dl> <h2>EXAMPLE</h2>
<p><code>scan-build -o /tmp/myhtmldir make -j4</code></p>
<p>The above example causes analysis reports to be deposited into a subdirectory of /tmp/myhtmldir and to run <code>make</code> with the <code>-j4</code> option. A different subdirectory is created each time <code>scan-build</code> analyzes a project. The analyzer should support most parallel builds, but not distributed builds.</p> <h2>AUTHORS</h2>
<p><code>scan-build</code> was written by Ted Kremenek. Documentation contributed by <br/> James K. Lowden ⟨jklowden@schemamania.org⟩.</p>
