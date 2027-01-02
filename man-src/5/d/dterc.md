---
title: "dterc(5)"
name: "dterc"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dterc/"
description: "dterc – Command and configuration language used by dte(1)"
---

<p>dterc – Command and configuration language used by <b>dte</b>(1)</p> <h2>SYNOPSIS</h2>
<p>Commands:</p><p>Configuration Commands: alias name command bind key [command] set [-gl] option [value] ... setenv name [value] hi [-c] name [fg-color [bg-color]] [attribute]... ft [-b|-c|-f|-i] filetype string... option [-r] filetype option value... include [-bq] file errorfmt [-i] compiler regexp [file|line|column|message|_]... load-syntax filename|filetype</p><p>Editor Commands: quit [-f|-p] [exitcode] suspend cd directory command [text] search [-Hnprw] [pattern] refresh</p><p>Buffer Management Commands: open [-g|-t] [-e encoding] [filename]... save [-fp] [-d|-u] [-b|-B] [-e encoding] [filename] close [-qw] [-f|-p] next prev view N|last move-tab N|left|right</p><p>Window Management Commands: wsplit [-bghnrt] [filename]... wclose [-f|-p] wnext wprev wresize [-h|-v] [N|+N|-- -N] wflip wswap</p><p>Movement Commands: left [-c] right [-c] up [-c|-l] down [-c|-l] pgup [-c|-l] pgdown [-c|-l] blkup [-c|-l] blkdown [-c|-l] word-fwd [-cs] word-bwd [-cs] bol [-cs] eol [-c] bof eof bolsf eolsf scroll-up scroll-down scroll-pgup scroll-pgdown center-view match-bracket line number tag [-r] [tag] msg [-n|-p]</p><p>Editing Commands: cut copy [-k] paste [-c] undo redo [choice] clear join new-line delete erase delete-eol [-n] erase-bol delete-word [-s] erase-word [-s] delete-line case [-l|-u] insert [-km] text replace [-bcgi] pattern replacement shift count wrap-paragraph [width] select [-bkl] unselect</p><p>External Commands: filter [-l] command [parameter]... pipe-from [-ms] command [parameter]... pipe-to [-l] command [parameter]... run [-ps] command [parameters]... compile [-1ps] errorfmt command [parameters]... eval command [parameter]... exec-open [-s] command [parameter]... exec-tag [-s] command [parameter]...</p><p>Other Commands: repeat count command [parameters]... toggle [-gv] option [values]... show [-c] type [key] macro action</p><p>Options:</p><p>Global options: case-sensitive-search [true] display-invisible [false] display-special [false] esc-timeout [100] 0...2000 filesize-limit [250] lock-files [true] newline [unix] select-cursor-char [true] scroll-margin [0] set-window-title [false] show-line-numbers [false] statusline-left [" %f%s%m%r%s%M"] statusline-right [" %y,%X %u %E%s%b%s%n %t %p "] tab-bar [true] utf8-bom [false]</p><p>Local options: brace-indent [false] filetype [none] indent-regex [""]</p><p>Local and global options: auto-indent [true] detect-indent [""] emulate-tab [false] expand-tab [false] file-history [true] indent-width [8] syntax [true] tab-width [8] text-width [72] ws-error [special]</p><h2>DESCRIPTION</h2>
<p>dterc is the language used in <b>dte</b>(1) configuration files (<b>~/.dte/rc</b>) and also in the command mode of the editor (Alt+x). The syntax of the language is quite similar to shell, but much simpler.</p>
<p>Commands are separated either by a newline or <b>;</b> character. To make a command span multiple lines in an rc file, escape the newline (put <b>\</b> at the end of the line).</p>
<p>Rc files can contain comments at the start of a line. Comments begin with a <b>#</b> character and can be indented, but they can't be put on the same line as a command.</p>
<p>Commands can contain environment variables. Variables always expand into a single argument even if they contain whitespace. Variables inside single or double quotes are NOT expanded. This makes it possible to bind keys to commands that contain variables (inside single or double quotes), which will be expanded just before the command is executed.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>alias x &quot;run chmod 755 $FILE&quot;
<b></b></pre> </dd>
</dl>
<p><b>$FILE</b> is expanded when the alias <i>x</i> is executed. The command works even if <b>$FILE</b> contains whitespace.</p> <h3>Special variables</h3>
<p>These variables are always defined and override environment variables of the same name.</p>
<p><b>$FILE</b></p>
<p>The filename of the current buffer (or an empty string if unsaved).</p>
<p><b>$FILETYPE</b></p>
<p>The value of the <b>filetype</b> option for the current buffer.</p>
<p><b>$LINENO</b></p>
<p>The line number of the cursor in the current buffer.</p>
<p><b>$WORD</b></p>
<p>The selected text or the word under the cursor.</p>
<p><b>$DTE_HOME</b></p>
<p>The user configuration directory. This is either the value of <b>$DTE_HOME</b> when the editor first started, or the default value (<b>$HOME/.dte</b>).</p> <h3>Single quoted strings</h3>
<p>Single quoted strings can't contain single quotes or escaped characters.</p> <h3>Double quoted strings</h3>
<p>Double quoted strings may contain the following escapes:</p>
<dl> 
<dt><b>\a</b>, <b>\b</b>, <b>\t</b>, <b>\n</b>, <b>\v</b>, <b>\f</b>, <b>\r</b></dt> 
<dd>Control characters (same as in C)</dd> 
<dt><b>\e</b></dt> 
<dd>Escape character</dd> 
<dt><b>\\</b></dt> 
<dd>Backslash</dd> 
<dt><b>\&quot;</b></dt> 
<dd>Double quote</dd> 
<dt><b>\x0a</b></dt> 
<dd>Hexadecimal byte value 0x0a. Note that <b>\x00</b> is not supported because strings are NUL-terminated.</dd> 
<dt><b>\u20ac</b></dt> 
<dd>Four hex digit Unicode code point U+20AC.</dd> 
<dt><b>\U000020ac</b></dt> 
<dd>Eight hex digit Unicode code point U+20AC.</dd>
</dl> <h2>COMMANDS</h2> <h3>Configuration Commands</h3>
<p>Configuration commands are used to customize certain aspects of the editor, for example adding key bindings, setting options, etc. These are the only commands allowed in user config files.</p>
<p><b>alias</b> <i>name</i> <i>command</i></p>
<p>Create an alias <i>name</i> for <i>command</i>.</p><p>Example:</p>
<dl> 
 
<dd> <pre>alias read 'pipe-from cat'
<i></i></pre> </dd>
</dl>
<p>Now you can run <b>read file.txt</b> to insert <b>file.txt</b> into the current buffer.</p> <p><b>bind</b> <i>key</i> [<i>command</i>]</p>
<p>Bind <i>command</i> to <i>key</i>. If no <i>command</i> is given then any existing binding for <i>key</i> is removed.</p><p>Special keys:</p>
<p>• <b>left</b> <br/> • <b>right</b> <br/> • <b>up</b> <br/> • <b>down</b> <br/> • <b>insert</b> <br/> • <b>delete</b> <br/> • <b>home</b> <br/> • <b>end</b> <br/> • <b>pgup</b> <br/> • <b>pgdown</b> <br/> • <b>begin</b> (keypad &quot;5&quot; with Num Lock off) <br/> • <b>enter</b> <br/> • <b>tab</b> <br/> • <b>space</b> <br/> • <b>F1</b>..<b>F12</b> <br/>
</p>
<p>Modifiers:</p>
<dl> 
<dt>Ctrl:</dt> 
<dd><b>C-X</b> or <b>^X</b></dd> 
<dt>Alt:</dt> 
<dd><b>M-X</b></dd> 
<dt>Shift:</dt> 
<dd><b>S-left</b></dd>
</dl> <p><b>set</b> [<b>-gl</b>] <i>option</i> [<i>value</i>] ...</p>
<p>Set <i>value</i> for <i>option</i>. Value can be omitted for boolean option to set it true. Multiple options can be set at once but then <i>value</i> must be given for every option.</p><p>There are three kinds of options.</p>
<p>1. Global options.</p>
<p>2. Local options. These are file specific options. Each open file has its own copies of the option values.</p>
<p>3. Options that have both global and local values. The Global value is just a default local value for opened files and is never used for anything else. Changing the global value does not affect any already opened files.</p>
<p>By default <b>set</b> changes both global and local values.</p>
<dl> 
<dt><b>-g</b></dt> 
<dd>Change only global option value</dd> 
<dt><b>-l</b></dt> 
<dd>Change only local option value of current file</dd>
</dl>
<p>In configuration files only global options can be set (no need to specify the <b>-g</b> flag).</p>
<p>See also: <b>toggle</b> and <b>option</b> commands.</p> <p><b>setenv</b> <i>name</i> [<i>value</i>]</p>
<p>Set (or unset) environment variable.</p>
<p><b>hi</b> [<b>-c</b>] <i>name</i> [<i>fg-color</i> [<i>bg-color</i>]] [<i>attribute</i>]...</p>
<p>Set highlight color.</p><p>The <i>name</i> argument can be a token name defined by a <b>dte-syntax</b>(5) file or one of the following, built-in highlight names:</p>
<p>• <b>default</b> <br/> • <b>nontext</b> <br/> • <b>noline</b> <br/> • <b>wserror</b> <br/> • <b>selection</b> <br/> • <b>currentline</b> <br/> • <b>linenumber</b> <br/> • <b>statusline</b> <br/> • <b>commandline</b> <br/> • <b>errormsg</b> <br/> • <b>infomsg</b> <br/> • <b>tabbar</b> <br/> • <b>activetab</b> <br/> • <b>inactivetab</b> <br/> • <b>dialog</b> <br/>
</p>
<p>The <i>fg-color</i> and <i>bg-color</i> arguments can be one of the following:</p>
<p>• No value (equivalent to <b>default</b>) <br/> • A numeric value between <b>-2</b> and <b>255</b> <br/> • A 256-color palette value in R/G/B notation (e.g. <b>0/3/5</b>) <br/> • A true color value in CSS-style #RRGGBB notation (e.g. <b>#ab90df</b>) <br/> • <b>keep</b> (<b>-2</b>) <br/> • <b>default</b> (<b>-1</b>) <br/> • <b>black</b> (<b>0</b>) <br/> • <b>red</b> (<b>1</b>) <br/> • <b>green</b> (<b>2</b>) <br/> • <b>yellow</b> (<b>3</b>) <br/> • <b>blue</b> (<b>4</b>) <br/> • <b>magenta</b> (<b>5</b>) <br/> • <b>cyan</b> (<b>6</b>) <br/> • <b>gray</b> (<b>7</b>) <br/> • <b>darkgray</b> (<b>8</b>) <br/> • <b>lightred</b> (<b>9</b>) <br/> • <b>lightgreen</b> (<b>10</b>) <br/> • <b>lightyellow</b> (<b>11</b>) <br/> • <b>lightblue</b> (<b>12</b>) <br/> • <b>lightmagenta</b> (<b>13</b>) <br/> • <b>lightcyan</b> (<b>14</b>) <br/> • <b>white</b> (<b>15</b>) <br/>
</p>
<p>Colors <b>16</b> to <b>231</b> correspond to R/G/B colors. Colors <b>232</b> to <b>255</b> are grayscale values.</p>
<p>If the terminal has limited support for rendering colors, the <i>fg-color</i> and <i>bg-color</i> arguments will fall back to the nearest supported color (unless the <b>-c</b> flag is used).</p>
<p>The <i>attribute</i> argument(s) can be any combination of the following:</p>
<p>• <b>bold</b> <br/> • <b>dim</b> <br/> • <b>italic</b> <br/> • <b>underline</b> <br/> • <b>strikethrough</b> <br/> • <b>blink</b> <br/> • <b>reverse</b> <br/> • <b>invisible</b> <br/> • <b>keep</b> <br/>
</p>
<p>The color and attribute value <b>keep</b> is useful in selected text to keep <i>fg-color</i> and attributes and change only <i>bg-color</i>.</p>
<p>NOTE: Because <b>keep</b> is both a color and an attribute you need to specify both <i>fg-color</i> and <i>bg-color</i> if you want to set the <b>keep</b> <i>attribute</i>.</p>
<p>Unset fg/bg colors are inherited from highlight color <b>default</b>. If you don't set fg/bg for the highlight color <b>default</b> then terminal's default fg/bg is used.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Do nothing at all if the terminal can't display <i>fg-color</i> and/or <i>bg-color</i> with full precision</dd>
</dl> <p><b>ft</b> [<b>-b</b>|<b>-c</b>|<b>-f</b>|<b>-i</b>] <i>filetype</i> <i>string</i>...</p>
<p>Add a filetype association. Filetypes are used to determine which syntax highlighter and local options to use when opening files.</p><p>By default <i>string</i> is interpreted as one or more filename extensions.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Interpret <i>string</i> as a file basename</dd> 
<dt><b>-c</b></dt> 
<dd>Interpret <i>string</i> as a <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) pattern and match against the contents of the first line of the file</dd> 
<dt><b>-f</b></dt> 
<dd>Interpret <i>string</i> as a <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) pattern and match against the full (absolute) filename</dd> 
<dt><b>-i</b></dt> 
<dd>Interpret <i>string</i> as a command interpreter name and match against the Unix shebang line (after removing any path prefix and/or version suffix)</dd>
</dl>
<p>Examples:</p>
<dl> 
 
<dd> <pre>ft c c h
ft -b make Makefile GNUmakefile
ft -c xml '&lt;\?xml'
ft -f mail '/tmpmsg-.*\.txt$'
ft -i lua lua luajit
<i></i></pre> </dd>
</dl>
<p>See also:</p>
<p>• The <b>option</b> command (below) <br/> • The <b>filetype</b> option (below) <br/> • The <b>dte-syntax</b>(5) man page <br/>
</p> <p><b>option</b> [<b>-r</b>] <i>filetype</i> <i>option</i> <i>value</i>...</p>
<p>Add automatic <i>option</i> for <i>filetype</i> (as previously registered with the <b>ft</b> command). Automatic options are set when files are are opened.</p><dl> 
<dt><b>-r</b></dt> 
<dd>Interpret <i>filetype</i> argument as a <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) pattern instead of a filetype and match against full filenames</dd>
</dl> <p><b>include</b> [<b>-bq</b>] <i>file</i></p>
<p>Read and execute commands from <i>file</i>.</p><dl> 
<dt><b>-b</b></dt> 
<dd>Read built-in <i>file</i> instead of reading from the filesystem</dd> 
<dt><b>-q</b></dt> 
<dd>Don't show an error message if <i>file</i> doesn't exist</dd>
</dl>
<p>Note: &quot;built-in files&quot; are config files bundled into the program binary. See the <b>-B</b> and <b>-b</b> flags in the <b>dte</b>(1) man page for more information.</p> <p><b>errorfmt</b> [<b>-i</b>] <i>compiler</i> <i>regexp</i> [file|line|column|message|_]...</p>
<p>Register a <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) pattern, for later use with the <b>compile</b> command.</p><p>When the <b>compile</b> command is invoked with a specific <i>compiler</i> name, the <i>regexp</i> pattern(s) previously registered with that name are used to parse messages from it's program output.</p>
<p>The <i>regexp</i> pattern should contain as many capture groups as there are extra arguments. These capture groups are used to parse the file, line, message, etc. from the output and, if possible, jump to the corresponding file position. To use parentheses in <i>regexp</i> but ignore the capture, use <b>_</b> as the extra argument.</p>
<p>Running <b>errorfmt</b> multiple times with the same <i>compiler</i> name appends each <i>regexp</i> to a list. When running <b>compile</b>, the entries in the specified list are checked for a match in the same order they were added.</p>
<p>For a basic example of usage, see the output of <b>dte -b compiler/go</b>.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Ignore this error</dd>
</dl> <p><b>load-syntax</b> <i>filename</i>|<i>filetype</i></p>
<p>Load a <b>dte-syntax</b>(5) file into the editor. If the argument contains a <b>/</b> character it's considered a filename.</p><p>Note: this command only loads a syntax file ready for later use. To actually apply a syntax highlighter to the current buffer, use the <b>set</b> command to change the <b>filetype</b> of the buffer instead, e.g. <b>set filetype html</b>.</p> <h3>Editor Commands</h3>
<p><b>quit</b> [<b>-f</b>|<b>-p</b>] [<i>exitcode</i>]</p>
<p>Quit the editor.</p><p>The exit status of the process is set to <i>exitcode</i>, which can be in the range <b>0</b>..<b>125</b>, or defaults to <b>0</b> if unspecified.</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force quit, even if there are unsaved files</dd> 
<dt><b>-p</b></dt> 
<dd>Prompt for confirmation if there are unsaved files</dd>
</dl> <p><b>suspend</b></p>
<p>Suspend the editor (run <b>fg</b> in the shell to resume).</p>
<p><b>cd</b> <i>directory</i></p>
<p>Change the working directory and update <b>$PWD</b> and <b>$OLDPWD</b>. Running <b>cd -</b> changes to the previous directory (<b>$OLDPWD</b>).</p>
<p><b>command</b> [<i>text</i>]</p>
<p>Enter command mode. If <i>text</i> is given then it is written to the command line (see the default <b>^L</b> key binding for why this is useful).</p>
<p><b>search</b> [<b>-Hnprw</b>] [<i>pattern</i>]</p>
<p>If no flags or just <b>-r</b> and no <i>pattern</i> given then dte changes to search mode where you can type a regular expression to search.</p><dl> 
<dt><b>-H</b></dt> 
<dd>Don't add <i>pattern</i> to search history</dd> 
<dt><b>-n</b></dt> 
<dd>Search next</dd> 
<dt><b>-p</b></dt> 
<dd>Search previous</dd> 
<dt><b>-r</b></dt> 
<dd>Start searching backwards</dd> 
<dt><b>-w</b></dt> 
<dd>Search word under cursor</dd>
</dl> <p><b>refresh</b></p>
<p>Trigger a full redraw of the screen.</p> <h3>Buffer Management Commands</h3>
<p><b>open</b> [<b>-g</b>|<b>-t</b>] [<b>-e</b> <i>encoding</i>] [<i>filename</i>]...</p>
<p>Open file. If <i>filename</i> is omitted, a new file is opened.</p><dl> 
<dt><b>-e</b> <i>encoding</i></dt> 
<dd>Set file <i>encoding</i>. See <b>iconv -l</b> for list of supported encodings.</dd> 
<dt><b>-g</b></dt> 
<dd>Perform <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) expansion on <i>filename</i>.</dd> 
<dt><b>-t</b></dt> 
<dd>Mark buffer as &quot;temporary&quot; (always closeable, without warnings for &quot;unsaved changes&quot;)</dd>
</dl> <p><b>save</b> [<b>-fp</b>] [<b>-d</b>|<b>-u</b>] [<b>-b</b>|<b>-B</b>] [<b>-e</b> <i>encoding</i>] [<i>filename</i>]</p>
<p>Save current buffer.</p><dl> 
<dt><b>-b</b></dt> 
<dd>Write byte order mark (BOM)</dd> 
<dt><b>-B</b></dt> 
<dd>Don't write byte order mark</dd> 
<dt><b>-d</b></dt> 
<dd>Save with DOS/CRLF line-endings</dd> 
<dt><b>-f</b></dt> 
<dd>Force saving read-only file</dd> 
<dt><b>-u</b></dt> 
<dd>Save with Unix/LF line-endings</dd> 
<dt><b>-p</b></dt> 
<dd>Open a command prompt if there's no specified or existing <i>filename</i></dd> 
<dt><b>-e</b> <i>encoding</i></dt> 
<dd>Set file <i>encoding</i>. See <b>iconv -l</b> for list of supported encodings.</dd>
</dl>
<p>See also: <b>newline</b> and <b>utf8-bom</b> global options</p> <p><b>close</b> [<b>-qw</b>] [<b>-f</b>|<b>-p</b>]</p>
<p>Close file.</p><dl> 
<dt><b>-f</b></dt> 
<dd>Force close file, even if it has unsaved changes</dd> 
<dt><b>-p</b></dt> 
<dd>Prompt for confirmation if the file has unsaved changes</dd> 
<dt><b>-q</b></dt> 
<dd>Quit if closing the last open file</dd> 
<dt><b>-w</b></dt> 
<dd>Close parent window if closing its last contained file</dd>
</dl> <p><b>next</b></p>
<p>Display next file.</p>
<p><b>prev</b></p>
<p>Display previous file.</p>
<p><b>view</b> <i>N</i>|<b>last</b></p>
<p>Display <i>N</i>th or last open file.</p>
<p><b>move-tab</b> <i>N</i>|<b>left</b>|<b>right</b></p>
<p>Move current tab to position <i>N</i> or 1 position left or right.</p> <h3>Window Management Commands</h3>
<p><b>wsplit</b> [<b>-bghnrt</b>] [<i>filename</i>]...</p>
<p>Split the current window.</p><p><i>filename</i> arguments will be opened in a manner similar to the <b>open</b> command. If there are no arguments, the contents of the new window will be an additional view of the current buffer.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Add new window before current instead of after.</dd> 
<dt><b>-g</b></dt> 
<dd>Perform <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) expansion on <i>filename</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Split horizontally instead of vertically.</dd> 
<dt><b>-n</b></dt> 
<dd>Create a new, empty buffer.</dd> 
<dt><b>-r</b></dt> 
<dd>Split root instead of current window.</dd> 
<dt><b>-t</b></dt> 
<dd>Mark buffer as &quot;temporary&quot; (always closeable, without warnings for &quot;unsaved changes&quot;)</dd>
</dl> <p><b>wclose</b> [<b>-f</b>|<b>-p</b>]</p>
<p>Close window.</p><dl> 
<dt><b>-f</b></dt> 
<dd>Force close window, even if it contains unsaved files</dd> 
<dt><b>-p</b></dt> 
<dd>Prompt for confirmation if there are unsaved files in the window</dd>
</dl> <p><b>wnext</b></p>
<p>Next window.</p>
<p><b>wprev</b></p>
<p>Previous window.</p>
<p><b>wresize</b> [<b>-h</b>|<b>-v</b>] [<i>N</i>|+<i>N</i>|-- -<i>N</i>]</p>
<p>If no parameter given, equalize window sizes in current frame.</p><dl> 
<dt><b>-h</b></dt> 
<dd>Resize horizontally</dd> 
<dt><b>-v</b></dt> 
<dd>Resize vertically</dd> 
<dt><i>N</i></dt> 
<dd>Set size of current window to <i>N</i> characters.</dd> 
<dt><b>+</b><i>N</i></dt> 
<dd>Increase size of current window by <i>N</i> characters.</dd> 
<dt><b>-</b><i>N</i></dt> 
<dd>Decrease size of current window by <i>N</i> characters. Use <b>--</b> to prevent the minus symbol being parsed as an option flag, e.g. <b>wresize -- -5</b>.</dd>
</dl> <p><b>wflip</b></p>
<p>Change from vertical layout to horizontal and vice versa.</p>
<p><b>wswap</b></p>
<p>Swap positions of this and next frame.</p> <h3>Movement Commands</h3>
<p>Movement commands are used to move the cursor position.</p>
<p>Several of these commands also have <b>-c</b> and <b>-l</b> flags to allow creating character/line selections. These 2 flags are noted in the command summaries below, but are only described once, as follows:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Select characters</dd> 
<dt><b>-l</b></dt> 
<dd>Select whole lines</dd>
</dl>
<p><b>left</b> [<b>-c</b>]</p>
<p>Move one column left.</p>
<p><b>right</b> [<b>-c</b>]</p>
<p>Move one column right.</p>
<p><b>up</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one line up.</p>
<p><b>down</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one line down.</p>
<p><b>pgup</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one page up.</p>
<p><b>pgdown</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one page down.</p>
<p><b>blkup</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one block up.</p><p>Note: a &quot;block&quot;, in this context, is somewhat akin to a paragraph. Blocks are delimited by one or more blank lines</p> <p><b>blkdown</b> [<b>-c</b>|<b>-l</b>]</p>
<p>Move one block down.</p>
<p><b>word-fwd</b> [<b>-cs</b>]</p>
<p>Move forward one word.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Skip special characters</dd>
</dl> <p><b>word-bwd</b> [<b>-cs</b>]</p>
<p>Move backward one word.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Skip special characters</dd>
</dl> <p><b>bol</b> [<b>-cs</b>]</p>
<p>Move to beginning of current line.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Move to beginning of indented text or beginning of line, depending on current cursor position.</dd>
</dl> <p><b>eol</b> [<b>-c</b>]</p>
<p>Move to end of current line.</p>
<p><b>bof</b></p>
<p>Move to beginning of file.</p>
<p><b>eof</b></p>
<p>Move to end of file.</p>
<p><b>bolsf</b></p>
<p>Incrementally move to beginning of line, then beginning of screen, then beginning of file.</p>
<p><b>eolsf</b></p>
<p>Incrementally move to end of line, then end of screen, then end of file.</p>
<p><b>scroll-up</b></p>
<p>Scroll view up one line. Keeps cursor position unchanged if possible.</p>
<p><b>scroll-down</b></p>
<p>Scroll view down one line. Keeps cursor position unchanged if possible.</p>
<p><b>scroll-pgup</b></p>
<p>Scroll one page up. Cursor position relative to top of screen is maintained. See also <b>pgup</b>.</p>
<p><b>scroll-pgdown</b></p>
<p>Scroll one page down. Cursor position relative to top of screen is maintained. See also <b>pgdown</b>.</p>
<p><b>center-view</b></p>
<p>Center view to cursor.</p>
<p><b>match-bracket</b></p>
<p>Move to the bracket character paired with the one under the cursor. The character under the cursor should be one of <b>{}[]()&lt;&gt;</b>.</p>
<p><b>line</b> <i>number</i></p>
<p>Go to line.</p>
<p><b>tag</b> [<b>-r</b>] [<i>tag</i>]</p>
<p>Save the current location and jump to the location of <i>tag</i>. If no <i>tag</i> argument is specified then the word under the cursor is used instead.</p><p>This command requires a <b>tags</b> file generated by <b><a href="/docs/linux/man/1-ctags/">ctags</a></b>(1). <b>tags</b> files are searched for in the current working directory and its parent directories.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>jump back to the previous location</dd>
</dl>
<p>See also: <b>msg</b> command.</p> <p><b>msg</b> [<b>-n</b>|<b>-p</b>]</p>
<p>Show latest, next (<b>-n</b>) or previous (<b>-p</b>) message. If its location is known (compile error or tag message) then the file will be opened and cursor moved to the location.</p><dl> 
<dt><b>-n</b></dt> 
<dd>Next message</dd> 
<dt><b>-p</b></dt> 
<dd>Previous message</dd>
</dl>
<p>See also: <b>compile</b> and <b>tag</b> commands.</p> <h3>Editing Commands</h3>
<p><b>cut</b></p>
<p>Cut current line or selection.</p>
<p><b>copy</b> [<b>-k</b>]</p>
<p>Copy current line or selection.</p><dl> 
<dt><b>-k</b></dt> 
<dd>Keep selection (by default, selections are lost after copying)</dd>
</dl> <p><b>paste</b> [<b>-c</b>]</p>
<p>Paste text previously copied by the <b>copy</b> or <b>cut</b> commands.</p><dl> 
<dt><b>-c</b></dt> 
<dd>Paste at the cursor position, even when the text was copied as a whole-line selection (where the usual default is to paste at the start of the next line)</dd>
</dl> <p><b>undo</b></p>
<p>Undo latest change.</p>
<p><b>redo</b> [<i>choice</i>]</p>
<p>Redo changes done by the <b>undo</b> command. If there are multiple possibilities a message is displayed:</p><dl> 
 
<dd> <pre>Redoing newest (2) of 2 possible changes.
<b></b></pre> </dd>
</dl>
<p>If the change was not the one you wanted, just run <b>undo</b> and then, for example, <b>redo 1</b>.</p> <p><b>clear</b></p>
<p>Clear current line.</p>
<p><b>join</b></p>
<p>Join selection or next line to current.</p>
<p><b>new-line</b></p>
<p>Insert empty line under current line.</p>
<p><b>delete</b></p>
<p>Delete character after cursor (or selection).</p>
<p><b>erase</b></p>
<p>Delete character before cursor (or selection).</p>
<p><b>delete-eol</b> [<b>-n</b>]</p>
<p>Delete to end of line.</p><dl> 
<dt><b>-n</b></dt> 
<dd>Delete newline if cursor is at end of line</dd>
</dl> <p><b>erase-bol</b></p>
<p>Erase to beginning of line.</p>
<p><b>delete-word</b> [<b>-s</b>]</p>
<p>Delete word after cursor.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Be more &quot;aggressive&quot;</dd>
</dl> <p><b>erase-word</b> [<b>-s</b>]</p>
<p>Erase word before cursor.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Be more &quot;aggressive&quot;</dd>
</dl> <p><b>delete-line</b></p>
<p>Delete current line.</p>
<p><b>case</b> [<b>-l</b>|<b>-u</b>]</p>
<p>Change text case. The default is to change lower case to upper case and vice versa.</p><dl> 
<dt><b>-l</b></dt> 
<dd>Lower case</dd> 
<dt><b>-u</b></dt> 
<dd>Upper case</dd>
</dl> <p><b>insert</b> [<b>-km</b>] <i>text</i></p>
<p>Insert <i>text</i> into the buffer.</p><dl> 
<dt><b>-k</b></dt> 
<dd>Insert one character at a time, as if manually typed. Normally <i>text</i> is inserted exactly as specified, but this option allows it to be affected by special input handling like auto-indents, whitespace trimming, line-by-line undo, etc.</dd> 
<dt><b>-m</b></dt> 
<dd>Move after inserted text</dd>
</dl> <p><b>replace</b> [<b>-bcgi</b>] <i>pattern</i> <i>replacement</i></p>
<p>Replace all instances of text matching <i>pattern</i> with the <i>replacement</i> text.</p><p>The <i>pattern</i> argument is a POSIX extended <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7).</p>
<p>The <i>replacement</i> argument is treated like a template and may contain several, special substitutions:</p>
<p>• Backslash sequences <b>\1</b> through <b>\9</b> are replaced by sub-strings that were &quot;captured&quot; (via parentheses) in the <i>pattern</i>. <br/> • The special character <b>&amp;</b> is replaced by the full string that was matched by <i>pattern</i>. <br/> • Literal <b>\</b> and <b>&amp;</b> characters can be inserted in <i>replacement</i> by escaping them (as <b>\\</b> and <b>\&amp;</b>). <br/> • All other characters in <i>replacement</i> represent themselves. <br/>
</p>
<p>Note: extra care must be taken when using double quotes for the <i>pattern</i> argument, since double quoted arguments have their own (higher precedence) backslash sequences.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Use basic instead of extended regex syntax</dd> 
<dt><b>-c</b></dt> 
<dd>Ask for confirmation before each replacement</dd> 
<dt><b>-g</b></dt> 
<dd>Replace all matches for each line (instead of just the first)</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case</dd>
</dl>
<p>Examples:</p>
<dl> 
 
<dd> <pre>replace 'Hello World' '&amp; (Hallo Welt)'
replace &quot;[ \t]+$&quot; ''
replace -cg '([^ ]+) +([^ ]+)' '\2 \1'
<b></b></pre> </dd>
</dl> <p><b>shift</b> <i>count</i></p>
<p>Shift current or selected lines by <i>count</i> indentation levels. Count is usually <b>-1</b> (decrease indent) or <b>1</b> (increase indent).</p><p>To specify a negative number, it's necessary to first disable option parsing with <b>--</b>, e.g. <b>shift -- -1</b>.</p> <p><b>wrap-paragraph</b> [<i>width</i>]</p>
<p>Format the current selection or paragraph under the cursor. If paragraph <i>width</i> is not given then the <b>text-width</b> option is used.</p><p>This command merges the selection into one paragraph. To format multiple paragraphs use the external <b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1) program with the <b>filter</b> command, e.g. <b>filter fmt -w 60</b>.</p> <p><b>select</b> [<b>-bkl</b>]</p>
<p>Enter selection mode. All movement commands while in this mode extend the selected area.</p><p>Note: A better way to create selections is to hold the Shift key whilst moving the cursor. The <b>select</b> command exists mostly as a fallback, for terminals with limited key binding support.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Select block between opening <b>{</b> and closing <b>}</b> curly braces</dd> 
<dt><b>-k</b></dt> 
<dd>Keep existing selections</dd> 
<dt><b>-l</b></dt> 
<dd>Select whole lines</dd>
</dl> <p><b>unselect</b></p>
<p>Unselect.</p> <h3>External Commands</h3>
<p><b>filter</b> [<b>-l</b>] <i>command</i> [<i>parameter</i>]...</p>
<p>Filter selected text or whole file through external <i>command</i>.</p><p>Example:</p>
<dl> 
 
<dd> <pre>filter sort -r
<i></i></pre> </dd>
</dl>
<p>Note that <i>command</i> is executed directly using <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3). To use shell features like pipes or redirection, use a shell interpreter as the <i>command</i>. For example:</p>
<dl> 
 
<dd> <pre>filter sh -c 'tr a-z A-Z | sed s/foo/bar/'
<i></i></pre> </dd>
</dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>Operate on current line instead of whole file, if there's no selection</dd>
</dl> <p><b>pipe-from</b> [<b>-ms</b>] <i>command</i> [<i>parameter</i>]...</p>
<p>Run external <i>command</i> and insert its standard output.</p><dl> 
<dt><b>-m</b></dt> 
<dd>Move after the inserted text</dd> 
<dt><b>-s</b></dt> 
<dd>Strip newline from end of output</dd>
</dl> <p><b>pipe-to</b> [<b>-l</b>] <i>command</i> [<i>parameter</i>]...</p>
<p>Run external <i>command</i> and pipe the selected text (or whole file) to its standard input.</p><p>Can be used to e.g. write text to the system clipboard:</p>
<dl> 
 
<dd> <pre>pipe-to xsel -b
<i></i></pre> </dd>
</dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>Operate on current line instead of whole file, if there's no selection</dd>
</dl> <p><b>run</b> [<b>-ps</b>] <i>command</i> [<i>parameters</i>]...</p>
<p>Run external <i>command</i>.</p><dl> 
<dt><b>-p</b></dt> 
<dd>Display &quot;Press any key to continue&quot; prompt</dd> 
<dt><b>-s</b></dt> 
<dd>Silent -- both <b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3) and <b><a href="/docs/linux/man/3-stdout/">stdout</a></b>(3) are redirected to <b>/dev/null</b></dd>
</dl> <p><b>compile</b> [<b>-1ps</b>] <i>errorfmt</i> <i>command</i> [<i>parameters</i>]...</p>
<p>Run external <i>command</i> and collect output messages. This can be used to run e.g. compilers, build systems, code search utilities, etc. and then jump to a file/line position for each message.</p><p>The <i>errorfmt</i> argument corresponds to a regex capture pattern previously specified by the <b>errorfmt</b> command. After <i>command</i> exits successfully, parsed messages can be navigated using the <b>msg</b> command.</p>
<dl> 
<dt><b>-1</b></dt> 
<dd>Read error messages from stdout instead of stderr</dd> 
<dt><b>-p</b></dt> 
<dd>Display &quot;Press any key to continue&quot; prompt</dd> 
<dt><b>-s</b></dt> 
<dd>Silent. Both <b><a href="/docs/linux/man/3-stderr/">stderr</a></b>(3) and <b><a href="/docs/linux/man/3-stdout/">stdout</a></b>(3) are redirected to <b>/dev/null</b></dd>
</dl>
<p>See also: <b>errorfmt</b> and <b>msg</b> commands.</p> <p><b>eval</b> <i>command</i> [<i>parameter</i>]...</p>
<p>Run external <i>command</i> and execute its standard output text as dterc commands.</p>
<p><b>exec-open</b> [<b>-s</b>] <i>command</i> [<i>parameter</i>]...</p>
<p>Run external <i>command</i> and open all filenames listed on its standard output.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Don't yield terminal control to the child process</dd>
</dl>
<p>Example uses:</p>
<dl> 
 
<dd> <pre>exec-open -s find . -type f -name *.h
exec-open -s git ls-files --modified
exec-open fzf -m --reverse
<b></b></pre> </dd>
</dl> <p><b>exec-tag</b> [<b>-s</b>] <i>command</i> [<i>parameter</i>]...</p>
<p>Run external <i>command</i> and then execute the <b>tag</b> command with its first line of standard output as the argument.</p><dl> 
<dt><b>-s</b></dt> 
<dd>Don't yield terminal control to the child process</dd>
</dl>
<p>Example uses:</p>
<dl> 
 
<dd> <pre>exec-tag -s echo main
exec-tag sh -c 'readtags -l | cut -f1 | sort | uniq | fzf --reverse'
<b></b></pre> </dd>
</dl> <h3>Other Commands</h3>
<p><b>repeat</b> <i>count</i> <i>command</i> [<i>parameters</i>]...</p>
<p>Run <i>command</i> <i>count</i> times.</p>
<p><b>toggle</b> [<b>-gv</b>] <i>option</i> [<i>values</i>]...</p>
<p>Toggle <i>option</i>. If list of <i>values</i> is not given then the option must be either boolean or enum.</p><dl> 
<dt><b>-g</b></dt> 
<dd>toggle global option instead of local</dd> 
<dt><b>-v</b></dt> 
<dd>display new value</dd>
</dl>
<p>If <i>option</i> has both local and global values then local is toggled unless <b>-g</b> is used.</p> <p><b>show</b> [<b>-c</b>] <i>type</i> [<i>key</i>]</p>
<p>Display current values for various configurable types.</p><p>The <i>type</i> argument can be one of:</p>
<dl> 
<dt><b>alias</b></dt> 
<dd>Show command aliases</dd> 
<dt><b>bind</b></dt> 
<dd>Show key bindings</dd> 
<dt><b>color</b></dt> 
<dd>Show highlight colors</dd> 
<dt><b>command</b></dt> 
<dd>Show command history</dd> 
<dt><b>env</b></dt> 
<dd>Show environment variables</dd> 
<dt><b>errorfmt</b></dt> 
<dd>Show compiler error formats</dd> 
<dt><b>ft</b></dt> 
<dd>Show filetype associations</dd> 
<dt><b>include</b></dt> 
<dd>Show built-in configs</dd> 
<dt><b>macro</b></dt> 
<dd>Show last recorded macro</dd> 
<dt><b>option</b></dt> 
<dd>Show option values</dd> 
<dt><b>search</b></dt> 
<dd>Show search history</dd> 
<dt><b>wsplit</b></dt> 
<dd>Show window dimensions</dd>
</dl>
<p>The <i>key</i> argument is the name of the entry to look up (e.g. the alias name). If this argument is omitted, the full list of entries of the specified <i>type</i> will be displayed in a new buffer.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>write value to command line (if possible)</dd>
</dl> <p><b>macro</b> <i>action</i></p>
<p>Record and replay command macros.</p><p>The <i>action</i> argument can be one of:</p>
<dl> 
<dt><b>record</b></dt> 
<dd>Begin recording</dd> 
<dt><b>stop</b></dt> 
<dd>Stop recording</dd> 
<dt><b>toggle</b></dt> 
<dd>Toggle recording on/off</dd> 
<dt><b>cancel</b></dt> 
<dd>Stop recording, without overwriting the previous macro</dd> 
<dt><b>play</b></dt> 
<dd>Replay the previously recorded macro</dd>
</dl>
<p>Once a macro has been recorded, it can be viewed in text form by running <b>show macro</b>.</p> <h2>OPTIONS</h2>
<p>Options can be changed using the <b>set</b> command. Enumerated options can also be <b>toggle</b>d. To see which options are enumerated, type &quot;toggle &quot; in command mode and press the tab key. You can also use the <b>option</b> command to set default options for specific file types.</p> <h3>Global options</h3>
<p><b>case-sensitive-search</b> [true]</p> <dl> 
<dt><b>false</b></dt> 
<dd>Search is case-insensitive.</dd> 
<dt><b>true</b></dt> 
<dd>Search is case-sensitive.</dd> 
<dt><b>auto</b></dt> 
<dd>If search string contains an uppercase letter search is case-sensitive, otherwise it is case-insensitive.</dd>
</dl> <p><b>display-invisible</b> [false]</p>
<p>Display invisible characters.</p>
<p><b>display-special</b> [false]</p>
<p>Display special characters.</p>
<p><b>esc-timeout</b> [100] 0...2000</p>
<p>When single escape is read from the terminal dte waits some time before treating the escape as a single keypress. The timeout value is in milliseconds.</p><p>Too long timeout makes escape key feel slow and too small timeout can cause escape sequences of for example arrow keys to be split and treated as multiple key presses.</p> <p><b>filesize-limit</b> [250]</p>
<p>Refuse to open any file with a size larger than this value (in mebibytes). Useful to prevent accidentally opening very large files, which can take a long time on some systems.</p>
<p><b>lock-files</b> [true]</p>
<p>Keep a record of open files, so that a warning can be shown if the same file is accidentally opened in multiple dte processes.</p><p>See also: the <b>FILES</b> section in the <b>dte</b>(1) man page.</p> <p><b>newline</b> [unix]</p>
<p>Whether to use LF (<b>unix</b>) or CRLF (<b>dos</b>) line-endings in newly created files.</p><p>Note: buffers opened from existing files will have their newline type detected automatically.</p> <p><b>select-cursor-char</b> [true]</p>
<p>Whether to include the character under the cursor in selections.</p>
<p><b>scroll-margin</b> [0]</p>
<p>Minimum number of lines to keep visible before and after cursor.</p>
<p><b>set-window-title</b> [false]</p>
<p>Set the window title to the filename of the current buffer (if the terminal supports it).</p>
<p><b>show-line-numbers</b> [false]</p>
<p>Show line numbers.</p>
<p><b>statusline-left</b> [&quot; %f%s%m%r%s%M&quot;]</p>
<p>Format string for the left aligned part of status line.</p><dl> 
<dt><b>%f</b></dt> 
<dd>Filename.</dd> 
<dt><b>%m</b></dt> 
<dd>Prints <b>*</b> if file is has been modified since last save.</dd> 
<dt><b>%r</b></dt> 
<dd>Prints <b>RO</b> for read-only buffers or <b>TMP</b> for temporary buffers.</dd> 
<dt><b>%y</b></dt> 
<dd>Cursor row.</dd> 
<dt><b>%Y</b></dt> 
<dd>Total rows in file.</dd> 
<dt><b>%x</b></dt> 
<dd>Cursor display column.</dd> 
<dt><b>%X</b></dt> 
<dd>Cursor column as characters. If it differs from cursor display column then both are shown (e.g. <b>2-9</b>).</dd> 
<dt><b>%p</b></dt> 
<dd>Position in percentage.</dd> 
<dt><b>%E</b></dt> 
<dd>File encoding.</dd> 
<dt><b>%M</b></dt> 
<dd>Miscellaneous status information.</dd> 
<dt><b>%n</b></dt> 
<dd>Line-ending (<b>LF</b> or <b>CRLF</b>).</dd> 
<dt><b>%N</b></dt> 
<dd>Line-ending (only if <b>CRLF</b>).</dd> 
<dt><b>%s</b></dt> 
<dd>Separator (a single space, unless the preceding format character expanded to an empty string).</dd> 
<dt><b>%S</b></dt> 
<dd>Like <b>%s</b>, but 3 spaces instead of 1.</dd> 
<dt><b>%t</b></dt> 
<dd>File type.</dd> 
<dt><b>%u</b></dt> 
<dd>Hexadecimal Unicode value value of character under cursor.</dd> 
<dt><b>%%</b></dt> 
<dd>Literal <b>%</b>.</dd>
</dl> <p><b>statusline-right</b> [&quot; %y,%X %u %E%s%b%s%n %t %p &quot;]</p>
<p>Format string for the right aligned part of status line.</p>
<p><b>tab-bar</b> [true]</p>
<p>Whether to show the tab-bar at the top of each window.</p>
<p><b>utf8-bom</b> [false]</p>
<p>Whether to write a byte order mark (BOM) in newly created UTF-8 files.</p><p>Note: buffers opened from existing UTF-8 files will have their BOM (or lack thereof) preserved as it was, unless overridden by the <b>save</b> command.</p> <h3>Local options</h3>
<p><b>brace-indent</b> [false]</p>
<p>Scan for <b>{</b> and <b>}</b> characters when calculating indentation size. Depends on the <b>auto-indent</b> option.</p>
<p><b>filetype</b> [none]</p>
<p>Type of file. Value must be previously registered using the <b>ft</b> command.</p>
<p><b>indent-regex</b> [&quot;&quot;]</p>
<p>If this <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) pattern matches the current line when enter is pressed and <b>auto-indent</b> is true then indentation is increased. Set to <b>&quot;&quot;</b> to disable.</p> <h3>Local and global options</h3>
<p>The global values for these options serve as the default values for local (per-file) options.</p>
<p><b>auto-indent</b> [true]</p>
<p>Automatically insert indentation when pressing enter. Indentation is copied from previous non-empty line. If also the <b>indent-regex</b> local option is set then indentation is automatically increased if the regular expression matches current line.</p>
<p><b>detect-indent</b> [&quot;&quot;]</p>
<p>Comma-separated list of indent widths (<b>1</b>-<b>8</b>) to detect automatically when a file is opened. Set to <b>&quot;&quot;</b> to disable. Tab indentation is detected if the value is not <b>&quot;&quot;</b>. Adjusts the following options if indentation style is detected: <b>emulate-tab</b>, <b>expand-tab</b>, <b>indent-width</b>.</p><p>Example:</p>
<dl> 
 
<dd> <pre>set detect-indent 2,3,4,8
<b></b></pre> </dd>
</dl> <p><b>emulate-tab</b> [false]</p>
<p>Make <b>delete</b>, <b>erase</b> and moving <b>left</b> and <b>right</b> inside indentation feel as if there were tabs instead of spaces.</p>
<p><b>expand-tab</b> [false]</p>
<p>Convert tab to spaces on insert.</p>
<p><b>file-history</b> [true]</p>
<p>Save and restore cursor positions for previously opened files.</p><p>See also: the <b>FILES</b> section in the <b>dte</b>(1) man page.</p> <p><b>indent-width</b> [8]</p>
<p>Size of indentation in spaces.</p>
<p><b>syntax</b> [true]</p>
<p>Use syntax highlighting.</p>
<p><b>tab-width</b> [8]</p>
<p>Width of tab. Recommended value is <b>8</b>. If you use other indentation size than <b>8</b> you should use spaces to indent.</p>
<p><b>text-width</b> [72]</p>
<p>Preferred width of text. Used as the default argument for the <b>wrap-paragraph</b> command.</p>
<p><b>ws-error</b> [special]</p>
<p>Comma-separated list of flags that describe which whitespace errors should be highlighted. Set to <b>&quot;&quot;</b> to disable.</p><dl> 
<dt><b>auto-indent</b></dt> 
<dd>If the <b>expand-tab</b> option is enabled then this is the same as <b>tab-after-indent,tab-indent</b>. Otherwise it's the same as <b>space-indent</b>.</dd> 
<dt><b>space-align</b></dt> 
<dd>Highlight spaces used for alignment after tab indents as errors.</dd> 
<dt><b>space-indent</b></dt> 
<dd>Highlight space indents as errors. Note that this still allows using less than <b>tab-width</b> spaces at the end of indentation for alignment.</dd> 
<dt><b>tab-after-indent</b></dt> 
<dd>Highlight tabs used anywhere other than indentation as errors.</dd> 
<dt><b>tab-indent</b></dt> 
<dd>Highlight tabs in indentation as errors. If you set this you most likely want to set &quot;tab-after-indent&quot; too.</dd> 
<dt><b>special</b></dt> 
<dd>Display all characters that look like regular space as errors. One of these characters is no-break space (U+00A0), which is often accidentally typed (AltGr+space in some keyboard layouts).</dd> 
<dt><b>trailing</b></dt> 
<dd>Highlight trailing whitespace characters at the end of lines as errors.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dte</b>(1), <b>dte-syntax</b>(5)</p> <h2>AUTHORS</h2>
<p>Craig Barnes <br/> Timo Hirvonen</p>
