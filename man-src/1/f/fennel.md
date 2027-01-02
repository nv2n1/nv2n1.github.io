---
title: "fennel(1)"
name: "fennel"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fennel/"
description: "fennel – a lisp programming language that runs on Lua"
---

<p>fennel – a lisp programming language that runs on Lua</p> <h2>SYNOPSIS</h2>
<pre><code>fennel [--repl] | [--compile filename] | [--eval source] | [filename] [args ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fennel</b> command.</p>
<p><b>fennel</b> is the main entry point for Fennel, a lisp programming language that runs on Lua runtimes. With no options or arguments, it runs an interactive Read-Eval-Print loop (REPL).</p>
<p>Given a filename as its first argument, it runs that file and passes it the subsequent arguments. Ahead-of-time compilation can be invoked with the <b>--compile</b> flag, while short snippets can be evaluated with the <b>--eval</b> argument.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>--repl</b></dt> 
<dd>Start an interactive repl session. This is the default when given no arguments.</dd> 
<dt><b>--compile <i>filename</i></b></dt> 
<dd>Perform ahead-of-time compilation on the provided file and write the Lua output to standard out.</dd> 
<dt><b>--eval <i>source</i></b></dt> 
<dd>Evaluate a given piece of source code and print the result.</dd> 
<dt><b>--no-searcher</b></dt> 
<dd>When running a repl or a file, <b>fennel.searcher</b> is installed by default so that the <b>require</b> function can load Fennel files in addition to Lua files. This flag disables that behavior. Has no effect for ahead-of-time compilation.</dd> 
<dt><b>--add-package-path <i>path</i></b></dt> 
<dd>Add the given path to <b>package.path</b> so that the <b>require</b> function will know to look there when searching for Lua modules.</dd> 
<dt><b>--add-fennel-path <i>path</i></b></dt> 
<dd>Same as above, but for Fennel's path used when searching for Fennel modules.</dd> 
<dt><b>--globals <i>VAR1[,VAR2...]</i></b></dt> 
<dd>Allow VAR1, VAR2, etc as globals in addition to the standard set of globals. This enables strict global checking even in ahead-of-time compilation where it otherwise would be disabled. Use &quot;*&quot; to disable globals checking.</dd> 
<dt><b>--globals-only <i>VAR1[,VAR2...]</i></b></dt> 
<dd>Same as above, but without the inclusion of the standard set of globals.</dd> 
<dt><b>--require-as-include</b></dt> 
<dd>Instead of loading required modules at runtime, compile them inline into the main file being compiled. Only useful during ahead-of-time compilation.</dd> 
<dt><b>--to-be-closed</b></dt> 
<dd>When compiling <b>with-open</b> use the to-be-closed feature of Lua 5.4+ to avoid interfering with traces.</dd> 
<dt><b>--assert-as-repl</b></dt> 
<dd>Calls to the built-in function <b>assert</b> from Fennel will be replaced with calls to <b>assert-repl</b> so that when the assertion fails, a REPL will be started in which you can interactively debug.</dd> 
<dt><b>--lambda-as-fn</b></dt> 
<dd>Replace <b>lambda</b> function definitions with <b>fn,</b> removing the runtime overhead from arity checking.</dd> 
<dt><b>--use-bit-lib</b></dt> 
<dd>Compile bitwise operations to use LuaJIT's bitop library instead of Lua 5.3+ bitwise operators.</dd> 
<dt><b>--load <i>FILE</i></b></dt> 
<dd>Load the specified file before any command is run.</dd> 
<dt><b>--compile-binary <i>FILE</i> <i>OUT</i> <i>LUA_LIB</i> <i>LUA_DIR</i></b></dt> 
<dd>Compile FILE to a standalone binary OUT using LUA_LIB and the Lua header files in LUA_DIR. See <b>--compile-binary --help</b> for details.</dd> 
<dt><b>--no-compiler-sandbox</b></dt> 
<dd>Do not limit compiler environment (used in macros) to minimal sandbox.</dd> 
<dt><b>--keywords <i>KEYWORD1[,KEYWORD2...]</i></b></dt> 
<dd>Treat these symbols as reserved Lua keywords.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version number and exit</dd>
</dl>
<p>Use the NO_COLOR environment variable to disable escape codes in error messages.</p>
 <h2>SEE ALSO</h2>
<p>The semantics are very close to Lua, so Lua's reference manual is also helpful.</p>
 <h2>COMMUNITY</h2>
<p>The mailing list is at https://lists.sr.ht/~technomancy/fennel while the issue tracker is at https://dev.fennel-lang.org. Most discussion happens on the #fennel channel of Libera chat.</p>
 <h2>AUTHORS</h2>
<p>Calvin Rose and Phil Hagelberg and contributors: https://github.com/bakpakin/Fennel/graphs/contributors</p>
 <h2>LICENSE</h2>
<p>Copyright © 2016-2025, Released under the MIT/X11 license</p>
