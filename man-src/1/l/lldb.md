---
title: "lldb(1)"
name: "lldb"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lldb/"
description: "lldb – manual page for lldb 22"
---

<p>lldb – manual page for lldb 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: LLDB</p>
<p>USAGE: lldb [options]</p> <h3>ATTACHING:</h3>
<p><b>--attach-name</b> &lt;name&gt; Tells the debugger to attach to a process with the given name.</p>
<dl> 
<dt><b>--attach-pid</b> &lt;pid&gt;</dt> 
<dd>Tells the debugger to attach to a process with the given pid.</dd> 
<dt><b>-n</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--attach-name</b></dd> 
<dt><b>-p</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--attach-pid</b></dd> 
<dt><b>--wait-for</b></dt> 
<dd>Tells the debugger to wait for the process with the name specified by <b>--attach-name</b> to launch before attaching.</dd> 
<dt><b>-w</b></dt> 
<dd>Alias for <b>--wait-for</b></dd>
</dl> <h3>COMMANDS:</h3>
<dl> 
<dt><b>--batch</b></dt> 
<dd>Tells the debugger to run the commands from <b>-s</b>, <b>-S</b>, <b>-o</b> &amp; <b>-O</b>, and then quit.</dd> 
<dt><b>-b</b></dt> 
<dd>Alias for <b>--batch</b></dd> 
<dt><b>-K</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--source-on-crash</b></dd> 
<dt><b>-k</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--one-line-on-crash</b></dd> 
<dt><b>--local-lldbinit</b></dt> 
<dd>Allow the debugger to parse the .lldbinit files in the current working directory, unless <b>--no-lldbinit</b> is passed.</dd> 
<dt><b>--no-lldbinit</b></dt> 
<dd>Do not automatically parse any '.lldbinit' files.</dd> 
<dt><b>--one-line-before-file</b> &lt;command&gt;</dt> 
<dd>Tells the debugger to execute this one-line lldb command before any file provided on the command line has been loaded.</dd> 
<dt><b>--one-line-on-crash</b> &lt;command&gt;</dt> 
<dd>When in batch mode, tells the debugger to run this one-line lldb command if the target crashes.</dd>
</dl>
<p><b>--one-line</b> &lt;command&gt; Tells the debugger to execute this one-line lldb command after any file provided on the command line has been loaded.</p>
<dl> 
<dt><b>-O</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--one-line-before-file</b></dd> 
<dt><b>-o</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--one-line</b></dd> 
<dt><b>-Q</b></dt> 
<dd>Alias for <b>--source-quietly</b></dd> 
<dt><b>--source-before-file</b> &lt;file&gt;</dt> 
<dd>Tells the debugger to read in and execute the lldb commands in the given file, before any file has been loaded.</dd> 
<dt><b>--source-on-crash</b> &lt;file&gt;</dt> 
<dd>When in batch mode, tells the debugger to source this file of lldb commands if the target crashes.</dd> 
<dt><b>--source-quietly</b></dt> 
<dd>Tells the debugger not to echo commands while sourcing files or one-line commands provided on the command line.</dd> 
<dt><b>--source</b> &lt;file&gt;</dt> 
<dd>Tells the debugger to read in and execute the lldb commands in the given file, after any file has been loaded.</dd> 
<dt><b>-S</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--source-before-file</b></dd> 
<dt><b>-s</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--source</b></dd> 
<dt><b>-x</b></dt> 
<dd>Alias for <b>--no-lldbinit</b></dd>
</dl> <h3>OPTIONS:</h3>
<p><b>--arch</b> &lt;architecture&gt; Tells the debugger to use the specified architecture when starting and running the program.</p>
<dl> 
<dt><b>-a</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--arch</b></dd> 
<dt><b>--core</b> &lt;filename&gt;</dt> 
<dd>Tells the debugger to use the full path to &lt;filename&gt; as the core file.</dd> 
<dt><b>-c</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--core</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Tells the debugger to print out extra information for debugging itself.</dd> 
<dt><b>-d</b></dt> 
<dd>Alias for <b>--debug</b></dd> 
<dt><b>--editor</b></dt> 
<dd>Tells the debugger to open source files using the host's &quot;external editor&quot; mechanism.</dd> 
<dt><b>-e</b></dt> 
<dd>Alias for <b>--editor</b></dd> 
<dt><b>--file</b> &lt;filename&gt;</dt> 
<dd>Tells the debugger to use the file &lt;filename&gt; as the program to be debugged.</dd> 
<dt><b>-f</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--file</b></dd> 
<dt><b>--help</b></dt> 
<dd>Prints out the usage information for the LLDB debugger.</dd> 
<dt><b>-h</b></dt> 
<dd>Alias for <b>--help</b></dd> 
<dt><b>--no-use-colors</b></dt> 
<dd>Do not use colors.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints out the current version number of the LLDB debugger.</dd> 
<dt><b>-v</b></dt> 
<dd>Alias for <b>--version</b></dd> 
<dt><b>-X</b></dt> 
<dd>Alias for <b>--no-use-colors</b></dd>
</dl> <h3>REPL:</h3>
<dl> 
<dt><b>-r=</b>&lt;flags&gt;</dt> 
<dd>Alias for <b>--repl=</b>&lt;flags&gt;</dd>
</dl>
<p><b>--repl-language</b> &lt;language&gt;</p>
<dl> 
 
<dd>Chooses the language for the REPL.</dd>
</dl>
<p><b>--repl=</b>&lt;flags&gt; Runs lldb in REPL mode with a stub process with the given flags.</p>
<dl> 
<dt><b>--repl</b></dt> 
<dd>Runs lldb in REPL mode with a stub process.</dd> 
<dt><b>-R</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--repl-language</b></dd> 
<dt><b>-r</b></dt> 
<dd>Alias for <b>--repl</b></dd>
</dl> <h3>SCRIPTING:</h3>
<dl> 
<dt><b>-l</b> &lt;value&gt;</dt> 
<dd>Alias for <b>--script-language</b></dd>
</dl>
<p><b>--print-script-interpreter-info</b></p>
<dl> 
 
<dd>Prints out a json dictionary with information about the scripting language interpreter.</dd>
</dl>
<p><b>--python-path</b> Prints out the path to the lldb.py file for this version of lldb.</p>
<dl> 
<dt><b>-P</b></dt> 
<dd>Alias for <b>--python-path</b></dd>
</dl>
<p><b>--script-language</b> &lt;language&gt;</p>
<dl> 
 
<dd>Tells the debugger to use the specified scripting language for user-defined scripts.</dd>
</dl> <h3>EXAMPLES:</h3>
<dl> 
 
<dd>The debugger can be started in several modes.</dd> 
 
<dd>Passing an executable as a positional argument prepares lldb to debug the given executable. To disambiguate between arguments passed to lldb and arguments passed to the debugged executable, arguments starting with a - must be passed after <b>--</b>.</dd> 
 
<dd>lldb <b>--arch</b> x86_64 <i>/path/to/program</i> program argument <b>--</b> <b>--arch</b> armv7</dd> 
 
<dd>For convenience, passing the executable after <b>--</b> is also supported.</dd> 
 
<dd>lldb <b>--arch</b> x86_64 <b>--</b> <i>/path/to/program</i> program argument <b>--arch</b> armv7</dd> 
 
<dd>Passing one of the attach options causes lldb to immediately attach to the given process.</dd> 
 
<dd>lldb <b>-p</b> &lt;pid&gt; lldb <b>-n</b> &lt;process-name&gt;</dd> 
 
<dd>Passing <b>--repl</b> starts lldb in REPL mode.</dd> 
 
<dd>lldb <b>-r</b></dd> 
 
<dd>Passing <b>--core</b> causes lldb to debug the core file.</dd> 
 
<dd>lldb <b>-c</b> <i>/path/to/core</i></dd> 
 
<dd>Command options can be combined with these modes and cause lldb to run the specified commands before or after events, like loading the file or crashing, in the order provided on the command line.</dd> 
 
<dd>lldb <b>-O</b> 'settings set stop-disassembly-count 20' <b>-o</b> 'run' <b>-o</b> 'bt' lldb <b>-S</b> <i>/source/before/file</i> <b>-s</b> <i>/source/after/file</i> lldb <b>-K</b> <i>/source/before/crash</i> <b>-k</b> <i>/source/after/crash</i></dd> 
 
<dd>Note: In REPL mode no file is loaded, so commands specified to run after loading the file (via <b>-o</b> or <b>-s</b>) will be ignored.</dd>
</dl>
