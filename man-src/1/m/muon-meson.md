---
title: "muon-meson(1)"
name: "muon-meson"
section: "1"
letter: "m"
url: "/docs/linux/man/1-muon-meson/"
description: "muon – a meson-compatible build system"
---

<p>muon – a meson-compatible build system</p> <h2>SYNOPSIS</h2>
<p>muon [-vh] [-C &lt;chdir&gt;] &lt;command&gt; [&lt;args&gt;]</p><p>muon setup [-D[subproject:]option=value...] build cd build &lt;invoke backend build tool&gt; muon test [options] muon install [options]</p><h2>DESCRIPTION</h2>
<p><b>muon</b> interprets <i>source files</i> written in the <i>meson dsl</i> and produces <i>buildfiles</i> for a backend.</p>
<p>When building <b>meson</b> projects with <b>muon</b>, you typically first start by running the <b>setup</b> command in the project root. This will create <i>buildfiles</i> for the backend in the <i>build dir</i> you specify. You then invoke the backend, e.g.</p>
 <pre>ninja -C &lt;build dir&gt;</pre> <p>If the project defines tests, you may run them with the <b>test</b> subcommand, and finally install the project with the <b>install</b> subcommand.</p> <h2>OPTIONS</h2>
<ul> <li><b>-v</b> - enable verbose output</li> <li><b>-q</b> - silence logging except for errors</li> <li><b>-C</b> &lt;path&gt; - chdir to <i>path</i> before executing a command</li> <li><b>-h</b> - print a help message</li>
</ul> <h2>COMMANDS</h2>
<p><b>muon</b> requires a command.</p>
<p>All commands accept a <b>-h</b> option which prints a brief summary of their usage.</p> <h3>analyze</h3>
<p><b>muon</b> <b>analyze</b> [<b>-l</b>] [<b>-m</b> &lt;mode&gt;] [<b>-q</b>] [<b>-O</b> &lt;path&gt;] [<b>-W</b> [no-]&lt;diagnostic|list|error&gt;] [command]</p><p>Run a static analyzer on the current project.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-l</b> - optimize output for editor linter plugins. For example, a diagnostic is added for the subdir() callsite, so that the editor can highlight subdirs with errors in them.</li> <li><b>-m</b> &lt;mode&gt; - set the language mode</li> <li><b>-q</b> - only report errors</li> <li><b>-O</b> &lt;path&gt; - read project file with matching path from stdin. This is useful for editor linter plugins that run as you type on files that aren't saved to disk.</li> <li><b>-W</b> [no-]&lt;diagnostic&gt; - enable or disable a particular diagnostic, e.g. unused-variable.</li> <li><b>-W</b> list - list available diagnostics.</li> <li><b>-W</b> error - turn all warnings into errors.</li>
</ul>
<p><b>COMMANDS</b>:</p>
<ul> <li><b>trace</b> - print a tree of all meson source files that are evaluated</li> <li><b>lsp</b> - run the analyzer as a language server</li> <li><b>root-for</b> &lt;path&gt; - given the path to a file, try to determine the project's root</li> <li><b>file</b> &lt;path&gt; - run the analyzer in single file mode. Implies -m module, but -m script can be passed to analyze a file in script mode. This is useful for catching bugs in scripts that will be evaluated with <b>muon internal eval</b>, or script modules.</li>
</ul> <h3>fmt</h3>
<p><b>muon</b> <b>fmt</b> [<b>-i</b>] [<b>-q</b>] [<b>-l</b>] [<b>-c</b> &lt;muon_fmt.ini&gt;] &lt;file&gt;[ &lt;file&gt;[...]]</p><p>Format a <i>source file</i>.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-q</b> - exit with 1 if files would be modified by muon fmt</li> <li><b>-l</b> - like -q but also print failing filenames</li> <li><b>-i</b> - format files in-place</li> <li><b>-c</b> &lt;muon_fmt.ini&gt; - read configuration from <i>muon_fmt.ini</i></li> <li><b>-e</b> - try to read configuration from .editorconfig. Only indentation related settings are recognized.</li>
</ul>
<p><b>CONFIGURATION OPTIONS</b></p> <table border="1" style="border-style: solid;"> <tr> <td><b>key</b></td> <td><b>type</b></td> <td><b>default</b></td> <td><b>description</b></td> </tr> <tr> <td>max_line_len</td> <td>int</td> <td>80</td> <td>The maximum length of lines before they are split</td> </tr> <tr> <td>indent_style</td> <td>space|tab</td> <td>space</td> <td>Wether to use spaces or tabs for indentation</td> </tr> <tr> <td>indent_size</td> <td>int</td> <td>4</td> <td>For indent_style = space, the number of spaces to indent by per level</td> </tr> <tr> <td>insert_final_newline</td> <td>bool</td> <td>true</td> <td>Whether or not to insert a trailing newline at the end of the file</td> </tr> <tr> <td>end_of_line</td> <td>lf|crlf|cr</td> <td>&lt;unset&gt;</td> <td>The type of line ending to use. If this value is not set then the line ending of the first line in the source file will be used.</td> </tr> <tr> <td>space_array</td> <td>bool</td> <td>false</td> <td>Whether to include spaces around array elements (ex. [1] vs [ 1 ])</td> </tr> <tr> <td>kwargs_force_multiline</td> <td>bool</td> <td>false</td> <td>Make every dictionary literal and function call with kwargs expand into multiple lines.</td> </tr> <tr> <td>wide_colon</td> <td>bool</td> <td>false</td> <td>Whether to put a space before the colon operator (ex. `key : val`)</td> </tr> <tr> <td>no_single_comma_function</td> <td>bool</td> <td>false</td> <td>Don't add a trailing comma to multi-line function calls with only one argument.</td> </tr> <tr> <td>sort_files</td> <td>bool</td> <td>true</td> <td>Whether to sort the arguments of files()</td> </tr> <tr> <td>group_arg_value</td> <td>bool</td> <td>true</td> <td>Whether to group strings in array literals such that command line arguments that take a value remain on the same line as the value. The heuristic used is that if a string starts with `-` and the next string does not, put both strings on the same line</td> </tr> <tr> <td>simplify_string_literals</td> <td>bool</td> <td>false</td> <td>Whether to automatically convert multiline string literals without newlines, as well as f-strings without formatting into single-quoted string literals.</td> </tr> <tr> <td>indent_before_comments</td> <td>str</td> <td>' '</td> <td>The indent to put before trailing comments</td> </tr> <tr> <td>sticky_parens</td> <td>bool</td> <td>false</td> <td>Controls whether parenthesis used for grouping are stuck to what they enclose or are exploded out to be on their own lines.</td> </tr> <tr> <td>continuation_indent</td> <td>bool</td> <td>false</td> <td>Controls whether a multiline conditional in an if statement gets an extra indent.</td> </tr>
</table>
 <h3>install</h3>
<p><b>muon</b> <b>install</b> [<b>-n</b>]</p><p>Installs the project. The <i>DESTDIR</i> environment variable is respected and will prefix all installation directories if it is present.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-n</b> - dry run</li> <li><b>-d</b> &lt;destdir&gt; - set destdir</li>
</ul> <h3>internal</h3>
<p><b>muon</b> <b>internal</b> &lt;command&gt; [&lt;args&gt;]</p><p>Internal contains several subcommands used by <b>muon</b> internally. These commands are subject to change at any time and should not be relied upon. Not all internal commands are documented.</p>
<p><b>COMMANDS</b>:</p>
<ul> <li><b>eval</b> - evaluate a <i>source file</i></li> <li><b>exe</b> - execute a command</li> <li><b>repl</b> - start a <i>meson dsl</i> repl</li> <li><b>dump_funcs</b> - output all supported functions and arguments</li>
</ul> <h3>internal check</h3>
<p><b>muon</b> <b>internal</b> <b>check</b> [<b>-p</b>|<b>-d</b>] [<b>-m</b> &lt;mode&gt;] &lt;filename&gt;</p><p>Check if <i>filename</i> parses.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-p</b> - print the parsed ast</li> <li><b>-d</b> - print the dissasembly</li> <li><b>-m</b> &lt;mode&gt; - set the compilation mode</li> <li><b>-f</b> - parse in formatting mode</li>
</ul> <h3>internal eval</h3>
<p><b>muon</b> <b>internal</b> <b>eval</b> [<b>-e</b>] [<b>-s</b>] <b>-c</b> &lt;command&gt; | &lt;filename&gt; [&lt;args&gt;]</p><p>Evaluate a <i>source file</i>. The interpreter environment is substantially different from the typical environment during <b>setup</b>. Build related functions are unavailable, as well as many other functions including <b>subdir</b>. Additionally, the variable <b>argv</b> is defined as an array containing the commandline starting at &lt;filename&gt;.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-e</b> - lookup &lt;filename&gt; as an embedded script</li> <li><b>-s</b> - disable functions that are unsafe to be called at random, particularly `run_command()`. The motivation for this flag is so that automated fuzz testing can be used without accidentally executing something like `run_command('rm', '-rf', '/')`.</li> <li><b>-c</b> &lt;command&gt; - evaluate the string <i>command</i> rather than reading from a file</li>
</ul> <h3>internal exe</h3>
<p><b>muon</b> <b>internal</b> <b>exe</b> [<b>-f</b> &lt;input file&gt;] [<b>-c</b> &lt;output file&gt;] [<b>-e</b> &lt;env.dat&gt;] [<b>-a</b> &lt;args.dat&gt;] [<b>-R</b> &lt;file&gt;] [-- &lt;cmd&gt; [&lt;args&gt;]]</p><p>Execute &lt;cmd&gt; with arguments &lt;args&gt;.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-f</b> &lt;input file&gt; - pass <i>input file</i> as stdin to &lt;cmd&gt;</li> <li><b>-c</b> &lt;output file&gt; - capture stdout of &lt;cmd&gt; and write it to <i>output</i> <i>file</i></li> <li><b>-e</b> &lt;env.dat&gt; - read and set environment variables from <i>env.dat</i></li> <li><b>-a</b> &lt;args.dat&gt; - read and set command from <i>args.dat</i></li> <li><b>-R</b> &lt;file&gt; - remove <i>file</i> if it exists before executing the command</li>
</ul> <h3>internal repl</h3>
<p><b>muon</b> <b>internal</b> <b>repl</b></p><p>Start a <i>meson dsl</i> repl. The functions available are limited as with <b>internal eval</b>.</p> <h3>internal summary</h3>
<p><b>muon</b> <b>internal</b> <b>summary</b></p><p>Print a previously configured project's summary.</p> <h3>internal dump_funcs</h3>
<p><b>muon</b> <b>internal</b> <b>dump_funcs</b></p><p>Print all supported functions, methods, and module functions with their arguments, argument types, and return types to stdout. This subcommand is mainly useful for generating https://muon.build/status.html.</p> <h3>meson</h3>
<p>[<b>muon</b>] <b>meson</b> ...</p><p>A compatibility layer that attempts to translate all flags and operands from meson cli syntax to muon cli syntax. For example, the following two commands:</p>
 <pre>muon meson setup build --werror --prefix=/
muon meson test -C build --list</pre> <p>Would be translated into the following two muon versions respectively:</p>
 <pre>muon setup -Dwerror=true -Dprefix=/ build
muon -C build test -l</pre> <p>This compatibility layer is also enabled when muon's executable is named <i>meson</i>.</p>
<p>For a more detailed usage information you can use the following two commands:</p>
 <pre>muon meson -h
muon meson &lt;subcommand&gt; -h</pre> <p>NOTE: This is a best-effort translation and does not guarantee or imply full cli compatibility. Many unimplemented flags are ignored and attempting to use an unsupported subcommands will result in an error.</p> <h3>options</h3>
<p><b>muon</b> <b>options</b> [<b>-a</b>] [<b>-m</b>]</p><p>Lists available project options and defaults. This command may either be run from the project root or from a build directory. Running this command from a build directory highlights configured option values in the output, whereas running it from the project root causes the default value for each option to be highlighted.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-a</b> - Include builtin global and per-project options in the output.</li> <li><b>-m</b> - Only display option values that have been modified.</li>
</ul> <h3>samu</h3>
<p><b>muon</b> <b>samu</b> [&lt;args&gt;]</p><p>Executes an embedded copy of <b>samu</b>(1). This command requires that muon was compiled with <b>samu</b> enabled.</p> <h3>setup</h3>
<p><b>muon</b> <b>setup</b> [<b>-D</b>[subproject<b>:</b>]option<b>=</b>value...] [<b>-#</b>] &lt;build dir&gt;</p><p>Interpret all <i>source files</i> and generate <i>buildfiles</i> in <i>build dir</i>.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-D</b> [subproject<b>:</b>]option<b>=</b>value - Set build options. Options are either built in or project-defined. Subproject options can be specified by prepending the subproject's name and a colon to the <b>option</b>. This option may be specified multiple times.</li> <li><b>-#</b> Display a progress bar during setup. Can be combined with muon -q to only display a progress bar.</li>
</ul> <h3>subprojects</h3>
<p><b>muon</b> <b>subprojects</b></p><p>Run various commands over all subprojects. Only subprojects with .wrap files are supported. Most commands accept a list of projects as trailing arguments.</p>
<p><b>OPTIONS</b>:</p>
<dl> 
<dt>•</dt> 
<dd><b>-d</b> &lt;directory&gt; - manually specify subprojects directory. By default muon will evaluate the current project's project() call to determine the value for subproject_dir.</dd>
</dl>
<p><b>COMMANDS</b>:</p>
<ul> <li><b>check-wrap</b> - check if a wrap file is valid</li> <li><b>update</b> - update subprojects with .wrap files</li> <li><b>list</b> - list subprojects with .wrap files and their status</li> <li><b>clean</b> - clean wrap-git subprojects</li>
</ul> <h3>test</h3>
<p><b>muon</b> <b>test</b> [<b>-a</b>] [<b>-b</b>] [<b>-d</b> &lt;display mode&gt;] [<b>-o</b> &lt;output&gt;] [<b>-e</b> &lt;setup&gt;] [<b>-f</b>] [<b>-j</b> &lt;jobs&gt;] [<b>-l</b>] [<b>-R</b>] [<b>-s</b> &lt;suite&gt;] [<b>-S</b>] [<b>-v</b> <b>[</b>-v<b>]</b>] [&lt;test&gt; [&lt;test&gt;[...]]</p><p>Execute tests defined in <i>source files</i>.</p>
<p>The default is to execute all tests, but you can also specify which tests to execute on the command line.</p>
<p>&lt;test&gt; should consist of an optional project name, followed by a colon and then a test name. Either may be omitted. For example,</p>
<p>&quot;test name&quot; and &quot;:test name&quot; will match all tests named 'test name' in any project. <br/> &quot;proj:test name&quot; will match all tests named 'test name' in the project 'proj'. <br/> &quot;proj:&quot; will match all tests in the project 'proj'.</p>
<p>Additionally, the test name may be a glob expression. For example,</p>
<p>&quot;proj:long*&quot; will match all tests with names starting with 'long' in the project 'proj'.</p>
<p><b>OPTIONS</b>:</p>
<ul> <li><b>-a</b> - include all tests from all projects</li> <li><b>-b</b> - run benchmarks instead of tests</li> <li><b>-d</b> &lt;display mode&gt; - Control test progress output. <i>display mode</i> can be one of <b>auto</b>, <b>dots</b>, or <b>bar</b>. <b>dots</b> prints a '.' for success and 'E' for error, <b>bar</b> prints a progress bar with an error count. The default mode, <b>auto</b>, selects <b>bar</b> if the output device is a terminal or <b>dots</b> otherwise.</li> <li><b>-o</b> &lt;output mode&gt; - Control test results output. <b>term</b> prints failures and output to the terminal, <b>html</b> generates a single-page html report, and <b>json</b> outputs test information to a json file.</li> <li><b>-e</b> &lt;setup&gt; - Use test setup <i>setup</i>.</li> <li><b>-f</b> - Fail fast. exit after first test failure is encountered.</li> <li><b>-j</b> - Set the number of jobs used when running tests.</li> <li><b>-l</b> - List tests that would be run with the current setup, suites, etc. The format of the output is &lt;project name&gt;:&lt;list of suites&gt; - &lt;test_name&gt;.</li> <li><b>-R</b> - No rebuild. Disable automatic build system invocation prior to running tests.</li> <li><b>-s</b> &lt;suite&gt; - Only run tests in suite <i>suite</i>. This option may be specified multiple times.</li> <li><b>-S</b> - print a summary of test results, including the duration of each test</li> <li><b>-v</b> - Increase verbosity. When passed once, print test results as they are completed. When passed twice, the stdout/stderr of tests is not captured.</li>
</ul> <h3>version</h3>
<p><b>muon</b> <b>version</b></p><p>Print out version information as well as enabled features.</p> <h2>EXTENSIONS</h2>
<p><b>muon</b> provides some extra functions that may be called within <i>source files</i>. They are documented below.</p>

<ul> <li><b>dbg()</b> - Begin an interactive debugger.</li> <li><b>p(value)</b> - Print any value's internal representation. For example, `p('hello')` prints `'hello'`.</li>
</ul> <h2>SEE ALSO</h2>
<p>meson.build(5) meson-reference(3) <a href="/docs/linux/man/1-meson/">meson</a>(1)</p> <h2>AUTHORS</h2>
<p>Maintained by Stone Tickle &lt;lattis@mochiro.moe&gt;, who is assisted by other open source contributors. For more information about muon development, see &lt;https://sr.ht/~lattis/muon&gt;.</p>
