---

title: "clangd(1)"
name: "clangd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clangd/"
description: "clangd – manual page for clangd 22"
---

<p>clangd – manual page for clangd 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: clangd is a language server that provides IDE-like features to editors.</p> <h3>It should be used via an editor plugin rather than invoked directly. For more information, see:</h3>
<dl> 
 
<dd>https://clangd.llvm.org/ https://microsoft.github.io/language-server-protocol/</dd>
</dl>
<p>clangd accepts flags on the commandline, and in the CLANGD_FLAGS environment variable.</p>
<p>USAGE: clangd [options]</p>
<p>OPTIONS:</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>clangd compilation flags options:</p>
<p><b>--compile-commands-dir=</b>&lt;string&gt; - Specify a path to look for compile_commands.json. If path is invalid, clangd will look in the current directory and parent paths of each source file</p>
<p><b>--query-driver=</b>&lt;string&gt; - Comma separated list of globs for white-listing gcc-compatible drivers that are safe to execute. Drivers matching any of these globs will be used to extract system includes. e.g. /usr/bin/**/clang-*,/path/to/repo/**/g++-*</p>
<p>clangd feature options:</p>
<p><b>--all-scopes-completion</b> - If set to true, code completion will include index symbols that are not defined in the scopes (e.g. namespaces) visible from the code completion point. Such completions can insert scope qualifiers</p>
<p><b>--background-index</b> - Index project code in the background and persist index on disk.</p>
<p><b>--background-index-priority=</b>&lt;value&gt; - Thread priority for building the background index. The effect of this flag is OS-specific.</p>
<dl> 
<dt>=background</dt> 
<dd>- Minimum priority, runs on idle CPUs. May leave 'performance' cores unused.</dd> 
<dt>=low</dt> 
<dd>- Reduced priority compared to interactive work.</dd> 
<dt>=normal</dt> 
<dd>- Same priority as other clangd work.</dd>
</dl>
<p><b>--clang-tidy</b> - Enable clang-tidy diagnostics</p>
<p><b>--completion-style=</b>&lt;value&gt; - Granularity of code completion suggestions</p>
<dl> 
<dt>=detailed</dt> 
<dd>- One completion item for each semantically distinct completion, with full type information</dd> 
<dt>=bundled</dt> 
<dd>- Similar completion items (e.g. function overloads) are combined. Type information shown where possible</dd>
</dl>
<p><b>--experimental-modules-support</b> - Experimental support for standard c++ modules</p>
<p><b>--fallback-style=</b>&lt;string&gt; - clang-format style to apply by default when no .clang-format file is found</p>
<p><b>--function-arg-placeholders=</b>&lt;string&gt; - When disabled (0), completions contain only parentheses for function calls. When enabled (1), completions also contain placeholders for method parameters</p>
<p><b>--header-insertion=</b>&lt;value&gt; - Add #include directives when accepting code completions</p>
<dl> 
<dt>=iwyu</dt> 
<dd>- Include what you use. Insert the owning header for top-level symbols, unless the header is already directly included or the symbol is forward-declared</dd> 
<dt>=never</dt> 
<dd>- Never insert #include directives as part of code completion</dd>
</dl>
<p><b>--header-insertion-decorators</b> - Prepend a circular dot or space before the completion label, depending on whether an include line will be inserted or not</p>
<p><b>--import-insertions</b> - If header insertion is enabled, add #import directives when accepting code completions or fixing includes in Objective-C code</p>
<p><b>--limit-references=</b>&lt;int&gt; - Limit the number of references returned by clangd. 0 means no limit (default=1000)</p>
<p><b>--limit-results=</b>&lt;int&gt; - Limit the number of results returned by clangd. 0 means no limit (default=100)</p>
<p><b>--project-root=</b>&lt;string&gt; - Path to the project root. Requires remote-index-address to be set.</p>
<p><b>--remote-index-address=</b>&lt;string&gt; - Address of the remote index server</p>
<p><b>--rename-file-limit=</b>&lt;int&gt; - Limit the number of files to be affected by symbol renaming. 0 means no limit (default=50)</p>
<p>clangd miscellaneous options:</p>
<p><b>--check[=</b>&lt;string&gt;] - Parse one file in isolation instead of acting as a language server. Useful to investigate/reproduce crashes or configuration problems. With <b>--check=</b>&lt;filename&gt;, attempts to parse a particular file.</p>
<dl> 
<dt><b>--enable-config</b> - Read user and project configuration from YAML files.</dt> 
<dd>Project config is from a .clangd file in the project directory. User config is from clangd/config.yaml in the following directories:</dd> 
<dt>Windows: %USERPROFILE%\AppData\Local</dt> 
<dd>Mac OS: ~/Library/Preferences/ Others: $XDG_CONFIG_HOME, usually ~/.config</dd>
<dd>Configuration is documented at https://clangd.llvm.org/config.html</dd></dl>
<p><b>-j</b> &lt;uint&gt; - Number of async workers used by clangd. Background index also uses this many workers.</p>
<p><b>--malloc-trim</b> - Release memory periodically via <a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a>(3).</p>
<p><b>--pch-storage=</b>&lt;value&gt; - Storing PCHs in memory increases memory usages, but may improve performance</p>
<dl> 
<dt>=disk</dt> 
<dd>- store PCHs on disk</dd> 
<dt>=memory</dt> 
<dd>- store PCHs in memory</dd>
</dl>
<p>clangd protocol and logging options:</p>
<p><b>--log=</b>&lt;value&gt; - Verbosity of log messages written to stderr</p>
<dl> 
<dt>=error</dt> 
<dd>- Error messages only</dd> 
<dt>=info</dt> 
<dd>- High level execution tracing</dd> 
<dt>=verbose</dt> 
<dd>- Low level details</dd>
</dl>
<p><b>--offset-encoding=</b>&lt;value&gt; - Force the offsetEncoding used for character positions. This bypasses negotiation via client capabilities</p>
<dl> 
<dt>=utf-8</dt> 
<dd>- Offsets are in UTF-8 bytes</dd> 
<dt>=utf-16</dt> 
<dd>- Offsets are in UTF-16 code units</dd> 
<dt>=utf-32</dt> 
<dd>- Offsets are in unicode codepoints</dd>
</dl>
<p><b>--path-mappings=</b>&lt;string&gt; - Translates between client paths (as seen by a remote editor) and server paths (where clangd sees files on disk). Comma separated list of '&lt;client_path&gt;=&lt;server_path&gt;' pairs, the first entry matching a given path is used. e.g. /home/project/incl=/opt/include,/home/project=/workarea/project</p>
<p><b>--pretty</b> - Pretty-print JSON output</p>
