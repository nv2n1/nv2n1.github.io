---

title: "entr(1)"
name: "entr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-entr/"
description: "entr – run arbitrary commands when files change"
---

<p><code>entr</code> – run arbitrary commands when files change</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>entr</code></td> <td>[<code>-acdnprsxz</code>] <var>utility</var> [<var>argument /_ ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A list of files provided on standard input, and the <var>utility</var> is executed using the supplied arguments if any of them change. <code>entr</code> waits for the child process to finish before responding to subsequent file system events. A TTY is also opened before entering the watch loop in order to support interactive utilities.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Respond to all events which occur while the <var>utility</var> is running. Without this option, <code>entr</code> consolidates events in order to avoid looping. This option has no effect in conjunction with the <code>-r</code> flag.</dd> 
<dt><code>-c</code></dt> 
<dd>Clear the screen before invoking the <var>utility</var> specified on the command line. Specify twice to erase the scrollback buffer.</dd> 
<dt><code>-d</code></dt> 
<dd>Track the parent directory of regular files provided as input. If specified twice, all new entries to a directory are recognized, otherwise files with names beginning with ‘<code>.</code>’ are ignored.</dd> 
<dt><code>-n</code></dt> 
<dd>Run in non-interactive mode. In this mode <code>entr</code> does not attempt to read from the TTY or change its properties.</dd> 
<dt><code>-p</code></dt> 
<dd>Postpone the first execution of the <var>utility</var> until a file is modified.</dd> 
<dt><code>-r</code></dt> 
<dd>Reload a persistent child process. As with the standard mode of operation, a <var>utility</var> which terminates is not executed again until a file system or keyboard event is processed. A process group is created to prevent shell scripts from masking signals. <code>entr</code> waits for the <var>utility</var> to exit to ensure that resources such as sockets have been closed. Control of the TTY is not transferred to the child process.</dd> 
<dt><code>-s</code></dt> 
<dd>Evaluate the first argument using the interpreter specified by the <code>SHELL</code> environment variable.</dd> 
<dt><code>-x</code></dt> 
<dd>Format custom exit status messages using a persistent <a href="/docs/linux/man/1-awk/">awk</a>(1) process. The path to the status script is defined by the environment variable <code>ENTR_STATUS_SCRIPT</code>. If the status script does not exist, <code>entr</code> will create an example. Shell commands and file redirection is not permitted by default, but may be enabled by specifying <code>-x</code> twice.</dd> 
<dt><code>-z</code></dt> 
<dd>Exit after the <var>utility</var> completes. When combined with <code>-r</code> the <var>utility</var> will be restarted again only in response to commands or file system events.</dd>
</dl>
<p>The first argument named <var>/_</var> is replaced with the absolute path of the first file to trigger an event. The first file under watch is used as the default. If the <code>-s</code> option is used, the name of the first file to trigger an event can be read from <var>$0</var>.</p> <h2>COMMANDS</h2>
<p><code>entr</code> listens for keyboard input and responds to the following commands:</p>
<dl> 
<dt>⟨<code>space</code>⟩</dt> 
<dd>Execute the utility immediately. If the <code>-</code><code>r</code> option is set this will terminate and restart the child process as if a file change event had occurred.</dd> 
<dt><code>q</code></dt> 
<dd>Quit; equivalent pressing ⟨<code>control-C</code>⟩.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>ENTR_STATUS_SCRIPT</code></dt> 
<dd>The path to the exit status script enabled by the <code>-x</code> option. By default $HOME/.entr/status.awk is evaluated.</dd> 
<dt><code>ENTR_RESTART_SIGNAL</code></dt> 
<dd>Signal used to terminate the <var>utility</var>. Supported signal names are <code>HUP</code>, <code>INT</code>, <code>QUIT</code>, <code>TERM</code>, <code>USR1</code> and <code>USR2</code>. The default is <code>SIGTERM</code>.</dd> 
<dt><code>EV_TRACE</code></dt> 
<dd>Print file system event messages.</dd> 
<dt><code>PAGER</code></dt> 
<dd>Set to /bin/cat by default to prevent interactive utilities from waiting for keyboard input if output does not fit on the screen.</dd> 
<dt><code>SHELL</code></dt> 
<dd>Specify the shell to use with the <code>-s</code> flag. The default is /bin/sh.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If the <code>-z</code> flag is set and the <var>utility</var> is successfully executed, the status of the child process is returned. If the child process was terminated by a signal, the exit status is the signal number plus 128.</p>
<p><code>entr</code> normally returns one of the following values:</p>
 <dl> 
<dt>0</dt> 
<dd>Normal termination after receiving <code>SIGINT</code></dd> 
<dt>1</dt> 
<dd>No regular files were provided as input or an error occurred</dd> 
<dt>2</dt> 
<dd>Files were added or removed from a directory</dd>
</dl> <h2>EXAMPLES</h2>
<p>Rebuild a project if source files change, limiting output to the first 20 lines:</p>

<p><code>$ find src/ | entr -s 'make | head -n 20'</code></p>
<p>Launch and auto-reload a node.js server:</p>

<p><code>$ ls *.js | entr -r node app.js</code></p>
<p>Clear the screen and run a query after the SQL script is updated:</p>

<p><code>$ echo my.sql | entr -cp psql -f /_</code></p>
<p>Rebuild project if a source file is modified or added to the src/ directory:</p>

<p><code>$ while sleep 0.1; do ls -d src src/*.rb | entr make; done</code></p>
<p>Auto-reload a web server, or terminate if the server exits</p>

<p><code>$ ls * | entr -rz ./httpd</code></p>
