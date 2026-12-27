---
title: "console(3)"
name: "console"
section: "3"
letter: "c"
url: "/docs/linux/man/3-console/"
description: "console – Control the console on systems without a real console"
---

<p>console – Control the console on systems without a real console</p> <h2>SYNOPSIS</h2>
<p>console subcommand ?arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The console window is a replacement for a real console to allow input and output on the standard I/O channels on platforms that do not have a real console. It is implemented as a separate interpreter with the Tk toolkit loaded, and control over this interpreter is given through the <b>console</b> command. The behaviour of the console window is defined mainly through the contents of the <i>console.tcl</i> file in the Tk library. Except for TkAqua, this command is not available when Tk is loaded into a tclsh interpreter with “<b>package require Tk</b>”, as a conventional terminal is expected to be present in that case. In TkAqua, this command is disabled when there is a startup script and stdin is <b>/dev/null</b> (as is the case e.g. when a bundled application embedding Tk is started by the macOS Launcher). To enable the command in that case, define the environment variable <b>TK_CONSOLE</b>. This can be done by modifying the Info.plist file by adding the LSEnvironment key to the main dict and setting its value to be a dict with the key <b>TK_CONSOLE</b>.</p>
<dl> 
<dt><b>console eval </b><i>script</i></dt> 
<dd>Evaluate the <i>script</i> argument as a Tcl script in the console interpreter. The normal interpreter is accessed through the <b>consoleinterp</b> command in the console interpreter.</dd> 
<dt><b>console hide</b></dt> 
<dd>Hide the console window from view. Precisely equivalent to withdrawing the <b>.</b> window in the console interpreter.</dd> 
<dt><b>console show</b></dt> 
<dd>Display the console window. Precisely equivalent to deiconifying the <b>.</b> window in the console interpreter.</dd> 
<dt><b>console title </b>?<i>string</i>?</dt> 
<dd>Query or modify the title of the console window. If <i>string</i> is not specified, queries the title of the console window, and sets the title of the console window to <i>string</i> otherwise. Precisely equivalent to using the <b>wm title</b> command in the console interpreter.</dd>
</dl> <h2>ACCESS TO THE MAIN INTERPRETER</h2>
<p>The <b>consoleinterp</b> command in the console interpreter allows scripts to be evaluated in the main interpreter. It supports two subcommands: <b>eval</b> and <b>record</b>.</p>
<dl> 
<dt><b>consoleinterp eval </b><i>script</i></dt> 
<dd>Evaluates <i>script</i> as a Tcl script at the global level in the main interpreter.</dd> 
<dt><b>consoleinterp record </b><i>script</i></dt> 
<dd>Records and evaluates <i>script</i> as a Tcl script at the global level in the main interpreter as if <i>script</i> had been typed in at the console.</dd>
</dl> <h2>ADDITIONAL TRAP CALLS</h2>
<p>There are several additional commands in the console interpreter that are called in response to activity in the main interpreter. <i>These are documented here for completeness only; they form part of</i> <i>the internal implementation of the console and are likely to change or</i> <i>be modified without warning.</i></p>
<p>Output to the console from the main interpreter via the stdout and stderr channels is handled by invoking the <b>tk::ConsoleOutput</b> command in the console interpreter with two arguments. The first argument is the name of the channel being written to, and the second argument is the string being written to the channel (after encoding and end-of-line translation processing has been performed.)</p>
<p>When the <b>.</b> window of the main interpreter is destroyed, the <b>tk::ConsoleExit</b> command in the console interpreter is called (assuming the console interpreter has not already been deleted itself, that is.)</p> <h2>DEFAULT BINDINGS</h2>
<p>The default script creates a console window (implemented using a text widget) that has the following behaviour:</p>
<dl> 
<dt>[1]</dt> 
<dd>Pressing the tab key inserts a TAB character (as defined by the Tcl \t escape.)</dd> 
<dt>[2]</dt> 
<dd>Pressing the return key causes the current line (if complete by the rules of <b>info complete</b>) to be passed to the main interpreter for evaluation.</dd> 
<dt>[3]</dt> 
<dd>Pressing the delete key deletes the selected text (if any text is selected) or the character to the right of the cursor (if not at the end of the line.)</dd> 
<dt>[4]</dt> 
<dd>Pressing the backspace key deletes the selected text (if any text is selected) or the character to the left of the cursor (of not at the start of the line.)</dd> 
<dt>[5]</dt> 
<dd>Pressing either Control+A or the home key causes the cursor to go to the start of the line (but after the prompt, if a prompt is present on the line.)</dd> 
<dt>[6]</dt> 
<dd>Pressing either Control+E or the end key causes the cursor to go to the end of the line.</dd> 
<dt>[7]</dt> 
<dd>Pressing either Control+P or the up key causes the previous entry in the command history to be selected.</dd> 
<dt>[8]</dt> 
<dd>Pressing either Control+N or the down key causes the next entry in the command history to be selected.</dd> 
<dt>[9]</dt> 
<dd>Pressing either Control+B or the left key causes the cursor to move one character backward as long as the cursor is not at the prompt.</dd> 
<dt>[10]</dt> 
<dd>Pressing either Control+F or the right key causes the cursor to move one character forward.</dd> 
<dt>[11]</dt> 
<dd>Pressing F9 rebuilds the console window by destroying all its children and reloading the Tcl script that defined the console's behaviour.</dd>
</dl>
<p>Most other behaviour is the same as a conventional text widget except for the way that the <i>&lt;&lt;Cut&gt;&gt;</i> event is handled identically to the <i>&lt;&lt;Copy&gt;&gt;</i> event.</p> <h2>EXAMPLE</h2>
<p>Not all platforms have the <b>console</b> command, so debugging code often has the following code fragment in it so output produced by <b>puts</b> can be seen while during development:</p> <pre>catch {<b>console show</b>}</pre> <h2>SEE ALSO</h2>
<p>destroy(3tk), fconfigure(3tcl), history(3tcl), interp(3tcl), puts(3tcl), text(3tk), wm(3tk)</p> <h2>KEYWORDS</h2>
<p>console, interpreter, window, interactive, output channels</p>
