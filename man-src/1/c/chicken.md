---

title: "chicken(1)"
name: "chicken"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chicken/"
description: "chicken – A Scheme-to-C translator"
---

<p><code>chicken</code> – A Scheme-to-C translator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chicken</code></td> <td>[<var>OPTION ...</var>] [<var>FILENAME ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>chicken</code> is a compiler and interpreter for the programming language Scheme supporting most of the features as described in the Revised^5 Report on the Algorithmic Language Scheme. The <code>chicken</code> program is the basic Scheme-to-C translator used in this system. For a more convenient interface, see <a href="/docs/linux/man/1-csc/">csc</a>(1).</p>
<p><var>FILENAME</var> should be a complete source file name with extension, or “-” for standard input. <var>OPTION</var> may be one of the following:</p>
<p>General options:</p>
<dl> 
<dt><code>-help</code></dt> 
<dd>Display usage and exit.</dd> 
<dt><code>-version</code></dt> 
<dd>Display compiler version and exit.</dd> 
<dt><code>-release</code></dt> 
<dd>Print release number and exit.</dd> 
<dt><code>-verbose</code></dt> 
<dd>Display information on compilation progress.</dd>
</dl>
<p>File and pathname options:</p>
<dl> 
<dt><code>-output-file</code> <var>FILENAME</var></dt> 
<dd>Specifies output-filename, default is “out.c”.</dd> 
<dt><code>-include-path</code> <var>PATHNAME</var></dt> 
<dd>Specifies alternative path for included files.</dd> 
<dt><code>-to-stdout</code></dt> 
<dd>Write compiled file to stdout instead of file.</dd>
</dl>
<p>Language options:</p>
<dl> 
<dt><code>-feature</code> <var>SYMBOL</var></dt> 
<dd>Register feature identifier.</dd> 
<dt><code>-no-feature</code> <var>SYMBOL</var></dt> 
<dd>Disable built-in feature identifier.</dd>
</dl>
<p>Syntax related options:</p>
<dl> 
<dt><code>-case-insensitive</code></dt> 
<dd>Don't preserve case of read symbols.</dd> 
<dt><code>-keyword-style</code> <var>STYLE</var></dt> 
<dd>Allow alternative keyword syntax (prefix, suffix or none).</dd> 
<dt><code>-no-parentheses-synonyms</code></dt> 
<dd>Disables list delimiter synonyms.</dd> 
<dt><code>-no-symbol-escape</code></dt> 
<dd>Disables support for escaped symbols.</dd> 
<dt><code>-r5rs-syntax</code></dt> 
<dd>Disables the CHICKEN extensions to R5RS syntax.</dd> 
<dt><code>-compile-syntax</code></dt> 
<dd>Macros are made available at run-time.</dd> 
<dt><code>-emit-import-library</code> <var>MODULE</var></dt> 
<dd>Write compile-time module information into separate file.</dd> 
<dt><code>-emit-all-import-libraries</code></dt> 
<dd>Emit import-libraries for all defined modules.</dd> 
<dt><code>-no-compiler-syntax</code></dt> 
<dd>Disable expansion of compiler-macros.</dd> 
<dt><code>-module</code> <var>NAME</var></dt> 
<dd>Wrap compiled code in module of the given name.</dd> 
<dt><code>-module-registration</code></dt> 
<dd>Always generate module registration code, even when import libraries are emitted.</dd> 
<dt><code>-no-module-registration</code></dt> 
<dd>Do not generate module registration code. Overrides <code>-module-registration</code>.</dd>
</dl>
<p>Translation options:</p>
<dl> 
<dt><code>-explicit-use</code></dt> 
<dd>Do not use units ‘library’ and ‘eval’ by default.</dd> 
<dt><code>-static</code></dt> 
<dd>Link extensions statically.</dd> 
<dt><code>-check-syntax</code></dt> 
<dd>Stop compilation after macro-expansion.</dd> 
<dt><code>-analyze-only</code></dt> 
<dd>Stop compilation after first analysis pass.</dd>
</dl>
<p>Debugging options:</p>
<dl> 
<dt><code>-no-warnings</code></dt> 
<dd>Disable warnings.</dd> 
<dt><code>-debug-level</code> <var>NUMBER</var></dt> 
<dd>Set level of available debugging information.</dd> 
<dt><code>-no-trace</code></dt> 
<dd>Disable tracing information.</dd> 
<dt><code>-profile</code></dt> 
<dd>Executable emits profiling information.</dd> 
<dt><code>-profile-name</code> <var>FILENAME</var></dt> 
<dd>Name of the generated profile information file.</dd> 
<dt><code>-accumulate-profile</code></dt> 
<dd>Executable emits profiling information in append mode.</dd> 
<dt><code>-no-lambda-info</code></dt> 
<dd>Omit additional procedure-information.</dd> 
<dt><code>-types</code> <var>FILENAME</var></dt> 
<dd>Load additional type database.</dd> 
<dt><code>-emit-types-file</code> <var>FILENAME</var></dt> 
<dd>Write type-declaration information into file.</dd>
</dl>
<p>Optimization options:</p>
<dl> 
<dt><code>-optimize-level</code> <var>NUMBER</var></dt> 
<dd>Enable certain sets of optimization options.</dd> 
<dt><code>-optimize-leaf-routines</code></dt> 
<dd>Enable leaf routine optimization.</dd> 
<dt><code>-no-usual-integrations</code></dt> 
<dd>Standard procedures may be redefined.</dd> 
<dt><code>-unsafe</code></dt> 
<dd>Disable all safety checks.</dd> 
<dt><code>-local</code></dt> 
<dd>Assume globals are only modified in current file.</dd> 
<dt><code>-block</code></dt> 
<dd>Enable block-compilation.</dd> 
<dt><code>-disable-interrupts</code></dt> 
<dd>Disable interrupts in compiled code.</dd> 
<dt><code>-fixnum-arithmetic</code></dt> 
<dd>Assume all numbers are fixnums.</dd> 
<dt><code>-disable-stack-overflow-checks</code></dt> 
<dd>Disables detection of stack-overflows.</dd> 
<dt><code>-inline</code></dt> 
<dd>Enable inlining.</dd> 
<dt><code>-inline-limit</code> <var>LIMIT</var></dt> 
<dd>Set inlining threshold.</dd> 
<dt><code>-inline-global</code></dt> 
<dd>Enable cross-module inlining.</dd> 
<dt><code>-specialize</code></dt> 
<dd>Perform type-based specialization of primitive calls.</dd> 
<dt><code>-emit-inline-file</code> <var>FILENAME</var></dt> 
<dd>Generate file with globally inlinable procedures (implies <code>-inline</code> <code>-local</code>).</dd> 
<dt><code>-consult-inline-file</code> <var>FILENAME</var></dt> 
<dd>Explicitly load inline file.</dd> 
<dt><code>-no-argc-checks</code></dt> 
<dd>Disable argument count checks.</dd> 
<dt><code>-no-bound-checks</code></dt> 
<dd>Disable bound variable checks.</dd> 
<dt><code>-no-procedure-checks</code></dt> 
<dd>Disable procedure call checks.</dd> 
<dt><code>-no-procedure-checks-for-usual-bindings</code></dt> 
<dd>Disable procedure call checks only for usual bindings.</dd> 
<dt><code>-no-procedure-checks-for-toplevel-bindings</code></dt> 
<dd>Disable procedure call checks for toplevel bindings.</dd> 
<dt><code>-strict-types</code></dt> 
<dd>Assume variable do not change their type.</dd> 
<dt><code>-clustering</code></dt> 
<dd>Combine groups of local procedures into dispatch loop.</dd> 
<dt><code>-lfa2</code></dt> 
<dd>Perform additional lightweight flow-analysis pass.</dd> 
<dt><code>-unroll-limit</code> <var>LIMIT</var></dt> 
<dd>Specifies inlining limit for self-recursive calls.</dd>
</dl>
<p>Configuration options:</p>
<dl> 
<dt><code>-unit</code> <var>NAME</var></dt> 
<dd>Compile file as a library unit.</dd> 
<dt><code>-uses</code> <var>NAME</var></dt> 
<dd>Declare library unit as used.</dd> 
<dt><code>-heap-size</code> <var>NUMBER</var></dt> 
<dd>Specifies heap-size of compiled executable.</dd> 
<dt><code>-nursery</code> <var>NUMBER</var> <code>-stack-size</code> <var>NUMBER</var></dt> 
<dd>Specifies nursery size of compiled executable.</dd> 
<dt><code>-extend</code> <var>FILENAME</var></dt> 
<dd>Load file before compilation commences.</dd> 
<dt><code>-prelude</code> <var>EXPRESSION</var></dt> 
<dd>Add expression to front of source file.</dd> 
<dt><code>-postlude</code> <var>EXPRESSION</var></dt> 
<dd>Add expression to end of source file.</dd> 
<dt><code>-prologue</code> <var>FILENAME</var></dt> 
<dd>Include file before main source file.</dd> 
<dt><code>-epilogue</code> <var>FILENAME</var></dt> 
<dd>Include file after main source file.</dd> 
<dt><code>-dynamic</code></dt> 
<dd>Compile as dynamically loadable code.</dd> 
<dt><code>-require-extension</code> <var>NAME</var></dt> 
<dd>Require and import extension <var>NAME</var>.</dd> 
<dt><code>-emit-link-file</code> <var>FILENAME</var></dt> 
<dd>Write a list of statically linked extensions to <var>FILENAME</var>, used for identifying the static objects that need to be linked to an executable.</dd>
</dl>
<p>Obscure options:</p>
<dl> 
<dt><code>-debug</code> <var>MODES</var></dt> 
<dd>Display debugging output for the given modes.</dd> 
<dt><code>-raw</code></dt> 
<dd>Do not generate implicit init- and exit code.</dd> 
<dt><code>-emit-external-prototypes-first</code></dt> 
<dd>Emit prototypes for callbacks before foreign declarations.</dd> 
<dt><code>-regenerate-import-libraries</code></dt> 
<dd>Always emit import libraries, even when their contents haven't changed. The default behaviour is to preserve existing import libraries.</dd> 
<dt><code>-ignore-repository</code></dt> 
<dd>Do not refer to repository for extensions.</dd> 
<dt><code>-setup-mode</code></dt> 
<dd>Prefer the current directory when locating extensions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables change the behaviour of <code>chicken</code>:</p>
<dl> 
<dt><code>CHICKEN_INCLUDE_PATH</code></dt> 
<dd>Contains one or more pathnames where the compiler should additionally look for include-files, separated by ‘;’ characters.</dd> 
<dt><code>CHICKEN_OPTIONS</code></dt> 
<dd>Holds a string of default compiler options that should apply to every invocation of <code>chicken</code>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>chicken</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-chicken-install/">chicken-install</a>(1), <a href="/docs/linux/man/1-chicken-uninstall/">chicken-uninstall</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>
