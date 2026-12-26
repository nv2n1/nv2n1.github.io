---

title: "lua(1)"
name: "lua"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lua/"
description: "lua – Lua interpreter"
---

<p>lua – Lua interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>lua [ options ] [ script [ args ]
  ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lua</b> is the standalone Lua interpreter. It loads and executes Lua programs, either in textual source form or in precompiled binary form. (Precompiled binaries are output by <b>luac</b>, the Lua compiler.) <b>lua</b> can be used as a batch interpreter and also interactively.</p>
<p>After handling the <i>options</i>, the Lua program in file <i>script</i> is loaded and executed. The <i>args</i> are available to <i>script</i> as strings in a global table named <b>arg</b> and also as arguments to its main function. When called without arguments, <b>lua</b> behaves as <b>lua -v -i</b> if the standard input is a terminal, and as <b>lua -</b> otherwise.</p>
<p>In interactive mode, <b>lua</b> prompts the user, reads lines from the standard input, and executes them as they are read. If the line contains an expression, then the line is evaluated and the result is printed. If a line does not contain a complete statement, then a secondary prompt is displayed and lines are read until a complete statement is formed or a syntax error is found.</p>
<p>Before handling command line options and scripts, <b>lua</b> checks the contents of the environment variables <b>LUA_INIT_5_4</b> and <b>LUA_INIT</b>, in that order. If the contents are of the form '@<i>filename</i>', then <i>filename</i> is executed. Otherwise, the contents are assumed to be a Lua statement and is executed. When <b>LUA_INIT_5_4</b> is defined, <b>LUA_INIT</b> is ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b><i> stat</i></dt> 
<dd>execute statement <i>stat</i>.</dd> 
<dt><b>-i</b></dt> 
<dd>enter interactive mode after executing <i>script</i>.</dd> 
<dt><b>-l</b><i> mod</i></dt> 
<dd>require library <i>mod</i> into global <i>mod</i>.</dd> 
<dt><b>-l</b><i> g=mod</i></dt> 
<dd>require library <i>mod</i> into global <i>g</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>show version information.</dd> 
<dt><b>-E</b></dt> 
<dd>ignore environment variables.</dd> 
<dt><b>-W</b></dt> 
<dd>turn warnings on.</dd> 
<dt><b>--</b></dt> 
<dd>stop handling options.</dd> 
<dt><b>-</b></dt> 
<dd>stop handling options and execute the standard input as a file.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables affect the execution of <b>lua</b>. When defined, the version-specific variants take priority and the version-neutral variants are ignored.</p>
<dl> 
<dt><b>LUA_INIT, LUA_INIT_5_4</b></dt> 
<dd>Code to be executed before command line options and scripts.</dd> 
<dt><b>LUA_PATH, LUA_PATH_5_4</b></dt> 
<dd>Initial value of package.path, the path used by require to search for Lua loaders.</dd> 
<dt><b>LUA_CPATH, LUA_CPATH_5_4</b></dt> 
<dd>Initial value of package.cpath, the path used by require to search for C loaders.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If a script calls os.exit, then <b>lua</b> exits with the given exit status. Otherwise, <b>lua</b> exits with EXIT_SUCCESS (0 on POSIX systems) if there were no errors and with EXIT_FAILURE (1 on POSIX systems) if there were errors. Errors raised in interactive mode do not cause exits.</p> <h2>DIAGNOSTICS</h2>
<p>Error messages should be self explanatory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-luac/">luac</a></b>(1) <br/> The documentation at lua.org, especially section 7 of the reference manual.</p> <h2>AUTHORS</h2>
<p>R. Ierusalimschy, L. H. de Figueiredo, W. Celes</p>
