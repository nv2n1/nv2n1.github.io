---

title: "nvim(1)"
name: "nvim"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvim/"
description: "nvim – edit text"
---

<p><code>nvim</code> – edit text</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nvim</code></td> <td>[<var>options</var>] [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>nvim</code></td> <td>[<var>options</var>] <code>-</code></td> </tr>
</table><table> <tr> <td><code>nvim</code></td> <td>[<var>options</var>] <code>-t</code> <var>tag</var></td> </tr>
</table><table> <tr> <td><code>nvim</code></td> <td>[<var>options</var>] <code>-q</code> [<var>errorfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nvim</code> is a text editor based on Vim. Start <code>nvim</code> followed by any number of options and/or files:</p>

<p><code>nvim [options] [file ...]</code></p>
<p>Commands in <code>nvim</code> begin with colon (‘:’). Type “:help subject” to get help on a specific subject. Use &lt;Tab&gt; and CTRL-D to complete subjects (“:help cmdline-completion”).</p>
<p>The “quickref” help section is a condensed reference of editor features:</p>
<p><code>:help quickref</code></p>
<p>If you are new to Vim/Nvim, start with the 30-minute tutorial:</p>
<p><code>:Tutor</code></p>
<p>After installing/updating Nvim, it's a good idea to run the self-check:</p>
<p><code>:checkhealth</code></p>
<dl> 
<dt><var>file ...</var></dt> 
<dd>File(s) to edit. Opens one buffer per file. To switch between buffers, use the <code>:next</code> and <code>:previous</code> commands.</dd> 
<dt><code>-</code></dt> 
<dd>Reads text from standard input until <code>EOF</code>, then opens a buffer with that text. User input is read from standard error, which should be a terminal.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-t</code> <var>tag</var></dt> 
<dd>Finds <var>tag</var> in the tags file, the associated file becomes the current file and the associated command is executed. Cursor is positioned at the tag location in the file. <code>:help tag-commands</code></dd> 
<dt><code>-q</code> [<var>errorfile</var>]</dt> 
<dd>QuickFix mode. Display the first error in <var>errorfile</var>. If <var>errorfile</var> is omitted, the value of the 'errorfile' option is used (defaults to <code>errors.err</code>). Further errors can be jumped to with the <code>:cnext</code> command. <code>:help quickfix</code></dd> 
<dt><code>--</code></dt> 
<dd>End of options. Remaining arguments are treated as literal file names, including filenames starting with hyphen (‘-’).</dd> 
<dt><code>-e</code></dt> 
<dd>Ex mode, reading stdin as Ex commands. <code>:help Ex-mode</code></dd> 
<dt><code>-E</code></dt> 
<dd>Ex mode, reading stdin as text. <code>:help Ex-mode</code></dd> 
<dt><code>-es</code></dt> 
<dd>Silent (non-interactive) Ex mode, reading stdin as Ex commands. Useful for scripting because it does NOT start a UI, unlike <code>-e</code>. <code>:help silent-mode</code></dd> 
<dt><code>-Es</code></dt> 
<dd>Silent (non-interactive) Ex mode, reading stdin as text. Useful for scripting because it does NOT start a UI, unlike <code>-E</code>. <code>:help silent-mode</code></dd> 
<dt><code>-d</code></dt> 
<dd>Diff mode. Show the difference between two to eight files, similar to <a href="/docs/linux/man/1-sdiff/">sdiff</a>(1). <code>:help diff</code></dd> 
<dt><code>-R</code></dt> 
<dd>Read-only mode. Sets the 'readonly' option. Implies <code>-n</code>. Buffers can still be edited, but cannot be written to disk if already associated with a file. To overwrite a file, add an exclamation mark to the relevant Ex command, such as <code>:w!</code>. <code>:help 'readonly'</code></dd> 
<dt><code>-m</code></dt> 
<dd>Resets the 'write' option, to disable file modifications. Writing to a file is disabled, but buffers can still be modified.</dd> 
<dt><code>-M</code></dt> 
<dd>Resets the 'write' and 'modifiable' options, to disable file and buffer modifications.</dd> 
<dt><code>-b</code></dt> 
<dd>Binary mode. <code>:help edit-binary</code></dd> 
<dt><code>-A</code></dt> 
<dd>Arabic mode. Sets the 'arabic' option.</dd> 
<dt><code>-H</code></dt> 
<dd>Hebrew mode. Sets the 'hkmap' and 'rightleft' options.</dd> 
<dt><code>-V</code>[<var>N</var>][<var>file</var>]</dt> 
<dd>Verbose mode. Prints debug messages. <var>N</var> is the 'verbose' level, defaults to <code>10</code>. If <var>file</var> is specified, append messages to <var>file</var> instead of printing them. <code>:help 'verbose'</code></dd> 
<dt><code>-D</code></dt> 
<dd>Vimscript debug mode. Started when executing the first command from a script. <code>:help debug-mode</code></dd> 
<dt><code>-n</code></dt> 
<dd>Disable the use of swap files. Sets the 'updatecount' option to <code>0</code>. Can be useful for editing files on a slow medium.</dd> 
<dt><code>-r</code> [<var>file</var>]</dt> 
<dd>Recovery mode. If <var>file</var> is omitted then list swap files with recovery information. Otherwise the swap file <var>file</var> is used to recover a crashed session. The swap file has the same name as the file it's associated with, but with ‘.swp’ appended. <code>:help recovery</code></dd> 
<dt><code>-L</code> [<var>file</var>]</dt> 
<dd>Alias for <code>-r</code>.</dd> 
<dt><code>-u</code> <var>vimrc</var></dt> 
<dd>Use <var>vimrc</var> instead of the default ~/.config/nvim/init.vim. If <var>vimrc</var> is <code>NORC</code>, do not load any initialization files (except plugins). If <var>vimrc</var> is <code>NONE</code>, loading plugins is also skipped. <code>:help initialization</code></dd> 
<dt><code>-i</code> <var>shada</var></dt> 
<dd>Use <var>shada</var> instead of the default ~/.local/state/nvim/shada/main.shada. If <var>shada</var> is <code>NONE</code>, do not read or write a ShaDa file. <code>:help shada</code></dd> 
<dt><code>--noplugin</code></dt> 
<dd>Skip loading plugins (by setting the 'noloadplugins' option). Implied by <code>-u NONE</code>.</dd> 
<dt><code>--clean</code></dt> 
<dd>Start Nvim with “factory defaults” (only builtin plugins, no user config/plugins, no shada). <code>:help --clean</code></dd> 
<dt><code>-o</code>[<var>N</var>]</dt> 
<dd>Open <var>N</var> windows stacked horizontally. If <var>N</var> is omitted, open one window for each file. If <var>N</var> is less than the number of file arguments, allocate windows for the first <var>N</var> files and hide the rest.</dd> 
<dt><code>-O</code>[<var>N</var>]</dt> 
<dd>Like <code>-o</code>, but tile windows vertically.</dd> 
<dt><code>-p</code>[<var>N</var>]</dt> 
<dd>Like <code>-o</code>, but for tab pages.</dd> 
<dt><code>+</code>[<var>linenum</var>]</dt> 
<dd>For the first file, position the cursor on line <var>linenum</var>. If <var>linenum</var> is omitted, position the cursor on the last line of the file. <code>+5</code> and <code>-c 5</code> on the command-line are equivalent to <code>:5</code> inside <code>nvim</code>.</dd> 
<dt><code>+/</code>[<var>pattern</var>]</dt> 
<dd>For the first file, position the cursor on the first occurrence of <var>pattern</var>. If <var>pattern</var> is omitted, the most recent search pattern is used (if any). <code>+/foo</code> and <code>-c /foo</code> on the command-line are equivalent to <code>/foo</code> and <code>:/foo</code> inside <code>nvim</code>. <code>:help search-pattern</code></dd> 
<dt><code>+</code><var>command</var>, <code>-c</code> <var>command</var></dt> 
<dd>Execute <var>command</var> after reading the first file. Up to 10 instances allowed. &quot;<code>+foo</code>&quot; and <code>-c &quot;foo&quot;</code> are equivalent.</dd> 
<dt><code>--cmd</code> <var>command</var></dt> 
<dd>Like <code>-c</code>, but execute <var>command</var> before processing any vimrc. Up to 10 instances of these can be used independently from instances of <code>-c</code>.</dd> 
<dt><code>-l</code> <var>script</var> [<var>args</var>]</dt> 
<dd>Execute Lua <var>script</var> with optional [<var>args</var>] after processing any preceding Nvim startup arguments. All [<var>args</var>] are treated as script arguments and are passed literally to Lua, that is, <code>-l</code> stops processing of Nvim arguments. <code>:help -l</code></dd> 
<dt><code>-S</code> [<var>session</var>]</dt> 
<dd>Execute <var>session</var> after the first file argument has been read. If <var>session</var> filename ends with .lua it is executed as Lua instead of Vimscript. Equivalent to <code>-c &quot;source session&quot;</code>. <var>session</var> cannot start with a hyphen (‘-’). If <var>session</var> is omitted then Session.vim is used, if found. <code>:help session-file</code></dd> 
<dt><code>-s</code> <var>scriptin</var></dt> 
<dd>Read normal mode commands from <var>scriptin</var>. The same can be done with the command <code>:source! scriptin</code>. If the end of the file is reached before <code>nvim</code> exits, further characters are read from the keyboard.</dd> 
<dt><code>-w</code> <var>scriptout</var></dt> 
<dd>Append all typed characters to <var>scriptout</var>. Can be used for creating a script to be used with <code>-s</code> or <code>:source!</code>.</dd> 
<dt><code>-W</code> <var>scriptout</var></dt> 
<dd>Like <code>-w</code>, but truncate <var>scriptout</var>.</dd> 
<dt><code>--startuptime</code> <var>file</var></dt> 
<dd>During startup, append timing messages to <var>file</var>. Can be used to diagnose slow startup times.</dd> 
<dt><code>--api-info</code></dt> 
<dd>Dump API metadata serialized to msgpack and exit.</dd> 
<dt><code>--embed</code></dt> 
<dd>Use standard input and standard output as a msgpack-rpc channel. <code>:help --embed</code></dd> 
<dt><code>--headless</code></dt> 
<dd>Do not start a UI. When supplied with <code>--embed</code> this implies that the embedding application does not intend to (immediately) start a UI. Also useful for “scraping” messages in a pipe. <code>:help --headless</code></dd> 
<dt><code>--listen</code> <var>address</var></dt> 
<dd>Start RPC server on this pipe or TCP socket.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print usage information and exit.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>NVIM_APPNAME</code></dt> 
<dd>The name of sub-directories used within each XDG user directory. Defaults to <code>nvim</code>. <code>:help $NVIM_APPNAME</code></dd> 
<dt><code>NVIM_LOG_FILE</code></dt> 
<dd>Low-level log file, usually found at ~/.local/state/nvim/nvim.log. <code>:help $NVIM_LOG_FILE</code></dd> 
<dt><code>VIM</code></dt> 
<dd>Used to locate user files, such as init.vim. System-dependent. <code>:help $VIM</code></dd> 
<dt><code>VIMRUNTIME</code></dt> 
<dd>Used to locate runtime files (documentation, syntax highlighting, etc.).</dd> 
<dt><code>XDG_CONFIG_HOME</code></dt> 
<dd>Path to the user-local configuration directory, see FILES. Defaults to ~/.config. <code>:help xdg</code></dd> 
<dt><code>XDG_STATE_HOME</code></dt> 
<dd>Like <code>XDG_CONFIG_HOME</code>, but used to store data not generally edited by the user, namely swap, backup, and ShaDa files. Defaults to ~/.local/state. <code>:help xdg</code></dd> 
<dt><code>XDG_DATA_HOME</code></dt> 
<dd>Like <code>XDG_CONFIG_HOME</code>, but used to store data not generally edited by the user, things like runtime files. Defaults to ~/.local/share. <code>:help xdg</code></dd> 
<dt><code>VIMINIT</code></dt> 
<dd>Ex commands to be executed at startup. <code>:help VIMINIT</code></dd> 
<dt><code>SHELL</code></dt> 
<dd>Used to initialize the 'shell' option, which decides the default shell used by features like <code>:terminal</code>, <code>:!</code>, and <code>system()</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.config/nvim/init.lua</dt> 
<dd>User-local <code>nvim</code> Lua configuration file.</dd> 
<dt>~/.config/nvim</dt> 
<dd>User-local <code>nvim</code> configuration directory. See also <code>XDG_CONFIG_HOME</code>.</dd> 
<dt>$VIM/sysinit.vim</dt> 
<dd>System-global <code>nvim</code> configuration file.</dd> 
<dt>$VIM</dt> 
<dd>System-global <code>nvim</code> runtime directory.</dd>
</dl> <h2>AUTHORS</h2>
<p>Nvim was started by Thiago de Arruda. Most of Vim was written by Bram Moolenaar. Vim is based on Stevie, worked on by Tim Thompson, Tony Andrews, and G.R. (Fred) Walter. <code>:help credits</code></p>
