---

title: "tcsh(1)"
name: "tcsh"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcsh/"
description: "tcsh – C shell with file name completion and command line editing"
---

<p><code>tcsh</code> – C shell with file name completion and command line editing</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcsh</code></td> <td>[<code>-bcdefFimnqstvVxX</code>] [<code>-D</code><var>name</var>[=<var>value</var>]] [<var>arg</var>] ...</td> </tr>
</table><table> <tr> <td><code>tcsh</code></td> <td><code>-l</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tcsh</code> is an enhanced but completely compatible version of the Berkeley UNIX C shell, <a href="/docs/linux/man/1-csh/">csh</a>(1). It is a command language interpreter usable both as an interactive login shell and a shell script command processor. It includes a command-line editor (see The command-line editor (+)), programmable word completion (see Completion and listing (+)), spelling correction (see Spelling correction (+)), a history mechanism (see History substitution), job control (see Jobs) and a C-like syntax. The NEW FEATURES (+) section describes major enhancements of <code>tcsh</code> over <a href="/docs/linux/man/1-csh/">csh</a>(1). Throughout this manual, features of <code>tcsh</code> not found in most <a href="/docs/linux/man/1-csh/">csh</a>(1) implementations (specifically, the 4.4BSD <a href="/docs/linux/man/1-csh/">csh</a>(1)) are labeled with ‘(+)’, and features which are present in <a href="/docs/linux/man/1-csh/">csh</a>(1) but not usually documented are labeled with ‘(u)’.</p> <h3>Argument list processing</h3>
<p>If the first argument (argument 0) to the shell is ‘<code>-</code>’ then it is a login shell. A login shell can be also specified by invoking the shell with the <code>-l</code> flag as the only argument.</p>
<p>The rest of the flag arguments are interpreted as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Forces a “break” from option processing, causing any further shell arguments to be treated as non-option arguments. The remaining arguments will not be interpreted as shell options. This may be used to pass options to a shell script without confusion or possible subterfuge. The shell will not run a set-user ID script without this option.</dd> 
<dt><code>-c</code></dt> 
<dd>Commands are read from the following argument (which must be present, and must be a single argument), stored in the <code>command</code> shell variable for reference, and executed. Any remaining arguments are placed in the <code>argv</code> shell variable.</dd> 
<dt><code>-d</code></dt> 
<dd>The shell loads the directory stack from ~/.cshdirs as described under Startup and shutdown, whether or not it is a login shell. (+)</dd> 
<dt><code>-D</code><var>name</var>[=<var>value</var>]</dt> 
<dd>Sets the environment variable <var>name</var> to <var>value</var>. (Domain/OS only) (+)</dd> 
<dt><code>-e</code></dt> 
<dd>The shell exits if any invoked command terminates abnormally or yields a non-zero exit status.</dd> 
<dt><code>-f</code></dt> 
<dd>The shell does not load any resource or startup files, or perform any command hashing, and thus starts faster.</dd> 
<dt><code>-F</code></dt> 
<dd>The shell uses <a href="/docs/linux/man/2-fork/">fork</a>(2) instead of <a href="/docs/linux/man/2-vfork/">vfork</a>(2) to spawn processes. (+)</dd> 
<dt><code>-i</code></dt> 
<dd>The shell is interactive and prompts for its top-level input, even if it appears to not be a terminal. Shells are interactive without this option if their inputs and outputs are terminals.</dd> 
<dt><code>-l</code></dt> 
<dd>The shell is a login shell. Applicable only if <code>-l</code> is the only flag specified.</dd> 
<dt><code>-m</code></dt> 
<dd>The shell loads ~/.tcshrc even if it does not belong to the effective user. Newer versions of <a href="/docs/linux/man/1-su/">su</a>(1) can pass <code>-m</code> to the shell. (+)</dd> 
<dt><code>-n</code></dt> 
<dd>The shell parses commands but does not execute them. This aids in debugging shell scripts.</dd> 
<dt><code>-q</code></dt> 
<dd>The shell accepts SIGQUIT (see Signal handling) and behaves when it is used under a debugger. Job control is disabled. (u)</dd> 
<dt><code>-s</code></dt> 
<dd>Command input is taken from the standard input.</dd> 
<dt><code>-t</code></dt> 
<dd>The shell reads and executes a single line of input. A ‘<code>\</code>’ may be used to escape the newline at the end of this line and continue onto another line.</dd> 
<dt><code>-v</code></dt> 
<dd>Sets the <code>verbose</code> shell variable, so that command input is echoed after history substitution.</dd> 
<dt><code>-x</code></dt> 
<dd>Sets the <code>echo</code> shell variable, so that commands are echoed immediately before execution.</dd> 
<dt><code>-V</code></dt> 
<dd>Sets the <code>verbose</code> shell variable even before executing ~/.tcshrc.</dd> 
<dt><code>-X</code></dt> 
<dd>Is to <code>-x</code> as <code>-V</code> is to <code>-v</code>.</dd> 
<dt><code>--help</code></dt> 
<dd>Print a help message on the standard output and exit. (+)</dd> 
<dt><code>--version</code></dt> 
<dd>Print the version/platform/compilation options on the standard output and exit. This information is also contained in the <code>version</code> shell variable. (+)</dd>
</dl>
<p>After processing of flag arguments, if arguments remain but none of the <code>-c</code>, <code>-i</code>, <code>-s</code>, or <code>-t</code> options were given, the first argument is taken as the name of a file of commands, or “script”, to be executed. The shell opens this file and saves its name for possible resubstitution by ‘<code>$0</code>’. Because many systems use either the standard version 6 or version 7 shells whose shell scripts are not compatible with this shell, the shell uses such a “standard” shell to execute a script whose first character is not a ‘<code>#</code>’, i.e., that does not start with a comment.</p>
<p>Remaining arguments are placed in the <code>argv</code> shell variable.</p> <h3>Startup and shutdown</h3>
<p>A login shell begins by executing commands from the system files /etc/csh.cshrc and /etc/csh.login. It then executes commands from files in the user's home directory: first ~/.tcshrc (+) or, if ~/.tcshrc is not found, ~/.cshrc, then the contents of ~/.history (or the value of the <code>histfile</code> shell variable) are loaded into memory, then ~/.login, and finally ~/.cshdirs (or the value of the <code>dirsfile</code> shell variable) (+). The shell may read /etc/csh.login before instead of after /etc/csh.cshrc, and ~/.login before instead of after ~/.tcshrc or ~/.cshrc and ~/.history, if so compiled; see the <code>version</code> shell variable. (+)</p>
<p>Non-login shells read only /etc/csh.cshrc and ~/.tcshrc or ~/.cshrc on startup.</p>
<p>For examples of startup files, please consult: <a href="http://tcshrc.sourceforge.net">http://tcshrc.sourceforge.net</a></p>
<p>Commands like <a href="/docs/linux/man/1-stty/">stty</a>(1) and <a href="/docs/linux/man/1-tset/">tset</a>(1), which need be run only once per login, usually go in one's ~/.login file. Users who need to use the same set of files with both <a href="/docs/linux/man/1-csh/">csh</a>(1) and <code>tcsh</code> can have only a ~/.cshrc which checks for the existence of the <code>tcsh</code> shell variable before using <code>tcsh</code>-specific commands, or can have both a ~/.cshrc and a ~/.tcshrc which <code>source</code>s (see the builtin command) ~/.cshrc. The rest of this manual uses ~/.tcshrc to mean ~/.tcshrc or, if ~/.tcshrc is not found, ~/.cshrc.</p>
<p>In the normal case, the shell begins reading commands from the terminal, prompting with</p>
<p><code><code>&gt; </code></code></p>
<p>(Processing of arguments and the use of the shell to process files containing command scripts are described later.) The shell repeatedly reads a line of command input, breaks it into words, places it on the command history list, parses it and executes each command in the line.</p>
<p>One can log out by typing <code>^D</code> on an empty line, <code>logout</code> or <code>login</code> or via the shell's autologout mechanism (see the <code>autologout</code> shell variable). When a login shell terminates it sets the <code>logout</code> shell variable to ‘<code>normal</code>’ or ‘<code>automatic</code>’ as appropriate, then executes commands from the files /etc/csh.logout and ~/.logout. The shell may drop DTR on logout if so compiled; see the <code>version</code> shell variable.</p>
<p>The names of the system login and logout files vary from system to system for compatibility with different <a href="/docs/linux/man/1-csh/">csh</a>(1) variants; see FILES.</p> <h3>Editing</h3>
<p>We first describe The command-line editor (+). The Completion and listing (+) and Spelling correction (+) sections describe two sets of functionality that are implemented as editor commands but which deserve their own treatment. Finally, Editor commands (+) lists and describes the editor commands specific to the shell and their default bindings.</p> <h3>The command-line editor (+)</h3>
<p>Command-line input can be edited using key sequences much like those used in <a href="/docs/linux/man/1-emacs/">emacs</a>(1) or <a href="/docs/linux/man/1-vi/">vi</a>(1). The editor is active only when the <code>edit</code> shell variable is set, which it is by default in interactive shells. The <code>bindkey</code> builtin can display and change key bindings to editor commands (see Editor commands (+)). <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-style key bindings are used by default (unless the shell was compiled otherwise; see the <code>version</code> shell variable), but <code>bindkey</code> can change the key bindings to <a href="/docs/linux/man/1-vi/">vi</a>(1)-style bindings en masse.</p>
<p>The shell always binds the arrow keys (as defined in the <code>TERMCAP</code> environment variable) to editor commands:</p>
 <dl> 
<dt><b>Key</b></dt> 
<dd><b>Editor command</b>  </dd> 
<dt><code>down</code></dt> 
<dd><code>down-history</code></dd> 
<dt><code>up</code></dt> 
<dd><code>up-history</code></dd> 
<dt><code>left</code></dt> 
<dd><code>backward-char</code></dd> 
<dt><code>right</code></dt> 
<dd><code>forward-char</code></dd>
</dl> <p>unless doing so would alter another single-character binding. One can set the arrow key escape sequences to the empty string with <code>settc</code> to prevent these bindings. The ANSI/VT100 sequences for arrow keys are always bound.</p>
<p>Other key bindings are, for the most part, what <a href="/docs/linux/man/1-emacs/">emacs</a>(1) and <a href="/docs/linux/man/1-vi/">vi</a>(1) users would expect and can easily be displayed by <code>bindkey</code>, so there is no need to list them here. Likewise, <code>bindkey</code> can list the editor commands with a short description of each. Certain key bindings have different behavior depending if <a href="/docs/linux/man/1-emacs/">emacs</a>(1) or <a href="/docs/linux/man/1-vi/">vi</a>(1)-style bindings are being used; see <code>vimode</code> for more information.</p>
<p>Note that editor commands do not have the same notion of a “word” as does the shell. The editor delimits words with any non-alphanumeric characters not in the shell variable <code>wordchars</code>, while the shell recognizes only whitespace and some of the characters with special meanings to it, listed under Lexical structure.</p> <h3>Completion and listing (+)</h3>
<p>The shell is often able to complete words when given a unique abbreviation. For example, typing part of a word</p>
<p><code>ls /usr/lost</code></p><p>and hit the tab key to run the <code>complete-word</code> editor command. The shell completes the filename /usr/lost to /usr/lost+found/, replacing the incomplete word with the complete word in the input buffer. (Note the terminal ‘/’; completion adds a ‘<code>/</code>’ to the end of completed directories and a space to the end of other completed words, to speed typing and provide a visual indicator of successful completion. The <code>addsuffix</code> shell variable can be unset to prevent this.) If no match is found (perhaps /usr/lost+found doesn't exist), the terminal bell rings. If the word is already complete (perhaps there is a /usr/lost on your system, or perhaps you were thinking too far ahead and typed the whole thing) a ‘<code>/</code>’ or space is added to the end if it isn't already there.</p><p>Completion works anywhere in the line, not at just the end; completed text pushes the rest of the line to the right. Completion in the middle of a word often results in leftover characters to the right of the cursor that need to be deleted.</p>
<p>Commands and variables can be completed in much the same way. For example, typing</p>
<p><code>em[tab]</code></p><p>would complete ‘<code>em</code>’ to ‘<code>emacs</code>’ if ‘<code>emacs</code>’ were the only command on your system beginning with ‘<code>em</code>’. Completion can find a command in any directory in <code>path</code> or if given a full pathname.</p><p>Typing</p>
<p><code>echo $ar[tab]</code></p><p>would complete ‘<code>$ar</code>’ to ‘<code>$argv</code>’ if no other variable began with ‘<code>ar</code>’.</p><p>The shell parses the input buffer to determine whether the word you want to complete should be completed as a filename, command or variable. The first word in the buffer and the first word following ‘<code>;</code>’, ‘<code>|</code>’, ‘<code>|&amp;</code>’, ‘<code>&amp;&amp;</code>’, or ‘<code>||</code>’ is considered to be a command. A word beginning with ‘<code>$</code>’ is considered to be a variable. Anything else is a filename. An empty line is “completed” as a filename.</p>
<p>You can list the possible completions of a word at any time by typing <code>^D</code> to run the <code>delete-char-or-list-or-eof</code> editor command. The shell lists the possible completions using the <code>ls-F</code> builtin and reprints the prompt and unfinished command line, for example:</p> <pre>&gt; ls /usr/l[^D]
lbin/       lib/        local/      lost+found/
&gt; ls /usr/l</pre> <p>If the <code>autolist</code> shell variable is set, the shell lists the remaining choices (if any) whenever completion fails:</p> <pre>&gt; set autolist
&gt; nm /usr/lib/libt[tab]
libtermcap.a@ libtermlib.a@
&gt; nm /usr/lib/libterm</pre> <p>If the <code>autolist</code> shell variable is set to ‘<code>ambiguous</code>’, choices are listed only when completion fails and adds no new characters to the word being completed.</p>
<p>A filename to be completed can contain variables, your own or others' home directories abbreviated with ‘<code>~</code>’ (see Filename substitution) and directory stack entries abbreviated with ‘<code>=</code>’ (see Directory stack substitution (+)). For example,</p> <pre>&gt; ls ~k[^D]
kahn    kas     kellogg
&gt; ls ~ke[tab]
&gt; ls ~kellogg/</pre> <p>or</p> <pre>&gt; set local = /usr/local
&gt; ls $lo[tab]
&gt; ls $local/[^D]
bin/ etc/ lib/ man/ src/
&gt; ls $local/</pre> <p>Note that variables can also be expanded explicitly with the <code>expand-variables</code> editor command.</p>
<p><code>delete-char-or-list-or-eof</code> lists at only the end of the line; in the middle of a line it deletes the character under the cursor and on an empty line it logs one out or, if the <code>ignoreeof</code> variable is set, does nothing. <code>M-^D</code>, bound to the editor command <code>list-choices</code>, lists completion possibilities anywhere on a line, and <code>list-choices</code> (or any one of the related editor commands that do or don't delete, list and/or log out, listed under <code>delete-char-or-list-or-eof</code>) can be bound to <code>^D</code> with the <code>bindkey</code> builtin command if so desired.</p>
<p>The <code>complete-word-fwd</code> and <code>complete-word-back</code> editor commands (not bound to any keys by default) can be used to cycle up and down through the list of possible completions, replacing the current word with the next or previous word in the list.</p>
<p>The shell variable <code>fignore</code> can be set to a list of suffixes to be ignored by completion. Consider the following:</p> <pre>&gt; ls
Makefile        condiments.h~   main.o          side.c
README          main.c          meal            side.o
condiments.h    main.c~
&gt; set fignore = (.o \~)
&gt; emacs ma[^D]
main.c   main.c~  main.o
&gt; emacs ma[tab]
&gt; emacs main.c</pre> <p>‘<code>main.c~</code>’ and ‘<code>main.o</code>’ are ignored by completion (but not listing), because they end in suffixes in <code>fignore</code>. Note that a ‘<code>\</code>’ was needed in front of ‘<code>~</code>’ to prevent it from being expanded to <code>home</code> as described under Filename substitution. <code>fignore</code> is ignored if only one completion is possible.</p>
<p>If the <code>complete</code> shell variable is set to ‘<code>enhance</code>’, completion 1) ignores case and 2) considers periods, hyphens and underscores (‘<code>.</code>’, ‘<code>-</code>’, and ‘<code>_</code>’) to be word separators and hyphens and underscores to be equivalent. If you had the following files</p> <pre>comp.lang.c      comp.lang.perl   comp.std.c++
comp.lang.c++    comp.std.c</pre> <p>and typed</p>
<p><code>mail -f c.l.c[tab]</code></p><p>it would be completed to</p><p><code>mail -f comp.lang.c</code></p><p>and typing</p><p><code>mail -f c.l.c[^D]</code></p><p>would list ‘<code>comp.lang.c</code>’ and ‘<code>comp.lang.c++</code>’.</p><p>Typing</p>
<p><code>mail -f c..c++[^D]</code></p><p>would list ‘<code>comp.lang.c++</code>’ and ‘<code>comp.std.c++</code>’.</p><p>Typing</p>
<p><code>rm a--file[^D]</code></p><p>in the following directory</p><pre>A_silly_file    a-hyphenated-file    another_silly_file</pre> <p>would list all three files, because case is ignored and hyphens and underscores are equivalent. Periods, however, are not equivalent to hyphens or underscores.</p>
<p>If the <code>complete</code> shell variable is set to ‘<code>Enhance</code>’, completion ignores case and differences between a hyphen and an underscore word separator only when the user types a lowercase character or a hyphen. Entering an uppercase character or an underscore will not match the corresponding lowercase character or hyphen word separator.</p>
<p>Typing</p>
<p><code>rm a--file[^D]</code></p><p>in the directory of the previous example would still list all three files, but typing</p><p><code>rm A--file</code></p><p>would match only ‘<code>A_silly_file</code>’ and typing</p><p><code>rm a__file[^D]</code></p><p>would match just ‘<code>A_silly_file</code>’ and ‘<code>another_silly_file</code>’ because the user explicitly used an uppercase or an underscore character.</p><p>Completion and listing are affected by several other shell variables: <code>recexact</code> can be set to complete on the shortest possible unique match, even if more typing might result in a longer match:</p> <pre>&gt; ls
fodder   foo      food     foonly
&gt; set recexact
&gt; rm fo[tab]</pre> <p>just beeps, because ‘<code>fo</code>’ could expand to ‘<code>fod</code>’ or ‘<code>foo</code>’, but if we type another ‘<code>o</code>’,</p> <pre>&gt; rm foo[tab]
&gt; rm foo</pre> <p>the completion completes on ‘<code>foo</code>’, even though ‘<code>food</code>’ and ‘<code>foonly</code>’ also match. <code>autoexpand</code> can be set to run the <code>expand-history</code> editor command before each completion attempt, <code>autocorrect</code> can be set to spelling-correct the word to be completed (see Spelling correction (+)) before each completion attempt and <code>correct</code> can be set to complete commands automatically after one hits return. <code>matchbeep</code> can be set to make completion beep or not beep in a variety of situations, and <code>nobeep</code> can be set to never beep at all. <code>nostat</code> can be set to a list of directories and/or patterns that match directories to prevent the completion mechanism from <a href="/docs/linux/man/2-stat/">stat</a>(2)ing those directories. <code>listmax</code> and <code>listmaxrows</code> can be set to limit the number of items and rows (respectively) that are listed without asking first. <code>recognize_only_executables</code> can be set to make the shell list only executables when listing commands, but it is quite slow.</p>
<p>Finally, the <code>complete</code> builtin command can be used to tell the shell how to complete words other than filenames, commands and variables. Completion and listing do not work on glob-patterns (see Filename substitution), but the <code>list-glob</code> and <code>expand-glob</code> editor commands perform equivalent functions for glob-patterns.</p> <h3>Spelling correction (+)</h3>
<p>The shell can sometimes correct the spelling of filenames, commands and variable names as well as completing and listing them.</p>
<p>Individual words can be spelling-corrected with the <code>spell-word</code> editor command (usually bound to <code>M-s</code> and <code>M-S</code>) and the entire input buffer with <code>spell-line</code> (usually bound to <code>M-$</code>). The <code>correct</code> shell variable can be set to ‘<code>cmd</code>’ to correct the command name or ‘<code>all</code>’ to correct the entire line each time return is typed, and <code>autocorrect</code> can be set to correct the word to be completed before each completion attempt.</p>
<p>When spelling correction is invoked in any of these ways and the shell thinks that any part of the command line is misspelled, it prompts with the corrected line:</p> <pre>&gt; set correct = cmd
&gt; lz /usr/bin
CORRECT&gt;ls /usr/bin (y|n|e|a)?</pre> <p>One can answer ‘<code>y</code>’ or space to execute the corrected line, ‘<code>e</code>’ to leave the uncorrected command in the input buffer, ‘<code>a</code>’ to abort the command as if <code>^C</code> had been hit, and anything else to execute the original line unchanged.</p>
<p>Spelling correction recognizes user-defined completions (see the <code>complete</code> builtin command). If an input word in a position for which a completion is defined resembles a word in the completion list, spelling correction registers a misspelling and suggests the latter word as a correction. However, if the input word does not match any of the possible completions for that position, spelling correction does not register a misspelling.</p>
<p>Like completion, spelling correction works anywhere in the line, pushing the rest of the line to the right and possibly leaving extra characters to the right of the cursor.</p> <h3>Editor commands (+)</h3>
<p><code>bindkey</code> lists key bindings and <code>bindkey -l</code> lists and briefly describes editor commands. Only new or especially interesting editor commands are described here. See <a href="/docs/linux/man/1-emacs/">emacs</a>(1) and <a href="/docs/linux/man/1-vi/">vi</a>(1) for descriptions of each editor's key bindings.</p>
<p>The character or characters to which each command is bound by default is given in parentheses. <code>^</code><var>character</var> means a control character and <code>M-</code><var>character</var> a meta character, typed as <code>escape-</code><var>character</var> (or <code>^</code>[<var>character</var>) on terminals without a meta key. Case counts, but commands that are bound to letters by default are bound to both lower- and uppercase letters for convenience.</p>
<p>Supported editor commands are:</p>
<dl> 
<dt><code>backward-char</code> (<code>^B</code>, <code>left</code>)</dt> 
<dd>Move back a character. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>backward-delete-word</code> (<code>M-^H</code>, <code>M-^?</code>)</dt> 
<dd>Cut from beginning of current word to cursor - saved in cut buffer. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>backward-word</code> (<code>M-b</code>, <code>M-B</code>)</dt> 
<dd>Move to beginning of current word. Word boundary and cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>beginning-of-line</code> (<code>^A</code>, <code>home</code>)</dt> 
<dd>Move to beginning of line. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>capitalize-word</code> (<code>M-c</code>, <code>M-C</code>)</dt> 
<dd>Capitalize the characters from cursor to end of current word. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>complete-word</code> (<code>tab</code>)</dt> 
<dd>Completes a word as described under Completion and listing (+).</dd> 
<dt><code>complete-word-back</code> (not bound)</dt> 
<dd>Like <code>complete-word-fwd</code>, but steps up from the end of the list.</dd> 
<dt><code>complete-word-fwd</code> (not bound)</dt> 
<dd>Replaces the current word with the first word in the list of possible completions. May be repeated to step down through the list. At the end of the list, beeps and reverts to the incomplete word.</dd> 
<dt><code>complete-word-raw</code> (<code>^X-tab</code>)</dt> 
<dd>Like <code>complete-word</code>, but ignores user-defined completions.</dd> 
<dt><code>copy-prev-word</code> (<code>M-^_</code>)</dt> 
<dd>Copies the previous word in the current line into the input buffer. See also <code>insert-last-word</code>. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>dabbrev-expand</code> (<code>M-/</code>)</dt> 
<dd>Expands the current word to the most recent preceding one for which the current is a leading substring, wrapping around the history list (once) if necessary. Repeating <code>dabbrev-expand</code> without any intervening typing changes to the next previous word etc., skipping identical matches much like <code>history-search-backward</code> does.</dd> 
<dt><code>delete-char</code> (not bound)</dt> 
<dd>Deletes the character under the cursor. See also <code>delete-char-or-list-or-eof</code>. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>delete-char-or-eof</code> (not bound)</dt> 
<dd>Does <code>delete-char</code> if there is a character under the cursor or <code>end-of-file</code> on an empty line. See also <code>delete-char-or-list-or-eof</code>. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>delete-char-or-list</code> (not bound)</dt> 
<dd>Does <code>delete-char</code> if there is a character under the cursor or <code>list-choices</code> at the end of the line. See also <code>delete-char-or-list-or-eof</code>.</dd> 
<dt><code>delete-char-or-list-or-eof</code> (<code>^D</code>)</dt> 
<dd>Does <code>delete-char</code> if there is a character under the cursor, <code>list-choices</code> at the end of the line or <code>end-of-file</code> on an empty line. See also those three commands, each of which does only a single action, and <code>delete-char-or-eof</code>, <code>delete-char-or-list</code>, and <code>list-or-eof</code>, each of which does a different two out of the three.</dd> 
<dt><code>delete-word</code> (<code>M-d</code>, <code>M-D</code>)</dt> 
<dd>Cut from cursor to end of current word - save in cut buffer. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>down-history</code> (<code>down</code>, <code>^N</code>)</dt> 
<dd>Like <code>up-history</code>, but steps down, stopping at the original input line.</dd> 
<dt><code>downcase-word</code> (<code>M-l</code>, <code>M-L</code>)</dt> 
<dd>Lowercase the characters from cursor to end of current word. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>end-of-file</code> (not bound)</dt> 
<dd>Signals an end of file, causing the shell to exit unless the <code>ignoreeof</code> shell variable is set to prevent this. See also <code>delete-char-or-list-or-eof</code>.</dd> 
<dt><code>end-of-line</code> (<code>^E</code>, <code>end</code>)</dt> 
<dd>Move cursor to end of line. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>expand-history</code> (<code>M-space</code>)</dt> 
<dd>Expands history substitutions in the current word. See History substitution. See also <code>magic-space</code>, <code>toggle-literal-history</code>, and the <code>autoexpand</code> shell variable.</dd> 
<dt><code>expand-glob</code> (<code>^X-*</code>)</dt> 
<dd>Expands the glob-pattern to the left of the cursor. See Filename substitution.</dd> 
<dt><code>expand-line</code> (not bound)</dt> 
<dd>Like <code>expand-history</code>, but expands history substitutions in each word in the input buffer.</dd> 
<dt><code>expand-variables</code> (<code>^X-$</code>)</dt> 
<dd>Expands the variable to the left of the cursor. See Variable substitution.</dd> 
<dt><code>forward-char</code> (<code>^F</code>, <code>right</code>)</dt> 
<dd>Move forward one character. Cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>forward-word</code> (<code>M-f</code>, <code>M-F</code>)</dt> 
<dd>Move forward to end of current word. Word boundary and cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>history-search-backward</code> (<code>M-p</code>, <code>M-P</code>)</dt> 
<dd>Searches backwards through the history list for a command beginning with the current contents of the input buffer up to the cursor and copies it into the input buffer. The search string may be a glob-pattern (see Filename substitution) containing ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[]</code>’, or ‘<code>{}</code>’. <code>up-history</code> and <code>down-history</code> will proceed from the appropriate point in the history list. Emacs mode only. See also <code>history-search-forward</code> and <code>i-search-back</code>.</dd> 
<dt><code>history-search-forward</code> (<code>M-n</code>, <code>M-N</code>)</dt> 
<dd>Like <code>history-search-backward</code>, but searches forward.</dd> 
<dt><code>i-search-back</code> (not bound)</dt> 
<dd>Searches backward like <code>history-search-backward</code>, copies the first match into the input buffer with the cursor positioned at the end of the pattern, and prompts with <p><code>bck: </code></p> and the first match. Additional characters may be typed to extend the search, <code>i-search-back</code> may be typed to continue searching with the same pattern, wrapping around the history list if necessary, (<code>i-search-back</code> must be bound to a single character for this to work) or one of the following special characters may be typed: <dl> 
<dt><b>Key</b></dt> 
<dd><b>Behavior</b></dd> 
<dt><code>^W</code></dt> 
<dd>Appends the rest of the word under the cursor to the search pattern.</dd> 
<dt><code>delete</code> (or any character bound to <code>backward-delete-char</code>)</dt> 
<dd>Undoes the effect of the last character typed and deletes a character from the search pattern if appropriate.</dd> 
<dt><code>^G</code></dt> 
<dd>If the previous search was successful, aborts the entire search. If not, goes back to the last successful search.</dd> 
<dt><code>escape</code></dt> 
<dd>Ends the search, leaving the current line in the input buffer.</dd> </dl> <p>Any other character not bound to <code>self-insert-command</code> terminates the search, leaving the current line in the input buffer, and is then interpreted as normal input. In particular, a carriage return causes the current line to be executed. See also <code>i-search-fwd</code> and <code>history-search-backward</code>. Word boundary behavior modified by <code>vimode</code>.</p> </dd> 
<dt><code>i-search-fwd</code> (not bound)</dt> 
<dd>Like <code>i-search-back</code>, but searches forward. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>insert-last-word</code> (<code>M-_</code>)</dt> 
<dd>Inserts the last word of the previous input line (‘<code>!$</code>’) into the input buffer. See also <code>copy-prev-word</code>.</dd> 
<dt><code>list-choices</code> (<code>M-^D</code>)</dt> 
<dd>Lists completion possibilities as described under Completion and listing (+). See also <code>delete-char-or-list-or-eof</code> and <code>list-choices-raw</code>.</dd> 
<dt><code>list-choices-raw</code> (<code>^X-^D</code>)</dt> 
<dd>Like <code>list-choices</code>, but ignores user-defined completions.</dd> 
<dt><code>list-glob</code> (<code>^X-g</code>, <code>^X-G</code>)</dt> 
<dd>Lists (via the <code>ls-F</code> builtin) matches to the glob-pattern (see Filename substitution) to the left of the cursor.</dd> 
<dt><code>list-or-eof</code> (not bound)</dt> 
<dd>Does <code>list-choices</code> or <code>end-of-file</code> on an empty line. See also <code>delete-char-or-list-or-eof</code>.</dd> 
<dt><code>magic-space</code> (not bound)</dt> 
<dd>Expands history substitutions in the current line, like <code>expand-history</code>, and inserts a space. <code>magic-space</code> is designed to be bound to the space bar, but is not bound by default.</dd> 
<dt><code>normalize-command</code> (<code>^X-?</code>)</dt> 
<dd>Searches for the current word in <code>PATH</code> and, if it is found, replaces it with the full path to the executable. Special characters are quoted. Aliases are expanded and quoted but commands within aliases are not. This command is useful with commands that take commands as arguments, e.g., ‘<code>dbx</code>’ and ‘<code>sh -x</code>’.</dd> 
<dt><code>normalize-path</code> (<code>^X-n</code>, <code>^X-N</code>)</dt> 
<dd>Expands the current word as described under the ‘<code>expand</code>’ setting of the <code>symlinks</code> shell variable.</dd> 
<dt><code>overwrite-mode</code> (unbound)</dt> 
<dd>Toggles between input and overwrite modes.</dd> 
<dt><code>run-fg-editor</code> (<code>M-^Z</code>)</dt> 
<dd>Saves the current input line and looks for a stopped job where the file name portion of its first word is found in the <code>editors</code> shell variable. If <code>editors</code> is not set, then the file name portion of the <code>EDITOR</code> environment variable (‘<code>ed</code>’ if unset) and the <code>VISUAL</code> environment variable (‘<code>vi</code>’ if unset) will be used. If such a job is found, it is restarted as if ‘<code>fg %<var>job</var></code>’ had been typed. This is used to toggle back and forth between an editor and the shell easily. Some people bind this command to <code>^Z</code> so they can do this even more easily.</dd> 
<dt><code>run-help</code> (<code>M-h</code>, <code>M-H</code>)</dt> 
<dd>Searches for documentation on the current command, using the same notion of “current command” as the completion routines, and prints it. There is no way to use a pager; <code>run-help</code> is designed for short help files. If the special alias <code>helpcommand</code> is defined, it is run with the command name as a sole argument. Else, documentation should be in a file named command.help, command.1, command.6, command.8, or command, which should be in one of the directories listed in the <code>HPATH</code> environment variable. If there is more than one help file only the first is printed.</dd> 
<dt><code>self-insert-command</code> (text characters)</dt> 
<dd>In insert mode (the default), inserts the typed character into the input line after the character under the cursor. In overwrite mode, replaces the character under the cursor with the typed character. The input mode is normally preserved between lines, but the <code>inputmode</code> shell variable can be set to ‘<code>insert</code>’ or ‘<code>overwrite</code>’ to put the editor in that mode at the beginning of each line. See also <code>overwrite-mode</code>.</dd> 
<dt><code>sequence-lead-in</code> (arrow prefix, meta prefix, <code>^X</code>)</dt> 
<dd>Indicates that the following characters are part of a multi-key sequence. Binding a command to a multi-key sequence really creates two bindings: the first character to <code>sequence-lead-in</code> and the whole sequence to the command. All sequences beginning with a character bound to <code>sequence-lead-in</code> are effectively bound to <code>undefined-key</code> unless bound to another command.</dd> 
<dt><code>spell-line</code> (<code>M-$</code>)</dt> 
<dd>Attempts to correct the spelling of each word in the input buffer, like <code>spell-word</code>, but ignores words whose first character is one of ‘<code>-</code>’, ‘<code>!</code>’, ‘<code>^</code>’, or ‘<code>%</code>’, or which contain ‘<code>\</code>’, ‘<code>*</code>’, or ‘<code>?</code>’, to avoid problems with switches, substitutions and the like. See Spelling correction (+).</dd> 
<dt><code>spell-word</code> (<code>M-s</code>, <code>M-S</code>)</dt> 
<dd>Attempts to correct the spelling of the current word as described under Spelling correction (+). Checks each component of a word which appears to be a pathname.</dd> 
<dt><code>toggle-literal-history</code> (<code>M-r</code>, <code>M-R</code>)</dt> 
<dd>Expands or unexpands history substitutions in the input buffer. See also <code>expand-history</code> and the <code>autoexpand</code> shell variable.</dd> 
<dt><code>undefined-key</code> (any unbound key)</dt> 
<dd>Beeps.</dd> 
<dt><code>up-history</code> (<code>up</code>, <code>^P</code>)</dt> 
<dd>Copies the previous entry in the history list into the input buffer. If <code>histlit</code> is set, uses the literal form of the entry. May be repeated to step up through the history list, stopping at the top.</dd> 
<dt><code>upcase-word</code> (<code>M-u</code>, <code>M-U</code>)</dt> 
<dd>Uppercase the characters from cursor to end of current word. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>vi-beginning-of-next-word</code> (not bound)</dt> 
<dd>Vi goto the beginning of next word. Word boundary and cursor behavior modified by <code>vimode</code>.</dd> 
<dt><code>vi-eword</code> (not bound)</dt> 
<dd>Vi move to the end of the current word. Word boundary behavior modified by <code>vimode</code>.</dd> 
<dt><code>vi-search-back</code> (<code>?</code>)</dt> 
<dd>Prompts with <p><code>?</code></p> for a search string (which may be a glob-pattern, as with <code>history-search-backward</code>), searches for it and copies it into the input buffer. The bell rings if no match is found. Hitting return ends the search and leaves the last match in the input buffer. Hitting escape ends the search and executes the match. <code>vi</code> mode only.</dd> 
<dt><code>vi-search-fwd</code> (<code>/</code>)</dt> 
<dd>Like <code>vi-search-back</code>, but searches forward.</dd> 
<dt><code>which-command</code> (<code>M-?</code>)</dt> 
<dd>Does a <code>which</code> (see the description of the builtin command) on the first word of the input buffer.</dd> 
<dt><code>yank-pop</code> (<code>M-y</code>)</dt> 
<dd>When executed immediately after a <code>yank</code> or another <code>yank-pop</code>, replaces the yanked string with the next previous string from the killring. This also has the effect of rotating the killring, such that this string will be considered the most recently killed by a later <code>yank</code> command. Repeating <code>yank-pop</code> will cycle through the killring any number of times.</dd>
</dl> <h3>Lexical structure</h3>
<p>The shell splits input lines into words at blanks and tabs. The special characters ‘<code>&amp;</code>’, ‘<code>|</code>’, ‘<code>;</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>(</code>’, and ‘<code>)</code>’, and the doubled characters ‘<code>&amp;&amp;</code>’, ‘<code>||</code>’, ‘<code>&lt;&lt;</code>’, and ‘<code>&gt;&gt;</code>’ are always separate words, whether or not they are surrounded by whitespace.</p>
<p>When the shell's input is not a terminal, the character ‘<code>#</code>’ is taken to begin a comment. Each ‘<code>#</code>’ and the rest of the input line on which it appears is discarded before further parsing.</p>
<p>A special character (including a blank or tab) may be prevented from having its special meaning, and possibly made part of another word, by preceding it with a backslash (‘<code>\</code>’) or enclosing it in single (‘<code>'</code>’), double (‘<code>&quot;</code>’), or backward (‘<code>`</code>’) quotes. When not otherwise quoted a newline preceded by a ‘<code>\</code>’ is equivalent to a blank, but inside quotes this sequence results in a newline.</p>
<p>Furthermore, all Substitutions except History substitution can be prevented by enclosing the strings (or parts of strings) in which they appear with single quotes or by quoting the crucial character(s) (e.g., ‘<code>$</code>’ or ‘<code>`</code>’ for Variable substitution or Command substitution respectively) with ‘<code>\</code>’. (Alias substitution is no exception: quoting in any way any character of a word for which an <code>alias</code> has been defined prevents substitution of the alias. The usual way of quoting an alias is to precede it with a backslash.) History substitution is prevented by backslashes but not by single quotes. Strings quoted with double or backward quotes undergo Variable substitution and Command substitution, but other substitutions are prevented.</p>
<p>Text inside single or double quotes becomes a single word (or part of one). Metacharacters in these strings, including blanks and tabs, do not form separate words. Only in one special case (see Command substitution) can a double-quoted string yield parts of more than one word; single-quoted strings never do. Backward quotes are special: they signal Command substitution, which may result in more than one word.</p>
<p>C-style escape sequences can be used in single quoted strings by preceding the leading quote with ‘<code>$</code>’. (+) See Escape sequences (+) for a complete list of recognized escape sequences.</p>
<p>Quoting complex strings, particularly strings which themselves contain quoting characters, can be confusing. Remember that quotes need not be used as they are in human writing! It may be easier to quote not an entire string, but only those parts of the string which need quoting, using different types of quoting to do so if appropriate.</p>
<p>The <code>backslash_quote</code> shell variable can be set to make backslashes always quote ‘<code>\</code>’, ‘<code>'</code>’, and ‘<code>&quot;</code>’ (+). This may make complex quoting tasks easier, but it can cause syntax errors in <a href="/docs/linux/man/1-csh/">csh</a>(1) scripts.</p> <h3>Escape sequences (+)</h3>
<p>The following escape sequences are always recognized inside a string constructed using ‘<code>$''</code>’, and optionally by the <code>echo</code> builtin command as controlled by the <code>echo_style</code> shell variable.</p>
<p>Supported escape sequences are:</p> <dl> 
<dt><b>Escape</b></dt> 
<dd><b>Description</b></dd> 
<dt><code>\a</code></dt> 
<dd>Bell.</dd> 
<dt><code>\b</code></dt> 
<dd>Backspace.</dd> 
<dt><code>\c</code><var>c</var></dt> 
<dd>The control character denoted by ‘<code>^<var>c</var></code>’ in <a href="/docs/linux/man/1-stty/">stty</a>(1). If <var>c</var> is a backslash, it must be doubled.</dd> 
<dt><code>\e</code></dt> 
<dd>Escape.</dd> 
<dt><code>\f</code></dt> 
<dd>Form feed.</dd> 
<dt><code>\n</code></dt> 
<dd>Newline.</dd> 
<dt><code>\r</code></dt> 
<dd>Carriage return.</dd> 
<dt><code>\t</code></dt> 
<dd>Horizontal tab.</dd> 
<dt><code>\v</code></dt> 
<dd>Vertical tab.</dd> 
<dt><code>\\</code></dt> 
<dd>Literal backslash.</dd> 
<dt><code>\'</code></dt> 
<dd>Literal single quote.</dd> 
<dt><code>\&quot;</code></dt> 
<dd>Literal double quote.</dd> 
<dt><code>\</code><var>nnn</var></dt> 
<dd>The character corresponding to the octal number <var>nnn</var>.</dd> 
<dt><code>\x</code><var>nn</var></dt> 
<dd>The character corresponding to the hexadecimal number <var>nn</var> (1-2 hexadecimal digits).</dd> 
<dt><code>\x{</code><var>nnnnnnnn</var><code>}</code></dt> 
<dd>The character corresponding to the hexadecimal number <var>nnnnnnnn</var> (1-8 hexadecimal digits).</dd> 
<dt><code>\u</code><var>nnnn</var></dt> 
<dd>The Unicode code point <var>nnnn</var> (1-4 hexadecimal digits).</dd> 
<dt><code>\U</code><var>nnnnnnnn</var></dt> 
<dd>The Unicode code point <var>nnnnnnnn</var> (1-8 hexadecimal digits).</dd>
</dl> <p>The implementations of ‘<code>\x</code>’, ‘<code>\u</code>’, and ‘<code>\U</code>’ in other shells may take a varying number of digits. It is often safest to use leading zeros to provide the maximum expected number of digits.</p> <h3>Substitutions</h3>
<p>We now describe the various transformations the shell performs on the input in the order in which they occur. We note in passing the data structures involved and the commands and variables which affect them. Remember that substitutions can be prevented by quoting as described under Lexical structure.</p> <h3>History substitution</h3>
<p>Each command, or “event”, input from the terminal is saved in the history list. The previous command is always saved, and the <code>history</code> shell variable can be set to a number to save that many commands. The <code>histdup</code> shell variable can be set to not save duplicate events or consecutive duplicate events.</p>
<p>Saved commands are numbered sequentially from 1 and stamped with the time. It is not usually necessary to use event numbers, but the current event number can be made part of the prompt by placing an ‘<code>!</code>’ in the <code>prompt</code> shell variable.</p>
<p>By default history entries are displayed by printing each parsed token separated by space; thus the redirection operator ‘<code>&gt;&amp;!</code>’ will be displayed as ‘<code>&gt; &amp; !</code>’. The shell actually saves history in expanded and literal (unexpanded) forms. If the <code>histlit</code> shell variable is set, commands that display and store history use the literal form.</p>
<p>The <code>history</code> builtin command can print, store in a file, restore and clear the history list at any time, and the <code>savehist</code> and <code>histfile</code> shell variables can be set to store the history list automatically on logout and restore it on login.</p>
<p>History substitutions introduce words from the history list into the input stream, making it easy to repeat commands, repeat arguments of a previous command in the current command, or fix spelling mistakes in the previous command with little typing and a high degree of confidence.</p>
<p>History substitutions begin with the character ‘<code>!</code>’. They may begin anywhere in the input stream, but they do not nest. The ‘<code>!</code>’ may be preceded by a ‘<code>\</code>’ to prevent its special meaning; for convenience, a ‘<code>!</code>’ is passed unchanged when it is followed by a blank, tab, newline, ‘<code>=</code>’ or ‘<code>(</code>’.</p>
<p>History substitutions also occur when an input line begins with ‘<code>^</code>’; see History substitution abbreviation.</p>
<p>The characters used to signal history substitution (‘<code>!</code>’ and ‘<code>^</code>’) can be changed by setting the <code>histchars</code> shell variable. Any input line which contains a history substitution is printed before it is executed.</p>
<p>A history substitution may have an “event specification” (see History event specification), which indicates the event from which words are to be taken, a “word designator” (see History word designators), which selects particular words from the chosen event, and/or a “word modifier” (see History word modifiers), which manipulates the selected words.</p> <h3>History event specification</h3>
<p>A history event specification may be one of (with the history substitution character ‘<code>!</code>’ shown):</p> <dl> 
<dt><b>!Event</b></dt> 
<dd><b>History event specification</b></dd> 
<dt><code>!</code><var>n</var></dt> 
<dd>A number, referring to a particular event.</dd> 
<dt><code>!-</code><var>n</var></dt> 
<dd>An offset, referring to the event <var>n</var> before the current event.</dd> 
<dt><code>!#</code></dt> 
<dd>The current event. This should be used carefully in <a href="/docs/linux/man/1-csh/">csh</a>(1), where there is no check for recursion. <code>tcsh</code> allows 10 levels of recursion. (+)</dd> 
<dt><code>!!</code></dt> 
<dd>The previous event, equivalent to ‘<code>!-1</code>’.</dd> 
<dt><code>!</code><var>s</var></dt> 
<dd>The most recent event whose first word begins with the string <var>s</var>.</dd> 
<dt><code>!?</code><var>s</var><code>?</code></dt> 
<dd>The most recent event which contains the string <var>s</var>. The second ‘<code>?</code>’ can be omitted if it is immediately followed by a newline.</dd>
</dl> <p>For example, consider this bit of someone's history list:</p> <pre> 9  8:30    nroff -man wumpus.man
10  8:31    cp wumpus.man wumpus.man.old
11  8:36    vi wumpus.man
12  8:37    diff wumpus.man.old wumpus.man</pre> <p>The commands are shown with their event numbers and time stamps. The current event, which we haven't typed in yet, is event 13.</p>
<p>Typing</p>
<p><code>!11</code></p><p>or</p><p><code>!-2</code></p><p>refers to event 11.</p><p>Typing</p>
<p><code>!!</code></p><p>refers to the previous event, 12. ‘<code>!!</code>’ can be abbreviated ‘<code>!</code>’ if it is followed by ‘<code>:</code>’, which is described in History word designators and History word modifiers.</p><p>Typing</p>
<p><code>!n</code></p><p>refers to event 9, which begins with ‘<code>n</code>’.</p><p>Typing</p>
<p><code>!?old?</code></p><p>refers to event 12, which contains ‘<code>old</code>’.</p><p>Without word designators or modifiers history references simply expand to the entire event, so we might type</p>
<p><code>!cp</code></p><p>to redo the ‘<code>cp</code>’ command (event 10) or</p><p><code>!!|more</code></p><p>if the ‘<code>diff</code>’ output in the previous event, 12, scrolled off the top of the screen.</p><p>History references may be insulated from the surrounding text with braces (‘<code>{</code>’ and ‘<code>}</code>’) if necessary. For example,</p>
<p><code>!vdoc</code></p><p>would look for a command beginning with ‘<code>vdoc</code>’, and, in this example, not find one, but</p><p><code>!{v}doc</code></p><p>would expand unambiguously to ‘<code>vi wumpus.mandoc</code>’ by matching event 11. Even in braces, history substitutions do not nest.</p><p>(+) While <a href="/docs/linux/man/1-csh/">csh</a>(1) expands, for example,</p>
<p><code>!3d</code></p><p>to event 3 with the letter ‘<code>d</code>’ appended to it, <code>tcsh</code> expands it to the last event beginning with ‘<code>3d</code>’; only completely numeric arguments are treated as event numbers. This makes it possible to recall events beginning with numbers. To expand</p><p><code>!3d</code></p><p>as in <a href="/docs/linux/man/1-csh/">csh</a>(1) type</p><p><code>!{3}d</code></p> <h3>History word designators</h3>
<p>To select words from an event we can follow the event specification by a ‘<code>:</code>’ and a designator for the desired words. The words of an input line are numbered from 0, the first (usually command) word being 0, the second word (first argument) being 1, etc.</p>
<p>The basic word designators are, with columns for a leading ‘<code>:</code>’ and a leading ‘<code>!</code>’ (for the abbreviated word designators - see History substitution abbreviation):</p>
<table> <tr> <td><b>:Word</b></td> <td><b>!Word</b></td> <td><b>History word designator</b>  </td> </tr> <tr> <td><code>:0</code></td> <td></td> <td>The first (command) word.  </td> </tr> <tr> <td><code>:</code><var>n</var></td> <td></td> <td>The <var>n</var>th argument.  </td> </tr> <tr> <td><code>:^</code></td> <td><code>!^</code></td> <td>The first argument, equivalent to ‘<code>:1</code>’.  </td> </tr> <tr> <td><code>:$</code></td> <td><code>!$</code></td> <td>The last argument.  </td> </tr> <tr> <td><code>:%</code></td> <td><code>!%</code></td> <td>The word matched by an <code>?</code><var>s</var><code>?</code> search.  </td> </tr> <tr> <td><code>:</code><var>x</var><code>-</code><var>y</var></td> <td></td> <td>A range of words.  </td> </tr> <tr> <td><code>:-</code><var>y</var></td> <td><code>!-</code><var>y</var></td> <td>Equivalent to ‘<code>:0-</code><var>y</var>’.  </td> </tr> <tr> <td><code>:*</code></td> <td><code>!*</code></td> <td>Equivalent to ‘<code>:^-$</code>’, but returns nothing if the event contains only 1 word.  </td> </tr> <tr> <td><code>:</code><var>x</var><code>*</code></td> <td></td> <td>Equivalent to ‘<code>:</code><var>x</var><code>-$</code>’.  </td> </tr> <tr> <td><code>:</code><var>x</var><code>-</code></td> <td></td> <td>Equivalent to ‘<code>:</code><var>x</var><code>*</code>’, but omitting the last word (‘<code>$</code>’).  </td> </tr> <tr> <td><code>:-</code></td> <td></td> <td>Equivalent to ‘<code>:0-</code>’; the command and all arguments except the last argument.</td> </tr>
</table>
<p>Selected words are inserted into the command line separated by single blanks.</p>
<p>For example, the ‘<code>diff</code>’ command (event 12) in the history list example in History event specification,</p>
<p><code>diff wumpus.man.old wumpus.man</code></p><p>might have been typed as</p><p><code>diff !!:1.old !!:1</code></p><p>(using ‘<code>:1</code>’ to select the first argument from the previous event) or</p><p><code>diff !-2:2 !-2:1</code></p><p>to select and swap the arguments from the ‘<code>cp</code>’ command (event 10). If we didn't care about the order of the ‘<code>diff</code>’ we might have typed</p><p><code>diff !-2:1-2</code></p><p>or simply</p><p><code>diff !-2:*</code></p>
<p>The ‘<code>cp</code>’ command (event 10) might have been typed</p>
<p><code>cp wumpus.man !#:1.old</code></p><p>using ‘<code>#</code>’ to refer to the current event.</p><p>Typing</p>
<p><code>!n:- hurkle.man</code></p><p>would reuse the first two words from the ‘<code>nroff</code>’ command (event 9) to expand to</p><p><code>nroff -man hurkle.man</code></p>
<p>The ‘<code>:</code>’ separating the event specification from the word designator can be omitted if the argument selector begins with a ‘<code>^</code>’, ‘<code>$</code>’, ‘<code>%</code>’, ‘<code>-</code>’, or ‘<code>*</code>’.</p>
<p>For example, our ‘<code>diff</code>’ command (event 12) might have been typed</p>
<p><code>diff !!^.old !!^</code></p><p>or, equivalently,</p><p><code>diff !!$.old !!$</code></p><p>However, if ‘<code>!!</code>’ is abbreviated ‘<code>!</code>’, an argument selector beginning with ‘<code>-</code>’ will be interpreted as an event specification.</p><p>A history reference may have a word designator but no event specification. It then references the previous command.</p>
<p>Continuing our ‘<code>diff</code>’ command example (event 12), we could have typed simply</p>
<p><code>diff !^.old !^</code></p><p>or, to get the arguments in the opposite order, just</p><p><code>diff !*</code></p> <h3>History word modifiers</h3>
<p>The word or words in a history reference can be edited, or “modified”, by following it with one or more modifiers (with the leading ‘<code>:</code>’ shown), each preceded by a ‘<code>:</code>’:</p> <dl> 
<dt><b>:Word</b></dt> 
<dd><b>History word modifier</b></dd> 
<dt><code>:h</code></dt> 
<dd>Remove a trailing pathname component, leaving the head.</dd> 
<dt><code>:t</code></dt> 
<dd>Remove all leading pathname components, leaving the tail.</dd> 
<dt><code>:r</code></dt> 
<dd>Remove a filename extension ‘.<var>xxx</var>’, leaving the root name.</dd> 
<dt><code>:e</code></dt> 
<dd>Remove all but the extension.</dd> 
<dt><code>:u</code></dt> 
<dd>Uppercase the first lowercase letter.</dd> 
<dt><code>:l</code></dt> 
<dd>Lowercase the first uppercase letter.</dd> 
<dt><code>:s/</code><var>l</var><code>/</code><var>r</var><code>/</code></dt> 
<dd>Substitute <var>l</var> for <var>r</var>. <var>l</var> is simply a string like <var>r</var>, not a regular expression as in the eponymous <a href="/docs/linux/man/1-ed/">ed</a>(1) command. Any character may be used as the delimiter in place of ‘<code>/</code>’; a ‘<code>\</code>’ can be used to quote the delimiter inside <var>l</var> and <var>r</var>. The character ‘<code>&amp;</code>’ in the <var>r</var> is replaced by <var>l</var>; ‘<code>\</code>’ also quotes ‘<code>&amp;</code>’. If <var>l</var> is empty (‘’), the <var>l</var> from a previous substitution or the <var>s</var> from a previous search or event number in event specification is used. The trailing delimiter may be omitted if it is immediately followed by a newline.</dd> 
<dt><code>:&amp;</code></dt> 
<dd>Repeat the previous substitution.</dd> 
<dt><code>:g</code></dt> 
<dd>Apply the following modifier once to each word.</dd> 
<dt><code>:a</code> (+)</dt> 
<dd>Apply the following modifier as many times as possible to a single word. ‘<code>:a</code>’ and ‘<code>:g</code>’ can be used together to apply a modifier globally. With the ‘<code>:s</code>’ modifier, only the patterns contained in the original word are substituted, not patterns that contain any substitution result.</dd> 
<dt><code>:p</code></dt> 
<dd>Print the new command line but do not execute it.</dd> 
<dt><code>:q</code></dt> 
<dd>Quote the substituted words, preventing further substitutions.</dd> 
<dt><code>:Q</code></dt> 
<dd>Same as ‘<code>:q</code>’ but in addition preserve empty variables as a string containing a NUL. This is useful to preserve positional arguments for example: <pre>&gt; set args=('arg 1' '' 'arg 3')
&gt; tcsh -f -c 'echo ${#argv}' $args:gQ
3</pre> </dd> 
<dt><code>:x</code></dt> 
<dd>Like ‘<code>:q</code>’, but break into words at blanks, tabs and newlines.</dd>
</dl> <p>Modifiers are applied to only the first modifiable word (unless ‘<code>:g</code>’ is used). It is an error for no word to be modifiable.</p>
<p>For example, the ‘<code>diff</code>’ command (event 12) in the history list example in History event specification,</p>
<p><code>diff wumpus.man.old wumpus.man</code></p><p>might have been typed as</p><p><code>diff wumpus.man.old !#^:r</code></p><p>using ‘<code>:r</code>’ to remove ‘<code>.old</code>’ from the first argument on the same line (‘<code>!#^</code>’).</p><p>We could type</p>
<p><code>echo hello out there</code></p><p>then</p><p><code>echo !*:u</code></p><p>to capitalize ‘<code>hello</code>’,</p><p><code>echo !*:au</code></p><p>to upper case the first word to ‘<code>HELLO</code>’, or</p><p><code>echo !*:agu</code></p><p>to upper case all words.</p><p>We might follow</p>
<p><code>mail -s &quot;I forgot my password&quot; rot</code></p><p>with</p><p><code>!:s/rot/root</code></p><p>to correct the spelling of ‘<code>root</code>’ (see History word modifiers and Spelling correction (+) for different approaches).</p><p>(+) In <a href="/docs/linux/man/1-csh/">csh</a>(1) as such, only one modifier may be applied to each history or variable expansion. In <code>tcsh</code>, more than one may be used, for example</p> <pre>% mv wumpus.man /usr/share/man/man1/wumpus.1
% man !$:t:r
man wumpus</pre> <p>In <a href="/docs/linux/man/1-csh/">csh</a>(1), the result would be</p>
<p><code>wumpus.1:r</code></p>
<p>A substitution followed by a ‘<code>:</code>’ may need to be insulated from it with braces:</p> <pre>&gt; mv a.out /usr/games/wumpus
&gt; setenv PATH !$:h:$PATH
Bad ! modifier: $.
&gt; setenv PATH !{-2$:h}:$PATH
setenv PATH /usr/games:/bin:/usr/bin:.</pre> <p>The first attempt would succeed in <a href="/docs/linux/man/1-csh/">csh</a>(1) but fails in <code>tcsh</code>, because <code>tcsh</code> expects another modifier after the second ‘<code>:</code>’ rather than ‘<code>$</code>’.</p> <h3>History substitution abbreviation</h3>
<p>There is a special abbreviation for substitutions; ‘<code>^</code>’, when it is the first character on an input line, is equivalent to ‘<code>!:s^</code>’. Thus, we might follow the example from History word modifiers</p>
<p><code>mail -s &quot;I forgot my password&quot; rot</code></p><p>with</p><p><code>^rot^root</code></p><p>to make the spelling correction. This is the only history substitution which does not explicitly begin with ‘<code>!</code>’.</p><h3>History editor commands</h3>
<p>Finally, history can be accessed through the editor as well as through the substitutions just described. The <code>up-history</code> and <code>down-history</code>, <code>history-search-backward</code> and <code>history-search-forward</code>, <code>i-search-back</code> and <code>i-search-fwd</code>, <code>vi-search-back</code> and <code>vi-search-fwd</code>, <code>copy-prev-word</code> and <code>insert-last-word</code> editor commands search for events in the history list and copy them into the input buffer. The <code>toggle-literal-history</code> editor command switches between the expanded and literal forms of history lines in the input buffer. <code>expand-history</code> and <code>expand-line</code> expand history substitutions in the current word and in the entire input buffer respectively.</p> <h3>Alias substitution</h3>
<p>The shell maintains a list of aliases which can be set, unset and printed by the <code>alias</code> and <code>unalias</code> commands. After a command line is parsed into simple commands (see Commands) the first word of each command, left-to-right, is checked to see if it has an alias. If so, the first word is replaced by the alias. If the alias contains a history reference, it undergoes History substitution as though the original command were the previous input line. If the alias does not contain a history reference, the argument list is left untouched.</p>
<p>Thus if the alias for ‘<code>ls</code>’ were</p>
<p><code>ls -l</code></p><p>the command</p><p><code>ls /usr</code></p><p>would become</p><p><code>ls -l /usr</code></p><p>the argument list here being undisturbed.</p><p>If the alias for ‘<code>lookup</code>’ were</p>
<p><code>grep !^ /etc/passwd</code></p><p>then</p><p><code>lookup bill</code></p><p>would become</p><p><code>grep bill /etc/passwd</code></p>
<p>Aliases can be used to introduce parser metasyntax. For example,</p>
<p><code>alias print 'pr \!* | lpr'</code></p><p>defines a “command” (‘<code>print</code>’) which <a href="/docs/linux/man/1-pr/">pr</a>(1)s its arguments to the line printer.</p><p>Alias substitution is repeated until the first word of the command has no alias. If an alias substitution does not change the first word (as in the previous example) it is flagged to prevent a loop. Other loops are detected and cause an error.</p>
<p>Some aliases are referred to by the shell; see Special aliases (+).</p> <h3>Variable substitution</h3>
<p>The shell maintains a list of variables, each of which has as value a list of zero or more words. The values of shell variables can be displayed and changed with the <code>set</code> and <code>unset</code> commands. The system maintains its own list of “environment” variables. These can be displayed and changed with <code>printenv</code>, <code>setenv</code>, and <code>unsetenv</code>.</p>
<p>(+) Variables may be made read-only with</p>
<p><code>set -r</code></p><p>Read-only variables may not be modified or unset; attempting to do so will cause an error. Once made read-only, a variable cannot be made writable, so</p><p><code>set -r</code></p><p>should be used with caution. Environment variables cannot be made read-only.</p><p>Some variables are set by the shell or referred to by it. For instance, the <code>argv</code> variable is an image of the shell's argument list, and words of this variable's value are referred to in special ways. Some of the variables referred to by the shell are toggles; the shell does not care what their value is, only whether they are set or not. For instance, the <code>verbose</code> variable is a toggle which causes command input to be echoed. The <code>-v</code> command line option sets this variable. Special shell variables lists all variables which are referred to by the shell.</p>
<p>Other operations treat variables numerically. The ‘<code>@</code>’ command permits numeric calculations to be performed and the result assigned to a variable. Variable values are, however, always represented as (zero or more) strings. For the purposes of numeric operations, the null string is considered to be zero, and the second and subsequent words of multi-word values are ignored.</p>
<p>After the input line is aliased and parsed, and before each command is executed, variable substitution is performed keyed by ‘<code>$</code>’ characters. This expansion can be prevented by preceding the ‘<code>$</code>’ with a ‘<code>\</code>’ except within ‘<code>&quot;</code>’ pairs where it <i>always</i> occurs, and within ‘<code>'</code>’ pairs where it <i>never</i> occurs. Strings quoted by ‘<code>`</code>’ are interpreted later (see Command substitution) so ‘<code>$</code>’ substitution does not occur there until later, if at all. A ‘<code>$</code>’ is passed unchanged if followed by a blank, tab, or end-of-line.</p>
<p>Input/output redirections are recognized before variable expansion, and are variable expanded separately. Otherwise, the command name and entire argument list are expanded together. It is thus possible for the first (command) word (to this point) to generate more than one word, the first of which becomes the command name, and the rest of which become arguments.</p>
<p>Unless enclosed in ‘<code>&quot;</code>’ or given the ‘<code>:q</code>’ modifier the results of variable substitution may eventually be command and filename substituted. Within ‘<code>&quot;</code>’, a variable whose value consists of multiple words expands to a (portion of a) single word, with the words of the variable's value separated by blanks. When the ‘<code>:q</code>’ modifier is applied to a substitution the variable will expand to multiple words with each word separated by a blank and quoted to prevent later command or filename substitution.</p>
<p>The editor command <code>expand-variables</code>, normally bound to <code>^X-$</code>, can be used to interactively expand individual variables.</p> <h3>Variable substitution metasequences</h3>
<p>The following metasequences are provided for introducing variable values into the shell input:</p>
 <dl> 
<dt><code>$</code><var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${</code><var>name</var><code>}</code></dt> 
<dd>Substitutes the words of the value of variable <var>name</var>, each separated by a blank. Braces insulate <var>name</var> from following characters which would otherwise be part of it. Shell variables have names consisting of letters and digits starting with a letter. The underscore character is considered a letter. If <var>name</var> is not a shell variable, but is set in the environment, then that value is returned (but some of the other forms given below are not available in this case).  </dd> 
<dt><code>$</code><var>name</var><code>[</code><var>selector</var><code>]</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>${</code><var>name</var><code>[</code><var>selector</var><code>]}</code></dt> 
<dd>Substitutes only the selected words from the value of <var>name</var>. The <var>selector</var> is subjected to ‘<code>$</code>’ substitution and may consist of a single number or two numbers separated by a ‘<code>-</code>’. The first word of a variable's value is numbered ‘<code>1</code>’. If the first number of a range is omitted it defaults to ‘<code>1</code>’. If the last member of a range is omitted it defaults to ‘<code>$#<var>name</var></code>’. The <var>selector</var> ‘<code>*</code>’ selects all words. It is not an error for a range to be empty if the second argument is omitted or in range.  </dd> 
<dt><code>$0</code></dt> 
<dd>Substitutes the name of the file from which command input is being read. An error occurs if the name is not known.  </dd> 
<dt><code>$</code><var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${</code><var>number</var><code>}</code></dt> 
<dd>Equivalent to ‘<code>$argv[<var>number</var><code>]</code></code>’.  </dd> 
<dt><code>$*</code></dt> 
<dd>Equivalent to ‘<code>$argv</code>’, which is equivalent to ‘<code>$argv[*]</code>’.</dd>
</dl> <p>Except as noted, it is an error to reference a variable which is not set.</p>
<p>The ‘<code>:</code>’ modifiers described under History word modifiers, except for ‘<code>:p</code>’, can be applied to the substitutions above. More than one may be used. (+) Braces may be needed to insulate a variable substitution from a literal ‘<code>:</code>’ just as with History word modifiers; any modifiers must appear within the braces.</p> <h3>Variable substitution without modifiers</h3>
<p>The following substitutions cannot be modified with ‘<code>:</code>’ modifiers:</p>
 <dl> 
<dt><code>$?</code><var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${?</code><var>name</var><code>}</code></dt> 
<dd>Substitutes the string ‘<code>1</code>’ if <var>name</var> is set, ‘<code>0</code>’ if it is not.  </dd> 
<dt><code>$?0</code></dt> 
<dd>Substitutes ‘<code>1</code>’ if the current input filename is known, ‘<code>0</code>’ if it is not. Always ‘<code>0</code>’ in interactive shells.  </dd> 
<dt><code>$#</code><var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${#</code><var>name</var><code>}</code></dt> 
<dd>Substitutes the number of words in <var>name</var>.  </dd> 
<dt><code>$#</code></dt> 
<dd>Equivalent to ‘<code>$#argv</code>’. (+)  </dd> 
<dt><code>$%</code><var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${%</code><var>name</var><code>}</code></dt> 
<dd>Substitutes the number of characters in <var>name</var>. (+)  </dd> 
<dt><code>$%</code><var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>${%</code><var>number</var><code>}</code></dt> 
<dd>Substitutes the number of characters in ‘<code>$argv[<var>number</var><code>]</code></code>’. (+)  </dd> 
<dt><code>$?</code></dt> 
<dd>Equivalent to ‘<code>$status</code>’. (+)  </dd> 
<dt><code>$$</code></dt> 
<dd>Substitutes the (decimal) process number of the (parent) shell.  </dd> 
<dt><code>$!</code></dt> 
<dd>Substitutes the (decimal) process number of the last background process started by this shell. (+)  </dd> 
<dt><code>$_</code></dt> 
<dd>Substitutes the command line of the last command executed. (+)  </dd> 
<dt><code>$&lt;</code></dt> 
<dd>Substitutes a line from the standard input, with no further interpretation thereafter. It can be used to read from the keyboard in a shell script. (+) While <a href="/docs/linux/man/1-csh/">csh</a>(1) always quotes ‘<code>$&lt;</code>’, as if it were equivalent to ‘<code>$&lt;:q</code>’, <code>tcsh</code> does not. Furthermore, when <code>tcsh</code> is waiting for a line to be typed the user may type an interrupt to interrupt the sequence into which the line is to be substituted, but <a href="/docs/linux/man/1-csh/">csh</a>(1) does not allow this.  </dd> 
<dt><code>$?&lt;</code></dt> 
<dd>Substitutes the number of available bytes from the standard input. (This feature might be non-portable.) (+)</dd>
</dl> <h3>Command, filename and directory stack substitution</h3>
<p>The remaining substitutions are applied selectively to the arguments of builtin commands. This means that portions of expressions which are not evaluated are not subjected to these expansions. For commands which are not internal to the shell, the command name is substituted separately from the argument list. This occurs very late, after input-output redirection is performed, and in a child of the main shell.</p> <h3>Command substitution</h3>
<p>Command substitution is indicated by a command enclosed in ‘<code>`</code>’. The output from such a command is broken into separate words at blanks, tabs and newlines, and null words are discarded. The output is variable and command substituted and put in place of the original string.</p>
<p>Command substitutions inside double quotes (‘<code>&quot;</code>’) retain blanks and tabs; only newlines force new words. The single final newline does not force a new word in any case. It is thus possible for a command substitution to yield only part of a word, even if the command outputs a complete line.</p>
<p>By default, the shell since version 6.12 replaces all newline and carriage return characters in the command by spaces. If this is switched off by unsetting <code>csubstnonl</code>, newlines separate commands as usual.</p> <h3>Filename substitution</h3>
<p>If a word contains any of the characters ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’, or ‘<code>{</code>’ or begins with the character ‘<code>~</code>’ it is a candidate for filename substitution, also known as “globbing”. This word is then regarded as a pattern (“glob-pattern”), and replaced with an alphabetically sorted list of file names which match the pattern.</p>
<p>In matching filenames, the character ‘<code>.</code>’ at the beginning of a filename or immediately following a ‘<code>/</code>’, as well as the character ‘<code>/</code>’ must be matched explicitly (unless either <code>globdot</code> or <code>globstar</code> or both are set (+)). The character ‘<code>*</code>’ matches any string of characters, including the null string. The character ‘<code>?</code>’ matches any single character. The sequence ‘<code>[...]</code>’ matches any one of the characters enclosed. Within ‘<code>[...]</code>’, a pair of characters separated by ‘<code>-</code>’ matches any character lexically between the two.</p>
<p>(+) Some glob-patterns can be negated: The sequence ‘<code>[^...]</code>’ matches any single character <i>not</i> specified by the characters and/or ranges of characters in the braces.</p>
<p>An entire glob-pattern can also be negated with ‘<code>^</code>’:</p> <pre>&gt; echo *
bang crash crunch ouch
&gt; echo ^cr*
bang ouch</pre> <p>Glob-patterns which do not use ‘<code>?</code>’, ‘<code>*</code>’, or ‘<code>[]</code>’, or which use ‘<code>{}</code>’ or ‘<code>~</code>’ (below) are not negated correctly.</p>
<p>The metanotation ‘<code>a{b,c,d}e</code>’ is a shorthand for ‘<code>abe ace ade</code>’. Left-to-right order is preserved:</p>
<p><code>/usr/source/s1/{oldls,ls}.c</code></p><p>expands to</p><p><code>/usr/source/s1/oldls.c /usr/source/s1/ls.c</code></p><p>The results of matches are sorted separately at a low level to preserve this order:</p><p><code>../{memo,*box}</code></p><p>might expand to</p><p><code>../memo ../box ../mbox</code></p><p>(Note that ‘<code>memo</code>’ was not sorted with the results of matching ‘<code>*box</code>’.) It is not an error when this construct expands to files which do not exist, but it is possible to get an error from a command to which the expanded list is passed. This construct may be nested. As a special case the words ‘<code>{</code>’, ‘<code>}</code>’, and ‘<code>{}</code>’ are passed undisturbed.</p><p>The character ‘<code>~</code>’ at the beginning of a filename refers to home directories. Standing alone, i.e., ‘<code>~</code>’, it expands to the invoker's home directory as reflected in the value of the <code>home</code> shell variable. When followed by a name consisting of letters, digits and ‘<code>-</code>’ characters the shell searches for a user with that name and substitutes their home directory; thus</p>
<p><code>~ken</code></p><p>might expand to</p><p><code>/usr/ken</code></p><p>and</p><p><code>~ken/chmach</code></p><p>might expand to</p><p><code>/usr/ken/chmach</code></p><p>If the character ‘<code>~</code>’ is followed by a character other than a letter or ‘<code>/</code>’ or appears elsewhere than at the beginning of a word, it is left undisturbed. A command like</p><p><code>setenv MANPATH /usr/share/man:/usr/local/share/man:~/lib/man</code></p><p>does not, therefore, do home directory substitution as one might hope.</p><p>It is an error for a glob-pattern containing ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’, or ‘<code>~</code>’, with or without ‘<code>^</code>’, not to match any files. However, only one pattern in a list of glob-patterns must match a file (so that, e.g.,</p>
<p><code>rm *.a *.c *.o</code></p><p>would fail only if there were no files in the current directory ending in ‘<code>.a</code>’, ‘<code>.c</code>’, or ‘<code>.o</code>’), and if the <code>nonomatch</code> shell variable is set a pattern (or list of patterns) which matches nothing is left unchanged rather than causing an error.</p><p>The <code>globstar</code> shell variable can be set to allow ‘<code>**</code>’ or ‘<code>***</code>’ as a file glob pattern that matches any string of characters including ‘<code>/</code>’, recursively traversing any existing sub-directories. For example,</p>
<p><code>ls **.c</code></p><p>will list all the .c files in the current directory tree. If used by itself, it will match zero or more sub-directories. For example</p><p><code>ls /usr/include/**/time.h</code></p><p>will list any file named ‘<code>time.h</code>’ in the /usr/include directory tree;</p><p><code>ls /usr/include/**time.h</code></p><p>will match any file in the /usr/include directory tree ending in ‘<code>time.h</code>’; and</p><p><code>ls /usr/include/**time**.h</code></p><p>will match any .h file with ‘<code>time</code>’ either in a subdirectory name or in the filename itself. To prevent problems with recursion, the ‘<code>**</code>’ glob-pattern will not descend into a symbolic link containing a directory. To override this, use ‘<code>***</code>’ (+)</p><p>The <code>noglob</code> shell variable can be set to prevent filename substitution, and the <code>expand-glob</code> editor command, normally bound to <code>^X-*</code>, can be used to interactively expand individual filename substitutions.</p> <h3>Directory stack substitution (+)</h3>
<p>The directory stack is a list of directories, numbered from zero, used by the <code>pushd</code>, <code>popd</code>, and <code>dirs</code> builtin commands. <code>dirs</code> can print, store in a file, restore and clear the directory stack at any time, and the <code>savedirs</code> and <code>dirsfile</code> shell variables can be set to store the directory stack automatically on logout and restore it on login. The <code>dirstack</code> shell variable can be examined to see the directory stack and set to put arbitrary directories into the directory stack.</p>
<p>The character ‘<code>=</code>’ followed by one or more digits expands to an entry in the directory stack. The special case ‘<code>=-</code>’ expands to the last directory in the stack. For example,</p> <pre>&gt; dirs -v
0       /usr/bin
1       /usr/spool/uucp
2       /usr/accts/sys
&gt; echo =1
/usr/spool/uucp
&gt; echo =0/calendar
/usr/bin/calendar
&gt; echo =-
/usr/accts/sys</pre> <p>The <code>noglob</code> and <code>nonomatch</code> shell variables and the <code>expand-glob</code> editor command apply to directory stack as well as filename substitutions.</p> <h3>Other substitutions (+)</h3>
<p>There are several more transformations involving filenames, not strictly related to the above but mentioned here for completeness. <i>Any</i> filename may be expanded to a full path when the <code>symlinks</code> variable is set to ‘<code>expand</code>’. Quoting prevents this expansion, and the <code>normalize-path</code> editor command does it on demand. The <code>normalize-command</code> editor command expands commands in <code>PATH</code> into full paths on demand. Finally, <code>cd</code> and <code>pushd</code> interpret ‘<code>-</code>’ as the old working directory (equivalent to the shell variable <code>owd</code>). This is not a substitution at all, but an abbreviation recognized by only those commands. Nonetheless, it too can be prevented by quoting.</p> <h3>Commands</h3>
<p>The next three sections describe how the shell executes commands and deals with their input and output.</p> <h3>Simple commands, pipelines and sequences</h3>
<p>A simple command is a sequence of words, the first of which specifies the command to be executed. A series of simple commands joined by ‘<code>|</code>’ characters forms a pipeline. The output of each command in a pipeline is connected to the input of the next.</p>
<p>Simple commands and pipelines may be joined into sequences with ‘<code>;</code>’, and will be executed sequentially. Commands and pipelines can also be joined into sequences with ‘<code>||</code>’ or ‘<code>&amp;&amp;</code>’, indicating, as in the C language, that the second is to be executed only if the first fails or succeeds respectively.</p>
<p>A simple command, pipeline or sequence may be placed in parentheses (‘<code>(</code>’ and ‘<code>)</code>’) to form a simple command, which may in turn be a component of a pipeline or sequence. A command, pipeline or sequence can be executed without waiting for it to terminate by following it with an ‘<code>&amp;</code>’.</p> <h3>Builtin and non-builtin command execution</h3>
<p>Builtin commands are executed within the shell. If any component of a pipeline except the last is a builtin command, the pipeline is executed in a subshell.</p>
<p>Parenthesized commands are always executed in a subshell.</p> <pre>(cd; pwd); pwd</pre> <p>thus prints the <code>home</code> directory, leaving you where you were (printing this after the home directory), while</p> <pre>cd; pwd</pre> <p>leaves you in the <code>home</code> directory. Parenthesized commands are most often used to prevent <code>cd</code> from affecting the current shell.</p>
<p>When a command to be executed is found not to be a builtin command the shell attempts to execute the command via <a href="/docs/linux/man/2-execve/">execve</a>(2). Each word in the variable <code>path</code> names a directory in which the shell will look for the command. If the shell is not given a <code>-f</code> option, the shell hashes the names in these directories into an internal table so that it will try an <a href="/docs/linux/man/2-execve/">execve</a>(2) in only a directory where there is a possibility that the command resides there. This greatly speeds command location when a large number of directories are present in the search path. This hashing mechanism is not used:</p>
<ol> <li>If hashing is turned explicitly off via <code>unhash</code>.</li> <li>If the shell was given a <code>-f</code> <var>argument</var>.</li> <li>For each directory component of <code>path</code> which does not begin with a ‘<code>/</code>’.</li> <li>If the command contains a ‘<code>/</code>’.</li>
</ol>
<p>In the above four cases the shell concatenates each component of the path vector with the given command name to form a path name of a file which it then attempts to execute it. If execution is successful, the search stops.</p>
<p>If the file has execute permissions but is not an executable to the system (i.e., it is neither an executable binary nor a script that specifies its interpreter), then it is assumed to be a file containing shell commands and a new shell is spawned to read it. The <code>shell</code> special alias may be set to specify an interpreter other than the shell itself.</p>
<p>On systems which do not understand the ‘<code>#!</code>’ script interpreter convention the shell may be compiled to emulate it; see the <code>version</code> shell variable. If so, the shell checks the first line of the file to see if it is of the form</p>
<p><code>#!<var>interpreter arg</var> <code>...</code></code></p><p>If it is, the shell starts <var>interpreter</var> with the given <var>arg</var>s and feeds the file to it on standard input.</p><h3>Input/output</h3>
<p>The standard input and standard output of a command may be redirected with the following syntax:</p>
 <dl> 
<dt><code>&lt;</code> <var>name</var></dt> 
<dd>Open file <var>name</var> (which is first variable, command and filename expanded) as the standard input.  </dd> 
<dt><code>&lt;&lt;</code> <var>word</var></dt> 
<dd>Read the shell input up to a line which is identical to <var>word</var>. <var>word</var> is not subjected to variable, filename or command substitution, and each input line is compared to <var>word</var> before any substitutions are done on this input line. Unless a quoting ‘<code>\</code>’, ‘<code>&quot;</code>’, ‘<code>'</code>’, or ‘<code>`</code>’ appears in <var>word</var> variable and command substitution is performed on the intervening lines, allowing ‘<code>\</code>’ to quote ‘<code>$</code>’, ‘<code>\</code>’, and ‘<code>`</code>’. Commands which are substituted have all blanks, tabs, and newlines preserved, except for the final newline which is dropped. The resultant text is placed in an anonymous temporary file which is given to the command as standard input.  </dd> 
<dt><code>&gt;</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;!</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;&amp;</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;&amp;!</code> <var>name</var></dt> 
<dd>The file <var>name</var> is used as standard output. If the file does not exist then it is created; if the file exists, it is truncated, its previous contents being lost. <p>If the shell variable <code>noclobber</code> is set, then the file must not exist or be a character special file (e.g., a terminal or /dev/null) or an error results. This helps prevent accidental destruction of files. In this case the ‘<code>!</code>’ forms can be used to suppress this check. If ‘<code>notempty</code>’ is given in <code>noclobber</code>, ‘<code>&gt;</code>’ is allowed on empty files; if ‘<code>ask</code>’ is given in <code>noclobber</code>, an interactive confirmation is presented, rather than an error.</p> <p>The forms involving ‘<code>&amp;</code>’ route the diagnostic output into the specified file as well as the standard output. <var>name</var> is expanded in the same way as ‘<code>&lt;</code>’ input filenames are.</p>  </dd> 
<dt><code>&gt;&gt;</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;&gt;&amp;</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;&gt;!</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>&gt;&gt;&amp;!</code> <var>name</var></dt> 
<dd>Like ‘<code>&gt;</code>’, but appends output to the end of <var>name</var>. If the shell variable <code>noclobber</code> is set, then it is an error for the file <i>not</i> to exist, unless one of the ‘<code>!</code>’ forms is given.</dd>
</dl> <p>A command receives the environment in which the shell was invoked as modified by the input-output parameters and the presence of the command in a pipeline. Thus, unlike some previous shells, commands run from a file of shell commands have no access to the text of the commands by default; rather they receive the original standard input of the shell. The ‘<code>&lt;&lt;</code>’ mechanism should be used to present inline data. This permits shell command scripts to function as components of pipelines and allows the shell to block read its input. Note that the default standard input for a command run detached is <i>not</i> the empty file /dev/null, but the original standard input of the shell. If this is a terminal and if the process attempts to read from the terminal, then the process will block and the user will be notified (see Jobs).</p>
<p>Diagnostic output may be directed through a pipe with the standard output. Simply use the form ‘<code>|&amp;</code>’ rather than just ‘<code>|</code>’.</p>
<p>The shell cannot presently redirect diagnostic output without also redirecting standard output, but</p>
<p><code>( <var>command</var> <code>&gt;</code> <var>output-file</var> ) <code>&gt;&amp;</code> <var>error-file</var></code></p><p>is often an acceptable workaround. Either <var>output-file</var> or <var>error-file</var> may be /dev/tty to send output to the terminal.</p><h3>Features</h3>
<p>Having described how the shell accepts, parses and executes command lines, we now turn to a variety of its useful features.</p> <h3>Control flow</h3>
<p>The shell contains a number of commands which can be used to regulate the flow of control in command files (shell scripts) and (in limited but useful ways) from terminal input. These commands all operate by forcing the shell to reread or skip in its input and, due to the implementation, restrict the placement of some of the commands.</p>
<p>The <code>foreach</code>, <code>switch</code>, and <code>while</code> statements, as well as the <code>if ... then ... else</code> form of the <code>if</code> statement, require that the major keywords appear in a single simple command on an input line as shown below.</p>
<p>If the shell's input is not seekable, the shell buffers up input whenever a loop is being read and performs seeks in this internal buffer to accomplish the rereading implied by the loop. (To the extent that this allows, backward <code>goto</code>s will succeed on non-seekable inputs.)</p> <h3>Expressions</h3>
<p>The <code>if</code>, <code>while</code>, and <code>exit</code> builtin commands use expressions with a common syntax. The expressions can include any of the operators described in the next three sections. Note that the <code>@</code> builtin command has its own separate syntax.</p> <h3>Logical, arithmetical and comparison operators</h3>
<p>These operators are similar to those of C and have the same precedence.</p>
<p>The operators, in descending precedence, with equivalent precedence per line, are:</p>
<table> <tr> <td><code>(</code></td> <td><code>)</code></td> <td></td> <td></td> </tr> <tr> <td><code>~</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>!</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>*</code></td> <td><code>/</code></td> <td><code>%</code></td> <td></td> </tr> <tr> <td><code>+</code></td> <td><code>-</code></td> <td></td> <td></td> </tr> <tr> <td><code>&lt;&lt;</code></td> <td><code>&gt;&gt;</code></td> <td></td> <td></td> </tr> <tr> <td><code>&lt;=</code></td> <td><code>&gt;=</code></td> <td><code>&lt;</code></td> <td><code>&gt;</code></td> </tr> <tr> <td><code>==</code></td> <td><code>!=</code></td> <td><code>=~</code></td> <td><code>!~</code></td> </tr> <tr> <td><code>&amp;</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>^</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>|</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>&amp;&amp;</code></td> <td></td> <td></td> <td></td> </tr> <tr> <td><code>||</code></td> <td></td> <td></td> <td></td> </tr>
</table>
<p>The ‘<code>==</code>’ ‘<code>!=</code>’ ‘<code>=~</code>’ and ‘<code>!~</code>’ operators compare their arguments as strings; all others operate on numbers. The operators ‘<code>=~</code>’ and ‘<code>!~</code>’ are like ‘<code>==</code>’ and ‘<code>!=</code>’ except that the right hand side is a glob-pattern (see Filename substitution) against which the left hand operand is matched. This reduces the need for use of the <code>switch</code> builtin command in shell scripts when all that is really needed is pattern matching.</p>
<p>Null or missing arguments are considered ‘<code>0</code>’. The results of all expressions are strings, which represent decimal numbers. It is important to note that no two components of an expression can appear in the same word; except when adjacent to components of expressions which are syntactically significant to the parser (‘<code>&amp;</code>’, ‘<code>|</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>(</code>’, ‘<code>)</code>’) they should be surrounded by spaces.</p> <h3>Command exit status</h3>
<p>Commands can be executed in expressions and their exit status returned by enclosing them in braces (‘<code>{</code>’ and ‘<code>}</code>’). Remember that the braces should be separated from the words of the command by spaces. Command executions succeed, returning true, i.e., ‘<code>1</code>’, if the command exits with status 0, otherwise they fail, returning false, i.e., ‘<code>0</code>’. If more detailed status information is required then the command should be executed outside of an expression and the <code>status</code> shell variable examined.</p> <h3>File inquiry operators</h3>
<p>Some of these operators perform true/false tests on files and related objects. They are of the form <code>-</code><var>op file</var>, where <code>-</code><var>op</var> is one of:</p>
 <dl> 
<dt><code>-op</code></dt> 
<dd><b>True/false file inquiry operator</b>  </dd> 
<dt><code>-r</code></dt> 
<dd>Read access.</dd> 
<dt><code>-w</code></dt> 
<dd>Write access.</dd> 
<dt><code>-x</code></dt> 
<dd>Execute access.</dd> 
<dt><code>-X</code></dt> 
<dd>Executable in the path or shell builtin, e.g., ‘<code>-X ls</code>’ and ‘<code>-X ls-F</code>’ are generally true, but ‘<code>-X /bin/ls</code>’ is not. (+)</dd> 
<dt><code>-e</code></dt> 
<dd>Existence.</dd> 
<dt><code>-o</code></dt> 
<dd>Ownership.</dd> 
<dt><code>-z</code></dt> 
<dd>Zero size.</dd> 
<dt><code>-s</code></dt> 
<dd>Non-zero size. (+)</dd> 
<dt><code>-f</code></dt> 
<dd>Plain file.</dd> 
<dt><code>-d</code></dt> 
<dd>Directory.</dd> 
<dt><code>-l</code></dt> 
<dd>Symbolic link. (+) *</dd> 
<dt><code>-b</code></dt> 
<dd>Block special file. (+)</dd> 
<dt><code>-c</code></dt> 
<dd>Character special file. (+)</dd> 
<dt><code>-p</code></dt> 
<dd>Named pipe (fifo). (+) *</dd> 
<dt><code>-S</code></dt> 
<dd>Socket special file. (+) *</dd> 
<dt><code>-u</code></dt> 
<dd>Set-user-ID bit is set. (+)</dd> 
<dt><code>-g</code></dt> 
<dd>Set-group-ID bit is set. (+)</dd> 
<dt><code>-k</code></dt> 
<dd>Sticky bit is set. (+)</dd> 
<dt><code>-t</code></dt> 
<dd><var>file</var> (which must be a digit) is an open file descriptor for a terminal device. (+)</dd> 
<dt><code>-R</code></dt> 
<dd>Has been migrated (Convex only). (+)</dd> 
<dt><code>-L</code></dt> 
<dd>Applies subsequent operators in a multiple-operator test to a symbolic link rather than to the file to which the link points. (+) *</dd>
</dl> <p><var>file</var> is command and filename expanded and then tested to see if it has the specified relationship to the real user. If <var>file</var> does not exist or is inaccessible or, for the operators indicated by ‘*’, if the specified file type does not exist on the current system, then all inquiries return false, i.e., ‘<code>0</code>’.</p>
<p>These operators may be combined for conciseness:</p>
<p><code><code>-</code><var>xy file</var></code></p><p>is equivalent to</p><p><code><code>-</code><var>x file</var> <code>&amp;&amp;</code> <code>-</code><var>y file</var></code></p><p>(+) For example, ‘<code>-fx</code>’ is true (returns ‘<code>1</code>’) for plain executable files, but not for directories.</p><p><code>-L</code> may be used in a multiple-operator test to apply subsequent operators to a symbolic link rather than to the file to which the link points. For example, <code>-lLo</code> is true for links owned by the invoking user. <code>-Lr</code>, <code>-Lw</code>, and <code>-Lx</code> are always true for links and false for non-links. <code>-L</code> has a different meaning when it is the last operator in a multiple-operator test; see below.</p>
<p>It is possible but not useful, and sometimes misleading, to combine operators which expect <var>file</var> to be a file with operators which do not (e.g., <code>-X</code> and <code>-t</code>). Following <code>-L</code> with a non-file operator can lead to particularly strange results.</p>
<p>Other operators return other information, i.e., not just ‘<code>0</code>’ or ‘<code>1</code>’. (+) They have the same format as before; <code>-</code><var>op</var> may be one of:</p>
 <dl> 
<dt><code>-op</code></dt> 
<dd><b>Extended file inquiry operator</b>  </dd> 
<dt><code>-A</code></dt> 
<dd>Last file access time, as the number of seconds since the epoch.</dd> 
<dt><code>-A:</code></dt> 
<dd>Like ‘<code>A</code>’, but in timestamp format, e.g., ‘Fri May 14 16:36:10 1993’.</dd> 
<dt><code>-M</code></dt> 
<dd>Last file modification time.</dd> 
<dt><code>-M:</code></dt> 
<dd>Like <code>-M</code>, but in timestamp format.</dd> 
<dt><code>-C</code></dt> 
<dd>Last inode modification time.</dd> 
<dt><code>-C:</code></dt> 
<dd>Like <code>-C</code>, but in timestamp format.</dd> 
<dt><code>-D</code></dt> 
<dd>Device number.</dd> 
<dt><code>-I</code></dt> 
<dd>Inode number.</dd> 
<dt><code>-F</code></dt> 
<dd>Composite <code>-f</code>ile identifier, in the form <var>device</var>:<var>inode</var>.</dd> 
<dt><code>-L</code></dt> 
<dd>The name of the file pointed to by a symbolic link.</dd> 
<dt><code>-N</code></dt> 
<dd>Number of (hard) links.</dd> 
<dt><code>-P</code></dt> 
<dd>Permissions, in octal, without leading zero.</dd> 
<dt><code>-P:</code></dt> 
<dd>Like <code>-P</code>, with leading zero.</dd> 
<dt><code>-P</code><var>mode</var></dt> 
<dd>Equivalent to <p><code><code>-P</code> <var>file</var> <code>&amp;</code> <var>mode</var></code></p> For example, ‘<code>-P22 <var>file</var></code>’ returns ‘22’ if <var>file</var> is writable by group and other, ‘20’ if by group only, and ‘0’ if by neither.</dd> 
<dt><code>-P</code><var>mode</var><code>:</code></dt> 
<dd>Like <code>-P</code><var>mode</var>, with leading zero.</dd> 
<dt><code>-U</code></dt> 
<dd>Numeric userid.</dd> 
<dt><code>-U:</code></dt> 
<dd>Username, or the numeric userid if the username is unknown.</dd> 
<dt><code>-G</code></dt> 
<dd>Numeric groupid.</dd> 
<dt><code>-G:</code></dt> 
<dd>Groupname, or the numeric groupid if the groupname is unknown.</dd> 
<dt><code>-Z</code></dt> 
<dd>Size, in bytes.</dd>
</dl> <p>Only one of these operators may appear in a multiple-operator test, and it must be the last. Note that ‘<code>L</code>’ has a different meaning at the end of and elsewhere in a multiple-operator test. Because ‘0’ is a valid return value for many of these operators, they do not return ‘0’ when they fail: most return ‘-1’, and ‘<code>F</code>’ returns ‘<code>:</code>’.</p>
<p>If the shell is compiled with POSIX defined (see the <code>version</code> shell variable), the result of a file inquiry is based on the permission bits of the file and not on the result of the <a href="/docs/linux/man/2-access/">access</a>(2) system call. For example, if one tests a file with <code>-w</code> whose permissions would ordinarily allow writing but which is on a file system mounted read-only, the test will succeed in a POSIX shell but fail in a non-POSIX shell.</p>
<p>File inquiry operators can also be evaluated with the <code>filetest</code> builtin command (+).</p> <h3>Jobs</h3>
<p>The shell associates a <var>job</var> with each pipeline. It keeps a table of current jobs, printed by the <code>jobs</code> command, and assigns them small integer numbers. When a job is started asynchronously with ‘<code>&amp;</code>’, the shell prints a line which looks like</p> <pre>[1] 1234</pre> <p>indicating that the job which was started asynchronously was job number 1 and had one (top-level) process, whose process id was 1234.</p>
<p>If you are running a job and wish to do something else you may hit the suspend key (usually <code>^Z</code>), which sends a STOP signal to the current job. The shell will then normally indicate that the job has been</p>
<p><code>Suspended</code></p><p>and print another prompt. If the <code>listjobs</code> shell variable is set, all jobs will be listed like the <code>jobs</code> builtin command; if it is set to ‘<code>long</code>’ the listing will be in long format, like ‘<code>jobs -l</code>’. You can then manipulate the state of the suspended job. You can put it in the “background” with the <code>bg</code> command or run some other commands and eventually bring the job back into the “foreground” with <code>fg</code>. (See also the <code>run-fg-editor</code> editor command.) A <code>^Z</code> takes effect immediately and is like an interrupt in that pending output and unread input are discarded when it is typed. The <code>wait</code> builtin command causes the shell to wait for all background jobs to complete.</p><p>The <code>^]</code> key sends a delayed suspend signal, which does not generate a STOP signal until a program attempts to <a href="/docs/linux/man/2-read/">read</a>(2) it, to the current job. This can usefully be typed ahead when you have prepared some commands for a job which you wish to stop after it has read them. The <code>^Y</code> key performs this function in <a href="/docs/linux/man/1-csh/">csh</a>(1); in <code>tcsh</code>, <code>^Y</code> is an editing command. (+)</p>
<p>A job being run in the background stops if it tries to read from the terminal. Background jobs are normally allowed to produce output, but this can be disabled by giving the command</p>
<p><code>stty tostop</code></p><p>If you set this tty option, then background jobs will stop when they try to produce output like they do when they try to read input.</p><p>There are several ways to refer to jobs in the shell. The character ‘<code>%</code>’ introduces a job name. If you wish to refer to job number 1, you can name it as</p>
<p><code>%1</code></p><p>Just naming a job brings it to the foreground; thus</p><p><code>%1</code></p><p>is a synonym for</p><p><code>fg %1</code></p><p>bringing job 1 back into the foreground. Similarly, typing</p><p><code>%1 &amp;</code></p><p>resumes job 1 in the background, just like</p><p><code>bg %1</code></p><p>A job can also be named by an unambiguous prefix of the string typed in to start it:</p><p><code>%ex</code></p><p>would normally restart a suspended <a href="/docs/linux/man/1-ex/">ex</a>(1) job, if there were only one suspended job whose name began with the string ‘<code>ex</code>’. It is also possible to type</p><p><code>%?<var>string</var></code></p><p>to specify a job whose text contains <var>string</var>, if there is only one such job.</p><p>The shell maintains a notion of the current and previous jobs. In output pertaining to jobs, the current job is marked with a ‘<code>+</code>’ and the previous job with a ‘<code>-</code>’. The abbreviations ‘<code>%+</code>’, ‘<code>%</code>’, and (by analogy with the syntax of the <code>history</code> mechanism) ‘<code>%%</code>’ all refer to the current job, and ‘<code>%-</code>’ refers to the previous job.</p>
<p>The job control mechanism requires that the <a href="/docs/linux/man/1-stty/">stty</a>(1) option ‘<code>new</code>’ be set on some systems. It is an artifact from a “new” implementation of the tty driver which allows generation of interrupt characters from the keyboard to tell jobs to stop. See <a href="/docs/linux/man/1-stty/">stty</a>(1) and the <code>setty</code> builtin command for details on setting options in the new tty driver.</p> <h3>Status reporting</h3>
<p>The shell learns immediately whenever a process changes state. It normally informs you whenever a job becomes blocked so that no further progress is possible, but only right before it prints a prompt. This is done so that it does not otherwise disturb your work. If, however, you set the shell variable <code>notify</code>, the shell will notify you immediately of changes of status in background jobs. There is also a builtin command <code>notify</code> which marks a single process so that its status changes will be immediately reported. By default <code>notify</code> marks the current process; simply enter</p>
<p><code>notify</code></p><p>after starting a background job to mark it for immediate status reporting.</p><p>When you try to leave the shell while jobs are stopped, you will be warned that</p>
<p><code>There are suspended jobs.</code></p>
<p>You may use the <code>jobs</code> command to see what they are. If you do this or immediately try to exit again, the shell will not warn you a second time, and the suspended jobs will be terminated.</p> <h3>Automatic, periodic and timed events (+)</h3>
<p>There are various ways to run commands and take other actions automatically at various times in the “life cycle” of the shell. They are summarized here, and described in detail under the appropriate Builtin commands, Special shell variables, and Special aliases (+).</p>
<p>The <code>sched</code> builtin command puts commands in a scheduled-event list, to be executed by the shell at a given time.</p>
<p>The <code>beepcmd</code>, <code>cwdcmd</code>, <code>jobcmd</code>, <code>periodic</code>, <code>precmd</code>, and <code>postcmd</code> Special aliases (+) can be set, respectively, to execute commands: when the shell wants to ring the bell, when the working directory changes, when a job is started or is brought into the foreground, every <code>tperiod</code> minutes, before each prompt, and before each command gets executed.</p>
<p>The <code>autologout</code> shell variable can be set to log out or lock the shell after a given number of minutes of inactivity.</p>
<p>The <code>mail</code> shell variable can be set to check for new mail periodically.</p>
<p>The <code>printexitvalue</code> shell variable can be set to print the exit status of commands which exit with a status other than zero.</p>
<p>The <code>rmstar</code> shell variable can be set to ask the user, when</p>
<p><code>rm *</code></p><p>is typed, if that is really what was meant.</p><p>The <code>time</code> shell variable can be set to execute the <code>time</code> builtin command after the completion of any process that takes more than a given number of CPU seconds.</p>
<p>The <code>watch</code> and <code>who</code> shell variables can be set to report when selected users log in or out, and the <code>log</code> builtin command reports on those users at any time.</p> <h3>Native Language System support (+)</h3>
<p>The shell is eight bit clean (if so compiled; see the <code>version</code> shell variable) and thus supports character sets needing this capability. NLS support differs depending on whether or not the shell was compiled to use the system's NLS (again, see <code>version</code>). In either case, 7-bit ASCII is the default character code (e.g., the classification of which characters are printable) and sorting, and changing the <code>LANG</code> or <code>LC_CTYPE</code> environment variables causes a check for possible changes in these respects.</p>
<p>When using the system's NLS, the <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) function is called to determine appropriate character code/classification and sorting (e.g., ‘en_CA.UTF-8’ would yield ‘UTF-8’ as the character code). This function typically examines the <code>LANG</code> and <code>LC_CTYPE</code> environment variables; refer to the system documentation for further details. When not using the system's NLS, the shell simulates it by assuming that the ISO 8859-1 character set is used whenever either of the <code>LANG</code> and <code>LC_CTYPE</code> variables are set, regardless of their values. Sorting is not affected for the simulated NLS.</p>
<p>In addition, with both real and simulated NLS, all printable characters in the range \200-\377, i.e., those that have <code>M-</code><var>char</var> bindings, are automatically rebound to <code>self-insert-command</code>. The corresponding binding for the escape-<var>char</var> sequence, if any, is left alone. These characters are not rebound if the <code>NOREBIND</code> environment variable is set. This may be useful for the simulated NLS or a primitive real NLS which assumes full ISO 8859-1. Otherwise, all <code>M-</code><var>char</var> bindings in the range \240-\377 are effectively undone. Explicitly rebinding the relevant keys with <code>bindkey</code> is of course still possible.</p>
<p>Unknown characters (i.e., those that are neither printable nor control characters) are printed in the format \nnn. If the tty is not in 8 bit mode, other 8 bit characters are printed by converting them to ASCII and using standout mode. The shell never changes the 7/8 bit mode of the tty and tracks user-initiated changes of 7/8 bit mode. NLS users (or, for that matter, those who want to use a meta key) may need to explicitly set the tty in 8 bit mode through the appropriate <a href="/docs/linux/man/1-stty/">stty</a>(1) command in, e.g., the ~/.login file.</p> <h3>OS variant support (+)</h3>
<p>A number of new builtin commands are provided to support features in particular operating systems. All are described in detail in the Builtin commands section.</p>
<p>On systems that support TCF (aix-ibm370, aix-ps2), <code>getspath</code> and <code>setspath</code> get and set the system execution path, <code>getxvers</code> and <code>setxvers</code> get and set the experimental version prefix and <code>migrate</code> migrates processes between sites. The <code>jobs</code> builtin prints the site on which each job is executing.</p>
<p>Under BS2000, <code>bs2cmd</code> executes commands of the underlying BS2000/OSD operating system.</p>
<p>Under Domain/OS, <code>inlib</code> adds shared libraries to the current environment, <code>rootnode</code> changes the rootnode and <code>ver</code> changes the systype.</p>
<p>Under Mach, <code>setpath</code> is equivalent to Mach's setpath(1).</p>
<p>Under Masscomp/RTU and Harris CX/UX, <code>universe</code> sets the universe.</p>
<p>Under Harris CX/UX, <code>ucb</code> or <code>att</code> runs a command under the specified universe.</p>
<p>Under Convex/OS, <code>warp</code> prints or sets the universe.</p>
<p>The <code>VENDOR</code>, <code>OSTYPE</code>, and <code>MACHTYPE</code> environment variables indicate respectively the vendor, operating system and machine type (microprocessor class or machine model) of the system on which the shell thinks it is running. These are particularly useful when sharing one's home directory between several types of machines; one can, for example,</p> <pre>set path = (~/bin.$MACHTYPE /usr/ucb /bin /usr/bin .)</pre> <p>in one's ~/.login and put executables compiled for each machine in the appropriate directory.</p>
<p>The <code>version</code> shell variable indicates what options were chosen when the shell was compiled.</p>
<p>Note also the <code>newgrp</code> builtin, the <code>afsuser</code> and <code>echo_style</code> shell variables and the system-dependent locations of the shell's input files (see FILES).</p> <h3>Signal handling</h3>
<p>Login shells ignore interrupts when reading the file ~/.logout. The shell ignores quit signals unless started with <code>-q</code>. Login shells catch the terminate signal, but non-login shells inherit the terminate behavior from their parents. Other signals have the values which the shell inherited from its parent.</p>
<p>In shell scripts, the shell's handling of interrupt and terminate signals can be controlled with <code>onintr</code>, and its handling of hangups can be controlled with <code>hup</code> and <code>nohup</code>.</p>
<p>The shell exits on a hangup (see also the <code>logout</code> shell variable). By default, the shell's children do too, but the shell does not send them a hangup when it exits. <code>hup</code> arranges for the shell to send a hangup to a child when it exits, and <code>nohup</code> sets a child to ignore hangups.</p> <h3>Terminal management (+)</h3>
<p>The shell uses three different sets of terminal (“tty”) modes: ‘edit’, used when editing; ‘quote’, used when quoting literal characters; and ‘execute’, used when executing commands. The shell holds some settings in each mode constant, so commands which leave the tty in a confused state do not interfere with the shell. The shell also matches changes in the speed and padding of the tty. The list of tty modes that are kept constant can be examined and modified with the <code>setty</code> builtin. Note that although the editor uses CBREAK mode (or its equivalent), it takes typed-ahead characters anyway.</p>
<p>The <code>echotc</code>, <code>settc</code>, and <code>telltc</code> commands can be used to manipulate and debug terminal capabilities from the command line.</p>
<p>On systems that support SIGWINCH or SIGWINDOW, the shell adapts to window resizing automatically and adjusts the environment variables <code>LINES</code> and <code>COLUMNS</code> if set. If the environment variable <code>TERMCAP</code> contains ‘<code>li#</code>’ and ‘<code>co#</code>’ fields, the shell adjusts them to reflect the new window size.</p> <h2>REFERENCE</h2>
<p>The next sections of this manual describe all of the available Builtin commands, Special aliases (+), and Special shell variables.</p> <h3>Builtin commands</h3>
<dl> 
<dt><code>%</code><var>job</var></dt> 
<dd>A synonym for the <code>fg</code> builtin command.</dd> 
<dt><code>%</code><var>job</var> <code>&amp;</code></dt> 
<dd>A synonym for the <code>bg</code> builtin command.</dd> 
<dt><code>:</code></dt> 
<dd>Does nothing, successfully.</dd>
</dl>

<dl> 
<dt><code>@</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name</var> <code>=</code> <var>expr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name</var><code>[</code><var>index</var><code>] =</code> <var>expr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name</var><code>++|--</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name</var><code>[</code><var>index</var><code>]++|--</code></dt> 
<dd>The first form prints the values of all shell variables. <p>The second form assigns the value of <var>expr</var> to <var>name</var>.</p> <p>The third form assigns the value of <var>expr</var> to the <var>index</var>'th component of <var>name</var>; both <var>name</var> and its <var>index</var>'th component must already exist.</p> <p><var>expr</var> may contain the operators ‘<code>*</code>’, ‘<code>+</code>’, etc., as in C. If <var>expr</var> contains ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>&amp;</code>’, or ‘<code>|</code>’ then at least that part of <var>expr</var> must be placed within (‘<code></code>’ and ‘<code></code>’). Note that the syntax of <var>expr</var> has nothing to do with that described under Expressions.</p> <p>The fourth and fifth forms increment (‘<code>++</code>’) or decrement (‘<code>--</code>’) <var>name</var> or its <var>index</var>'th component.</p> <p>The space between ‘<code>@</code>’ and <var>name</var> is required. The spaces between <var>name</var> and ‘<code>=</code>’ and between ‘<code>=</code>’ and <var>expr</var> are optional. Components of <var>expr</var> must be separated by spaces.</p> </dd>
</dl>
<dl> 
<dt><code>alias</code> [<var>name</var> [<var>wordlist</var>]]</dt> 
<dd>Without arguments, prints all aliases. <p>With <var>name</var>, prints the alias for name.</p> <p>With <var>name</var> and <var>wordlist</var>, assigns <var>wordlist</var> as the alias of <var>name</var>. <var>wordlist</var> is command and filename substituted.</p> <p><var>name</var> may not be ‘<code>alias</code>’ or ‘<code>unalias</code>’. See also the <code>unalias</code> builtin command.</p> </dd> 
<dt><code>alloc</code></dt> 
<dd>Shows the amount of dynamic memory acquired, broken down into used and free memory. With an argument shows the number of free and used blocks in each size category. The categories start at size 8 and double at each step. This command's output may vary across system types, because systems other than the VAX may use a different memory allocator.</dd> 
<dt><code>bg</code> [<code>%</code><var>job</var> ...]</dt> 
<dd>Puts the specified jobs (or, without arguments, the current job) into the background, continuing each if it is stopped. <var>job</var> may be a number, a string, ‘<code></code>’, ‘<code>%</code>’, ‘<code>+</code>’, or ‘<code>-</code>’ as described under Jobs.</dd>
</dl>

<dl> 
<dt><code>bindkey</code> [<code>-l</code>|<code>-d</code>|<code>-e</code>|<code>-v</code>|<code>-u</code>] (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>bindkey</code> [<code>-a</code>] [<code>-b</code>] [<code>-k</code>] [<code>-r</code>] [<code>--</code>] <var>key</var> (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>bindkey</code> [<code>-a</code>] [<code>-b</code>] [<code>-k</code>] [<code>-c</code>|<code>-s</code>] [<code>--</code>] <var>key command</var> (+)</dt> 
<dd>The first form either lists all bound keys and the editor command to which each is bound, lists a description of the commands, or binds all keys to a specific mode. <p>The second form lists the editor command to which <var>key</var> is bound.</p> <p>The third form binds the editor command <var>command</var> to <var>key</var>.</p> <p>Supported <code>bindkey</code> options:</p> <dl> 
<dt><b>Option</b></dt> 
<dd><code>bindkey</code> <b>description</b></dd> 
<dt><code>-a</code></dt> 
<dd>Lists or changes key-bindings in the alternative key map. This is the key map used in <code>vimode</code> command mode.</dd> 
<dt><code>-b</code></dt> 
<dd><var>key</var> is interpreted as a control character written <code>^</code><var>character</var> (e.g., <code>^A</code>) or <code>C-</code><var>character</var> (e.g., <code>C-A</code>), a meta character written <code>M-</code><var>character</var> (e.g., <code>M-A</code>), a function key written <code>F-</code><var>string</var> (e.g., <code>F-string</code>), or an extended prefix key written <code>X-</code><var>character</var> (e.g., <code>X-A</code>).</dd> 
<dt><code>-c</code></dt> 
<dd><var>command</var> is interpreted as a builtin or external command instead of an editor command.</dd> 
<dt><code>-d</code></dt> 
<dd>Binds all keys to the standard bindings for the default editor, as per <code>-e</code> and <code>-v</code>.</dd> 
<dt><code>-e</code></dt> 
<dd>Binds all keys to <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-style bindings. Unsets <code>vimode</code>.</dd> 
<dt><code>-k</code></dt> 
<dd><var>key</var> is interpreted as a symbolic arrow key name, which may be one of ‘down’, ‘up’, ‘left’, or ‘right’.</dd> 
<dt><code>-l</code></dt> 
<dd>Lists all editor commands and a short description of each.</dd> 
<dt><code>-r</code></dt> 
<dd>Removes <var>key</var>'s binding. Be careful: ‘<code>bindkey -r</code>’ does <i>not</i> bind <var>key</var> to <code>self-insert-command</code>, it unbinds <var>key</var> completely.</dd> 
<dt><code>-s</code></dt> 
<dd><var>command</var> is taken as a literal string and treated as terminal input when <var>key</var> is typed. Bound keys in <var>command</var> are themselves reinterpreted, and this continues for ten levels of interpretation.</dd> 
<dt><code>-u</code> (or any invalid option)</dt> 
<dd>Prints a usage message.</dd> 
<dt><code>-v</code></dt> 
<dd>Binds all keys to <a href="/docs/linux/man/1-vi/">vi</a>(1)-style bindings. Sets <code>vimode</code>.</dd> 
<dt><code>--</code></dt> 
<dd>Forces a break from option processing, so the next word is taken as <var>key</var> even if it begins with ‘<code>-</code>’.</dd> </dl> <p><var>key</var> may be a single character or a string. If a command is bound to a string, the first character of the string is bound to <code>sequence-lead-in</code> and the entire string is bound to the command.</p> <p>Control characters in <var>key</var> can be literal (they can be typed by preceding them with the editor command <code>quoted-insert</code>, normally bound to <code>^V</code>) or written caret-character style, e.g., <code>^A</code>. Delete is written <code>^?</code> (caret-question mark). <var>key</var> and <var>command</var> can contain backslashed escape sequences (in the style of System V <a href="/docs/linux/man/1-echo/">echo</a>(1)) as follows:</p> <dl> 
<dt><b>Escape</b></dt> 
<dd><b>Description</b></dd> 
<dt><code>\a</code></dt> 
<dd>Bell.</dd> 
<dt><code>\b</code></dt> 
<dd>Backspace.</dd> 
<dt><code>\e</code></dt> 
<dd>Escape.</dd> 
<dt><code>\f</code></dt> 
<dd>Form feed.</dd> 
<dt><code>\n</code></dt> 
<dd>Newline.</dd> 
<dt><code>\r</code></dt> 
<dd>Carriage return.</dd> 
<dt><code>\t</code></dt> 
<dd>Horizontal tab.</dd> 
<dt><code>\v</code></dt> 
<dd>Vertical tab.</dd> 
<dt><code>\</code><var>nnn</var></dt> 
<dd>The ASCII character corresponding to the octal number <var>nnn</var>.</dd> </dl> <p>‘<code>\</code>’ nullifies the special meaning of the following character, if it has any, notably ‘<code>\</code>’ and ‘<code>^</code>’.</p> </dd>
</dl>
<dl> 
<dt><code>bs2cmd</code> <var>bs2000-command</var> (+)</dt> 
<dd>Passes <var>bs2000-command</var> to the BS2000 command interpreter for execution. Only non-interactive commands can be executed, and it is not possible to execute any command that would overlay the image of the current process, like /EXECUTE or /CALL-PROCEDURE. (BS2000 only)</dd> 
<dt><code>break</code></dt> 
<dd>Causes execution to resume after the <code>end</code> of the nearest enclosing <code>foreach</code> or <code>while</code>. The remaining commands on the current line are executed. Multi-level breaks are thus possible by writing them all on one line.</dd> 
<dt><code>breaksw</code></dt> 
<dd>Causes a break from a <code>switch</code>, resuming after the <code>endsw</code>.</dd> 
<dt><code>builtins</code> (+)</dt> 
<dd>Prints the names of all builtin commands.</dd> 
<dt><code>bye</code> (+)</dt> 
<dd>A synonym for the <code>logout</code> builtin command. Available only if the shell was so compiled; see the <code>version</code> shell variable.</dd> 
<dt><code>case</code> <var>label</var><code>:</code></dt> 
<dd>A label in a <code>switch</code> statement as discussed below.</dd> 
<dt><code>cd</code> [<code>-p</code>] [<code>-l</code>] [<code>-n</code>|<code>-v</code>] [<code>--</code>] [<var>name</var>]</dt> 
<dd>If a directory <var>name</var> is given, changes the shell's working directory to <var>name</var>. If not, changes to <code>home</code>, unless the <code>cdtohome</code> variable is not set, in which case a <var>name</var> is required. If <var>name</var> is ‘<code>-</code>’ it is interpreted as the previous working directory (see Other substitutions (+)). (+) If <var>name</var> is not a subdirectory of the current directory (and does not begin with ‘<code>/</code>’, ‘<code>./</code>’ or ‘<code>../</code>’), each component of the variable <code>cdpath</code> is checked to see if it has a subdirectory <var>name</var>. Finally, if all else fails but <var>name</var> is a shell variable whose value begins with ‘<code>/</code>’ or ‘<code>.</code>’, then this is tried to see if it is a directory, and the <code>-p</code> option is implied. <p>With <code>-p</code>, prints the final directory stack, just like <code>dirs</code>. The <code>-l</code>, <code>-n</code>, and <code>-v</code> flags have the same effect on <code>cd</code> as on <code>dirs</code>, and they imply <code>-p</code> (+). Using <code>--</code> forces a break from option processing so the next word is taken as the directory <var>name</var> even if it begins with ‘<code>-</code>’ (+).</p> <p>See also the <code>implicitcd</code> and <code>cdtohome</code> shell variables.</p> </dd> 
<dt><code>chdir</code></dt> 
<dd>A synonym for the <code>cd</code> builtin command.</dd> 
<dt><code>complete</code> [<var>command</var> [<var>word</var><code>/</code><var>pattern</var><code>/</code><var>list</var>[<code>:</code><var>select</var>]<code>/</code>[[<var>suffix</var>]<code>/</code>] ...]] (+)</dt> 
<dd>Without arguments, lists all completions. <p>With <var>command</var>, lists completions for <var>command</var>.</p> <p>With <var>command</var> and <var>word</var> ..., defines completions.</p> <p><var>command</var> may be a full command name or a glob-pattern (see Filename substitution). It can begin with ‘<code>-</code>’ to indicate that completion should be used only when <code>command</code> is ambiguous.</p> <p><var>word</var> specifies which word relative to the current word is to be completed, and may be one of the following:</p> <dl> 
<dt><var>word</var></dt> 
<dd><b>Completion word</b></dd> 
<dt><code>c</code></dt> 
<dd>Current-word completion. <var>pattern</var> is a glob-pattern which must match the beginning of the current word on the command line. <var>pattern</var> is ignored when completing the current word.</dd> 
<dt><code>C</code></dt> 
<dd>Like ‘<code>c</code>’, but includes <var>pattern</var> when completing the current word.</dd> 
<dt><code>n</code></dt> 
<dd>Next-word completion. <var>pattern</var> is a glob-pattern which must match the beginning of the previous word on the command line.</dd> 
<dt><code>N</code></dt> 
<dd>Like ‘<code>n</code>’, but must match the beginning of the word two before the current word.</dd> 
<dt><code>p</code></dt> 
<dd>Position-dependent completion. <var>pattern</var> is a numeric range, with the same syntax used to index shell variables, which must include the current word.</dd> </dl> <p><var>list</var>, the list of possible completions, may be one of the following:</p> <dl> 
<dt><var>list</var></dt> 
<dd><b>Completion item</b></dd> 
<dt><code>a</code></dt> 
<dd>Aliases.</dd> 
<dt><code>b</code></dt> 
<dd>Bindings (editor commands).</dd> 
<dt><code>c</code></dt> 
<dd>Commands (builtin or external commands).</dd> 
<dt><code>C</code></dt> 
<dd>External commands which begin with the supplied path prefix.</dd> 
<dt><code>d</code></dt> 
<dd>Directories.</dd> 
<dt><code>D</code></dt> 
<dd>Directories which begin with the supplied path prefix.</dd> 
<dt><code>e</code></dt> 
<dd>Environment variables.</dd> 
<dt><code>f</code></dt> 
<dd>Filenames.</dd> 
<dt><code>F</code></dt> 
<dd>Filenames which begin with the supplied path prefix.</dd> 
<dt><code>g</code></dt> 
<dd>Groupnames.</dd> 
<dt><code>j</code></dt> 
<dd>Jobs.</dd> 
<dt><code>l</code></dt> 
<dd>Limits.</dd> 
<dt><code>n</code></dt> 
<dd>Nothing.</dd> 
<dt><code>s</code></dt> 
<dd>Shell variables.</dd> 
<dt><code>S</code></dt> 
<dd>Signals.</dd> 
<dt><code>t</code></dt> 
<dd>Plain (“text”) files.</dd> 
<dt><code>T</code></dt> 
<dd>Plain (“text”) files which begin with the supplied path prefix.</dd> 
<dt><code>v</code></dt> 
<dd>Any variables.</dd> 
<dt><code>u</code></dt> 
<dd>Usernames.</dd> 
<dt><code>x</code></dt> 
<dd>Like ‘<code>n</code>’, but prints <var>select</var> when <code>list-choices</code> is used.</dd> 
<dt><code>X</code></dt> 
<dd>Completions.</dd> 
<dt><code>$</code><var>var</var></dt> 
<dd>Words from the variable <var>var</var>.</dd> 
<dt><code>(...)</code></dt> 
<dd>Words from the given list.</dd> 
<dt><code>`...`</code></dt> 
<dd>Words from the output of command.</dd> </dl> <p><var>select</var> is an optional glob-pattern. If given, words from only <var>list</var> that match <var>select</var> are considered and the <code>fignore</code> shell variable is ignored. The <var>list</var> types ‘<code>$<var>var</var></code>’, ‘<code>(...)</code>’, and ‘<code>`...`</code>’ may not have a <var>select</var> pattern, and ‘<code>x</code>’ uses <var>select</var> as an explanatory message when the <code>list-choices</code> editor command is used.</p> <p><var>suffix</var> is a single character to be appended to a successful completion. If null, no character is appended. If omitted (in which case the fourth delimiter can also be omitted), a slash is appended to directories and a space to other words.</p> <p><var>command</var> invoked from <var>list</var> ‘<code>`...`</code>’ has the additional environment variable <code>COMMAND_LINE</code> set, which contains (as its name indicates) contents of the current (already typed in) command line. One can examine and use contents of the <code>COMMAND_LINE</code> environment variable in a custom script to build more sophisticated completions (see completion for <a href="/docs/linux/man/1-svn/">svn</a>(1) included in this package).</p> <p>Now for some examples. Some commands take only directories as arguments, so there's no point completing plain files.</p> <pre>&gt; complete cd 'p/1/d/'</pre> <p>completes only the first word following ‘<code>cd</code>’ (‘<code>p/1</code>’) with a directory. ‘<code>p</code>’-type completion can also be used to narrow down command completion:</p> <pre>&gt; co[^D]
complete compress
&gt; complete -co* 'p/0/(compress)/'
&gt; co[^D]
&gt; compress</pre> <p>This completion completes commands (words in position 0, ‘<code>p/0</code>’) which begin with ‘<code>co</code>’ (thus matching ‘<code>co*</code>’) to ‘<code>compress</code>’ (the only word in the list). The leading ‘<code>-</code>’ indicates that this completion is to be used with only ambiguous commands.</p> <pre>&gt; complete find 'n/-user/u/'</pre> <p>is an example of ‘<code>n</code>’-type completion. Any word following ‘<code>find</code>’ and immediately following ‘<code>-user</code>’ is completed from the list of users.</p> <pre>&gt; complete cc 'c/-I/d/'</pre> <p>demonstrates ‘<code>c</code>’-type completion. Any word following ‘<code>cc</code>’ and beginning with ‘<code>-I</code>’ is completed as a directory. ‘<code>-I</code>’ is not taken as part of the directory because we used lowercase ‘<code>c</code>’.</p> <p>Different <var>list</var>s are useful with different commands.</p> <pre>&gt; complete alias 'p/1/a/'
&gt; complete man 'p/*/c/'
&gt; complete set 'p/1/s/'
&gt; complete true 'p/1/x:Truth has no options./'</pre> <p>These complete words following ‘<code>alias</code>’ with aliases, ‘<code>man</code>’ with commands, and ‘<code>set</code>’ with shell variables. <code>true</code> doesn't have any options, so ‘<code>x</code>’ does nothing when completion is attempted and prints</p> <p><code>Truth has no options.</code></p> when completion choices are listed. <p>Note that the ‘<code>man</code>’ example, and several other examples below, could just as well have used ‘<code>'c/*'</code>’ or ‘<code>'n/*'</code>’ as ‘<code>'p/*'</code>’.</p> <p>Words can be completed from a variable evaluated at completion time,</p> <pre>&gt; complete ftp 'p/1/$hostnames/'
&gt; set hostnames = (rtfm.mit.edu tesla.ee.cornell.edu)
&gt; ftp [^D]
rtfm.mit.edu tesla.ee.cornell.edu
&gt; ftp [^C]
&gt; set hostnames = (rtfm.mit.edu tesla.ee.cornell.edu uunet.uu.net)
&gt; ftp [^D]
rtfm.mit.edu tesla.ee.cornell.edu uunet.uu.net</pre> <p>or from a command run at completion time:</p> <pre>&gt; complete kill 'p/*/`ps | awk \{print\ \$1\}`/'
&gt; kill -9 [^D]
23113 23377 23380 23406 23429 23529 23530 PID</pre> <p>Note that the <code>complete</code> command does not itself quote its arguments, so the braces, space and ‘<code>$</code>’ in ‘<code>{print $1}</code>’ must be quoted explicitly.</p> <p>One command can have multiple completions:</p> <pre>&gt; complete dbx 'p/2/(core)/' 'p/*/c/'</pre> <p>completes the second argument to ‘<code>dbx</code>’ with the word ‘<code>core</code>’ and all other arguments with commands. Note that the positional completion is specified before the next-word completion. Because completions are evaluated from left to right, if the next-word completion were specified first it would always match and the positional completion would never be executed. This is a common mistake when defining a completion.</p> <p>The <var>select</var> pattern is useful when a command takes files with only particular forms as arguments. For example,</p> <pre>&gt; complete cc 'p/*/f:*.[cao]/'</pre> <p>completes ‘<code>cc</code>’ arguments to files ending in only ‘<code>.c</code>’, ‘<code>.a</code>’, or ‘<code>.o</code>’. <var>select</var> can also exclude files, using negation of a glob-pattern as described under Filename substitution. One might use</p> <pre>&gt; complete rm 'p/*/f:^*.{c,h,cc,C,tex,1,man,l,y}/'</pre> <p>to exclude precious source code from ‘<code>rm</code>’ completion. Of course, one could still type excluded names manually or override the completion mechanism using the <code>complete-word-raw</code> or <code>list-choices-raw</code> editor commands.</p> <p>The ‘<code>C</code>’, ‘<code>D</code>’, ‘<code>F</code>’, and ‘<code>T</code>’ <var>list</var>s are like ‘<code>c</code>’, ‘<code>d</code>’, ‘<code>f</code>’, and ‘<code>t</code>’ respectively, but they use the <var>select</var> argument in a different way: to restrict completion to files beginning with a particular path prefix. For example, the Elm mail program uses ‘<code>=</code>’ as an abbreviation for one's mail directory. One might use</p> <pre>&gt; complete elm c@=@F:$HOME/Mail/@</pre> <p>to complete</p> <p><code>elm -f =</code></p> as if it were <p><code>elm -f ~/Mail/</code></p> Note that we used the separator ‘<code>@</code>’ instead of ‘<code>/</code>’ to avoid confusion with the <var>select</var> argument, and we used ‘<code>$HOME</code>’ instead of ‘<code>~</code>’ because home directory substitution works at only the beginning of a word. <p><var>suffix</var> is used to add a nonstandard suffix (not space or ‘<code>/</code>’ for directories) to completed words.</p> <pre>&gt; complete finger 'c/*@/$hostnames/' 'p/1/u/@'</pre> <p>completes arguments to ‘<code>finger</code>’ from the list of users, appends an ‘<code>@</code>’, and then completes after the ‘<code>@</code>’ from the ‘<code>hostnames</code>’ variable. Note again the order in which the completions are specified.</p> <p>Finally, here's a complex example for inspiration:</p> <pre>&gt; complete find \
'n/-name/f/' 'n/-newer/f/' 'n/-{,n}cpio/f/' \
'n/-exec/c/' 'n/-ok/c/' 'n/-user/u/' \
'n/-group/g/' 'n/-fstype/(nfs 4.2)/' \
'n/-type/(b c d f l p s)/' \
'c/-/(name newer cpio ncpio exec ok user \
group fstype type atime ctime depth inum \
ls mtime nogroup nouser perm print prune \
size xdev)/' \
'p/*/d/'</pre> <p>This completes words following ‘<code>-name</code>’, ‘<code>-newer</code>’, ‘<code>-cpio</code>’, or ‘<code>-ncpio</code>’ (note the pattern which matches both) to files, words following ‘<code>-exec</code>’ or ‘<code>-ok</code>’ to commands, words following ‘<code>-user</code>’ and ‘<code>-group</code>’ to users and groups respectively and words following ‘<code>-fstype</code>’ or ‘<code>-type</code>’ to members of the given lists. It also completes the switches themselves from the given list (note the use of ‘<code>c</code>’-type completion) and completes anything not otherwise completed to a directory. Whew.</p> <p>Remember that programmed completions are ignored if the word being completed is a tilde substitution (beginning with ‘<code>~</code>’) or a variable (beginning with ‘<code>$</code>’). See also the <code>uncomplete</code> builtin command.</p> </dd> 
<dt><code>continue</code></dt> 
<dd>Continues execution of the nearest enclosing <code>while</code> or <code>foreach</code>. The rest of the commands on the current line are executed.</dd> 
<dt><code>default:</code></dt> 
<dd>Labels the default case in a <code>switch</code> statement. It should come after all <code>case</code> labels.</dd>
</dl>

<dl> 
<dt><code>dirs</code> [<code>-l</code>] [<code>-n</code>|<code>-v</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>dirs</code> <code>-S</code>|<code>-L</code> [<var>filename</var>] (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>dirs</code> <code>-c</code> (+)</dt> 
<dd>The first form prints the directory stack. The top of the stack is at the left and the first directory in the stack is the current directory. With <code>-l</code>, ‘<code>~</code>’ or ‘<code>~<var>name</var></code>’ in the output is expanded explicitly to <code>home</code> or the pathname of the home directory for user <var>name</var>. (+) With <code>-n</code>, entries are wrapped before they reach the edge of the screen. (+) With <code>-v</code>, entries are printed one per line, preceded by their stack positions. (+) If more than one of <code>-n</code> or <code>-v</code> is given, <code>-v</code> takes precedence. <code>-p</code> is accepted but does nothing. <p>The second form with <code>-S</code> saves the directory stack to <var>filename</var> as a series of <code>cd</code> and <code>pushd</code> commands. The second form with <code>-L</code> sources <var>filename</var>, which is presumably a directory stack file saved by the <code>-S</code> option or the <code>savedirs</code> mechanism. In either case, <code>dirsfile</code> is used if <var>filename</var> is not given and ~/.cshdirs is used if <code>dirsfile</code> is unset.</p> <p>Note that login shells do the equivalent of</p> <p><code>dirs -L</code></p> on startup and, if <code>savedirs</code> is set, <p><code>dirs -S</code></p> before exiting. Because only ~/.tcshrc is normally sourced before ~/.cshdirs, <code>dirsfile</code> should be set in ~/.tcshrc rather than ~/.login. <p>The third form clears the directory stack.</p> </dd>
</dl>
<dl> 
<dt><code>echo</code> [<code>-n</code>] <var>word</var> ...</dt> 
<dd>Writes each <var>word</var> to the shell's standard output, separated by spaces and terminated with a newline. The <code>echo_style</code> shell variable may be set to emulate (or not) the flags and escape sequences of the BSD and/or System V versions of <a href="/docs/linux/man/1-echo/">echo</a>(1); see Escape sequences (+) and <a href="/docs/linux/man/1-echo/">echo</a>(1).</dd> 
<dt><code>echotc</code> [<code>-sv</code>] <var>arg</var> ... (+)</dt> 
<dd>Exercises the terminal capabilities (see <a href="/docs/linux/man/5-termcap/">termcap</a>(5)) in <var>arg</var>. For example, <p><code>echotc home</code></p> sends the cursor to the home position, <p><code>echotc cm 3 10</code></p> sends it to column 3 and row 10, and <p><code>echotc ts 0; echo &quot;This is a test.&quot;; echotc fs</code></p> prints <p><code>This is a test.</code></p> in the status line. <p>If <var>arg</var> is ‘<code>baud</code>’, ‘<code>cols</code>’, ‘<code>lines</code>’, ‘<code>meta</code>’, or ‘<code>tabs</code>’, prints the value of that capability (“yes” or “no” indicating that the terminal does or does not have that capability). One might use this to make the output from a shell script less verbose on slow terminals, or limit command output to the number of lines on the screen:</p> <pre>&gt; set history=`echotc lines`
&gt; @ history--</pre> <p>Termcap strings may contain wildcards which will not echo correctly. One should use double quotes when setting a shell variable to a terminal capability string, as in the following example that places the date in the status line:</p> <pre>&gt; set tosl=&quot;`echotc ts 0`&quot;
&gt; set frsl=&quot;`echotc fs`&quot;
&gt; echo -n &quot;$tosl&quot;;date; echo -n &quot;$frsl&quot;</pre> <p>With <code>-s</code>, nonexistent capabilities return the empty string rather than causing an error. With <code>-v</code>, messages are verbose.</p> </dd>
</dl>

<dl> 
<dt><code>else</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endif</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endsw</code></dt> 
<dd>See the description of the <code>foreach</code>, <code>if</code>, <code>switch</code>, and <code>while</code> statements below.</dd>
</dl>
<dl> 
<dt><code>eval</code> <var>arg</var> ...</dt> 
<dd>Treats the arguments as input to the shell and executes the resulting command(s) in the context of the current shell. This is usually used to execute commands generated as the result of command or variable substitution, because parsing occurs before these substitutions. See <a href="/docs/linux/man/1-tset/">tset</a>(1) for a sample use of <code>eval</code>.</dd> 
<dt><code>exec</code> <var>command</var> ...</dt> 
<dd>Executes the specified <var>command</var> in place of the current shell.</dd> 
<dt><code>exit</code> [<var>expr</var>]</dt> 
<dd>The shell exits either with the value of the specified <var>expr</var> (an expression, as described under Expressions) or, without <var>expr</var>, with the value 0.</dd> 
<dt><code>fg</code> [<code>%</code><var>job</var> ...]</dt> 
<dd>Brings the specified jobs (or, without arguments, the current job) into the foreground, continuing each if it is stopped. <var>job</var> may be a number, a string, ‘<code></code>’, ‘<code>%</code>’, ‘<code>+</code>’, or ‘<code>-</code>’ as described under Jobs. See also the <code>run-fg-editor</code> editor command.</dd> 
<dt><code>filetest -</code><var>op file</var> ... (+)</dt> 
<dd>Applies <var>op</var> (which is a file inquiry operator as described under File inquiry operators) to each <var>file</var> and returns the results as a space-separated list.</dd>
</dl>

<dl> 
<dt><code>foreach</code> <var>name</var> <code>(</code><var>wordlist</var><code>)</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> 
<dd>Successively sets the variable <var>name</var> to each member of <var>wordlist</var> and executes the sequence of commands between this command and the matching <code>end</code>. (Both <code>foreach</code> and <code>end</code> must appear alone on separate lines.) The builtin command <code>continue</code> may be used to continue the loop prematurely and the builtin command <code>break</code> to terminate it prematurely. When this command is read from the terminal, the loop is read once prompting with <p><code>foreach? </code></p> (or <code>prompt2</code>) before any statements in the loop are executed. If you make a mistake typing in a loop at the terminal you can rub it out.</dd>
</dl>
<dl> 
<dt><code>getspath</code> (+)</dt> 
<dd>Prints the system execution path. (TCF only)</dd> 
<dt><code>getxvers</code> (+)</dt> 
<dd>Prints the experimental version prefix. (TCF only)</dd> 
<dt><code>glob</code> <var>word</var> ...</dt> 
<dd>Like <code>echo</code>, but the <code>-n</code> parameter is not recognized and words are delimited by null characters in the output. Useful for programs which wish to use the shell to filename expand a list of words.</dd> 
<dt><code>goto</code> <var>word</var></dt> 
<dd><var>word</var> is filename and command-substituted to yield a string of the form ‘<var>label</var>’. The shell rewinds its input as much as possible, searches for a line of the form <p><code><var>label</var>:</code></p> possibly preceded by blanks or tabs, and continues execution after that line.</dd> 
<dt><code>hashstat</code></dt> 
<dd>Prints a statistics line indicating how effective the internal hash table has been at locating commands (and avoiding <code>exec</code>'s). An <code>exec</code> is attempted for each component of the <code>path</code> where the hash function indicates a possible hit, and in each component which does not begin with a ‘<code>/</code>’. <p>On machines without <a href="/docs/linux/man/2-vfork/">vfork</a>(2), prints only the number and size of hash buckets.</p> </dd>
</dl>

<dl> 
<dt><code>history</code> [<code>-hTr</code>] [<var>n</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>history</code> <code>-S</code>|<code>-L</code>|<code>-M</code> [<var>filename</var>] (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>history</code> <code>-c</code> (+)</dt> 
<dd>The first form prints the history event list. If <var>n</var> is given only the <var>n</var> most recent events are printed or saved. With <code>-h</code>, the history list is printed without leading numbers. If <code>-T</code> is specified, timestamps are printed also in comment form. This can be used to produce files suitable for loading with <p><code>history -L</code></p> or <p><code>source -h</code></p> <p>With <code>-r</code>, the order of printing is most recent first rather than oldest first.</p> <p>The second form with <code>-S</code> saves the history list to <var>filename</var>. If the first word of the <code>savehist</code> shell variable is set to a number, at most that many lines are saved. If the second word of <code>savehist</code> is set to ‘<code>merge</code>’, the history list is merged with the existing history file instead of replacing it (if there is one) and sorted by time stamp. (+) Merging is intended for an environment like the X Window System with several shells in simultaneous use. If the second word of <code>savehist</code> is ‘<code>merge</code>’ and the third word is set to ‘<code>lock</code>’, the history file update will be serialized with other shell sessions that would possibly like to merge history at exactly the same time.</p> <p>The second form with <code>-L</code> appends <var>filename</var> (which is presumably a history list saved by the <code>-S</code> option or the <code>savehist</code> mechanism) to the history list. <code>-M</code> is like <code>-L</code>, but the contents of <var>filename</var> are merged into the history list and sorted by timestamp. In either case, <code>histfile</code> is used if <var>filename</var> is not given and ~/.history is used if <code>histfile</code> is unset.</p> <p>Note that</p> <p><code>history -L</code></p> is exactly like <p><code>source -h</code></p> except that it does not require a filename. <p>Note that login shells do the equivalent of</p> <p><code>history -L</code></p> on startup and, if <code>savehist</code> is set, <p><code>history -S</code></p> before exiting. Because only ~/.tcshrc is normally sourced before ~/.history, <code>histfile</code> should be set in ~/.tcshrc rather than ~/.login. <p>If <code>histlit</code> is set, the first and second forms print and save the literal (unexpanded) form of the history list.</p> <p>The third form clears the history list.</p> </dd>
</dl>
<dl> 
<dt><code>hup</code> [<var>command</var>] (+)</dt> 
<dd>With <var>command</var>, runs <var>command</var> such that it will exit on a hangup signal and arranges for the shell to send it a hangup signal when the shell exits. Note that commands may set their own response to hangups, overriding <code>hup</code>. Without an argument, causes the non-interactive shell only to exit on a hangup for the remainder of the script. See also Signal handling and the <code>nohup</code> builtin command.</dd> 
<dt><code>if</code> <code>(</code><var>expr</var><code>)</code> <var>command</var></dt> 
<dd>If <var>expr</var> (an expression, as described under Expressions) evaluates true, then <var>command</var> is executed. Variable substitution on <var>command</var> happens early, at the same time it does for the rest of the <code>if</code> command. <var>command</var> must be a simple command, not an alias, a pipeline, a command list or a parenthesized command list, but it may have arguments. Input/output redirection occurs even if <var>expr</var> is false and <var>command</var> is thus <i>not</i> executed; this is a bug.</dd>
</dl>

<dl> 
<dt><code>if</code> <code>(</code><var>expr</var><code>) then</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>else if</code> <code>(</code><var>expr2</var><code>) then</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>else</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endif</code></dt> 
<dd>If the specified <var>expr</var> is true then the commands to the first <code>else</code> are executed; otherwise if <var>expr2</var> is true then the commands to the second <code>else</code> are executed, etc. Any number of <code>else if</code> pairs are possible; only one <code>endif</code> is needed. The <code>else</code> part is likewise optional. (The words <code>else</code> and <code>endif</code> must appear at the beginning of input lines; the <code>if</code> must appear alone on its input line or after an <code>else</code>.)</dd>
</dl>

<dl> 
<dt><code>inlib</code> <var>shared-library</var> ... (+)</dt> 
<dd>Adds each <var>shared-library</var> to the current environment. There is no way to remove a shared library. (Domain/OS only)</dd>
</dl>

<dl> 
<dt><code>jobs</code> [<code>-l</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>jobs</code> <code>-Z</code> [<var>title</var>] (+)</dt> 
<dd>The first form lists the active jobs. With <code>-l</code>, lists process IDs in addition to the normal information. On TCF systems, prints the site on which each job is executing. <p>The second form with the <code>-Z</code> option sets the process title to <var>title</var> using <a href="/docs/linux/man/3-setproctitle/">setproctitle</a>(3) where available. If no <var>title</var> is provided, the process title will be cleared.</p>  </dd> 
<dt><code>kill</code> <code>-l</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>kill</code> [<code>-s</code> <var>signal</var>] <code>%</code><var>job</var>|<var>pid</var> ...</dt> 
<dd>The first form lists the signal names. <p>The second form sends the specified <var>signal</var> (or, if none is given, the TERM (terminate) signal) to the specified jobs or processes. <var>job</var> may be a number, a string, ‘<code></code>’, ‘<code>%</code>’, ‘<code>+</code>’, or ‘<code>-</code>’ as described under Jobs. Signals are either given by number or by name (as given in /usr/include/signal.h, stripped of the prefix ‘SIG’).</p> <p>There is no default <var>job</var>; entering just</p> <p><code>kill</code></p> does not send a signal to the current job. If the signal being sent is TERM (terminate) or HUP (hangup), then the job or process is sent a CONT (continue) signal as well.</dd>
</dl>
<dl> 
<dt><code>limit</code> [<code>-h</code>] [<var>resource</var> [<var>maximum-use</var>]]</dt> 
<dd>Limits the consumption by the current process and each process it creates to not individually exceed <var>maximum-use</var> on the specified <var>resource</var>. <p>If no <var>maximum-use</var> is given, then the current limit for <var>resource</var> is printed.</p> <p>If no <var>resource</var> is given, then all limitations are given.</p> <p>If the <code>-h</code> flag is given, the hard limits are used instead of the current limits. The hard limits impose a ceiling on the values of the current limits. Only the super-user may raise the hard limits, but a user may lower or raise the current limits within the legal range.</p> <p>Controllable <var>resource</var> types currently include (if supported by the OS):</p> <dl> 
<dt><var>resource</var></dt> 
<dd><b>Resource description</b></dd> 
<dt><code>concurrency</code></dt> 
<dd>Maximum number of threads for this process.</dd> 
<dt><code>coredumpsize</code></dt> 
<dd>Size of the largest core dump that will be created.</dd> 
<dt><code>cputime</code></dt> 
<dd>Maximum number of cpu-seconds to be used by each process.</dd> 
<dt><code>datasize</code></dt> 
<dd>Maximum growth of the data+stack region via <a href="/docs/linux/man/2-sbrk/">sbrk</a>(2) beyond the end of the program text.</dd> 
<dt><code>descriptors</code> or <code>openfiles</code></dt> 
<dd>Maximum number of open files for this process.</dd> 
<dt><code>filesize</code></dt> 
<dd>Largest single file which can be created.</dd> 
<dt><code>heapsize</code></dt> 
<dd>Maximum amount of memory a process may allocate per <a href="/docs/linux/man/2-brk/">brk</a>(2) system call.</dd> 
<dt><code>kqueues</code></dt> 
<dd>Maximum number of kqueues allocated for this process.</dd> 
<dt><code>maxlocks</code></dt> 
<dd>Maximum number of locks for this user.</dd> 
<dt><code>maxmessage</code></dt> 
<dd>Maximum number of bytes in POSIX mqueues for this user.</dd> 
<dt><code>maxnice</code></dt> 
<dd>Maximum nice priority the user is allowed to raise mapped from [19...-20] to [0...39] for this user.</dd> 
<dt><code>maxproc</code></dt> 
<dd>Maximum number of simultaneous processes for this user id.</dd> 
<dt><code>maxrtprio</code></dt> 
<dd>Maximum realtime priority for this user.</dd> 
<dt><code>maxrttime</code></dt> 
<dd>Timeout for RT tasks in microseconds for this user.</dd> 
<dt><code>maxsignal</code></dt> 
<dd>Maximum number of pending signals for this user.</dd> 
<dt><code>maxthread</code></dt> 
<dd>Maximum number of simultaneous threads (lightweight processes) for this user id.</dd> 
<dt><code>memorylocked</code></dt> 
<dd>Maximum size which a process may lock into memory using <a href="/docs/linux/man/2-mlock/">mlock</a>(2).</dd> 
<dt><code>memoryuse</code></dt> 
<dd>Maximum amount of physical memory a process may have allocated to it at a given time.</dd> 
<dt><code>posixlocks</code></dt> 
<dd>Maximum number of POSIX advisory locks for this user.</dd> 
<dt><code>pseudoterminals</code></dt> 
<dd>Maximum number of pseudo-terminals for this user.</dd> 
<dt><code>sbsize</code></dt> 
<dd>Maximum size of socket buffer usage for this user.</dd> 
<dt><code>stacksize</code></dt> 
<dd>Maximum size of the automatically-extended stack region.</dd> 
<dt><code>swapsize</code></dt> 
<dd>Maximum amount of swap space reserved or used for this user.</dd> 
<dt><code>threads</code></dt> 
<dd>Maximum number of threads for this process.</dd> 
<dt><code>vmemoryuse</code></dt> 
<dd>Maximum amount of virtual memory a process may have allocated to it at a given time (address space).</dd> </dl> <p><var>maximum-use</var> may be given as a (floating point or integer) number followed by a scale factor. For all limits other than <code>cputime</code> the default scale is ‘<code>k</code>’ or ‘<code>kilobytes</code>’ (1024 bytes); a scale factor of ‘<code>m</code>’ or ‘<code>megabytes</code>’ (1048576 bytes) or ‘<code>g</code>’ or ‘<code>gigabytes</code>’ (1073741824 bytes) may also be used. For <code>cputime</code> the default scaling is ‘<code>seconds</code>’, while ‘<code>m</code>’ for minutes or ‘<code>h</code>’ for hours, or a time of the form ‘<var>mm</var><code>:</code><var>ss</var>’ giving minutes and seconds may be used.</p> <p>If <var>maximum-use</var> is ‘<code>unlimited</code>’, then the limitation on the specified <var>resource</var> is removed (this is equivalent to the <code>unlimit</code> builtin command).</p> <p>For both <var>resource</var> names and scale factors, unambiguous prefixes of the names suffice.</p> </dd> 
<dt><code>log</code> (+)</dt> 
<dd>Prints the <code>watch</code> shell variable and reports on each user indicated in <code>watch</code> who is logged in, regardless of when they last logged in. See also <code>watchlog</code>.</dd> 
<dt><code>login</code></dt> 
<dd>Terminates a login shell, replacing it with an instance of /bin/login. This is one way to log off, included for compatibility with <a href="/docs/linux/man/1-sh/">sh</a>(1).</dd> 
<dt><code>logout</code></dt> 
<dd>Terminates a login shell. Especially useful if <code>ignoreeof</code> is set.</dd> 
<dt><code>ls-F</code> [<code>-</code><var>switch</var> ...] [<var>file</var> ...] (+)</dt> 
<dd>Lists files like <p><code>ls -F</code></p> but much faster. <p><code>ls-F</code> identifies each type of special file in the listing with a special character suffix:</p>  <dl> 
<dt><b>Suffix</b></dt> 
<dd><b>Special file type</b>  </dd> 
<dt><code>/</code></dt> 
<dd>Directory.</dd> 
<dt><code>*</code></dt> 
<dd>Executable.</dd> 
<dt><code>#</code></dt> 
<dd>Block device.</dd> 
<dt><code>%</code></dt> 
<dd>Character device.</dd> 
<dt><code>|</code></dt> 
<dd>Named pipe (systems with named pipes only).</dd> 
<dt><code>=</code></dt> 
<dd>Socket (systems with sockets only).</dd> 
<dt><code>@</code></dt> 
<dd>Symbolic link (systems with symbolic links only).</dd> 
<dt><code>+</code></dt> 
<dd>Hidden directory (AIX only) or context dependent (HP/UX only).</dd> 
<dt><code>:</code></dt> 
<dd>Network special (HP/UX only).</dd> </dl> <p>If the <code>listlinks</code> shell variable is set, symbolic links are identified in more detail (on only systems that have them, of course):</p>  <dl> 
<dt><b>Suffix</b></dt> 
<dd><b>Symbolic link type</b>  </dd> 
<dt><code>@</code></dt> 
<dd>Symbolic link to a non-directory.</dd> 
<dt><code>&gt;</code></dt> 
<dd>Symbolic link to a directory.</dd> 
<dt><code>&amp;</code></dt> 
<dd>Orphaned (broken) symbolic link.</dd> </dl> <p><code>listlinks</code> also slows down <code>ls-F</code> and causes partitions holding files pointed to by symbolic links to be mounted.</p> <p>If the <code>listflags</code> shell variable is set to ‘<code>x</code>’, ‘<code>a</code>’, or ‘<code>A</code>’, or any combination thereof (e.g., ‘<code>xA</code>’), they are used as flags to <code>ls-F</code>, making it act like</p> <pre>ls -xF
ls -Fa
ls -FA</pre> <p>or a combination, for example</p> <p><code>ls -FxA</code></p> <p>On machines where</p> <p><code>ls -C</code></p> is not the default, <code>ls-F</code> acts like <p><code>ls -CF</code></p> unless <code>listflags</code> contains an ‘<code>x</code>’, in which case it acts like <p><code>ls -xF</code></p> <p><code>ls-F</code> passes its arguments to <a href="/docs/linux/man/1-ls/">ls</a>(1) if it is given any switches, so</p> <p><code>alias ls ls-F</code></p> generally does the right thing. <p>The <code>ls-F</code> builtin can list files using different colors depending on the file type or extension. See the <code>color</code> shell variable and the <code>CLICOLOR_FORCE</code>, <code>LSCOLORS</code>, and <code>LS_COLORS</code> environment variables.</p> </dd>
</dl>

<dl> 
<dt><code>migrate</code> [<code>-</code><var>site</var>] <var>pid</var>|<code>%</code><var>jobid</var> ... (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>migrate</code> <code>-</code><var>site</var> (+)</dt> 
<dd>The first form migrates the process or job to the site specified or the default site determined by the system path. (TCF only) <p>The second form is equivalent to</p> <p><code>migrate -<var>site</var> <code>$$</code></code></p> in that it migrates the current process to the specified site. Migrating the shell itself can cause unexpected behavior, because the shell does not like to lose its tty. (TCF only)</dd>
</dl>
<dl> 
<dt><code>newgrp</code> [<code>-</code>] [<var>group</var>] (+)</dt> 
<dd>Equivalent to <p><code>exec newgrp</code></p> as per <a href="/docs/linux/man/1-newgrp/">newgrp</a>(1). Available only if the shell was so compiled; see the <code>version</code> shell variable.</dd> 
<dt><code>nice</code> [<code>+</code><var>number</var>] [<var>command</var>]</dt> 
<dd>Increments the scheduling priority for the shell by <var>number</var>, or, without <var>number</var>, by 4. With <var>command</var>, runs <var>command</var> at the appropriate priority. The greater the <var>number</var>, the less cpu the process gets. The super-user may decrement the priority by using <p><code>nice -<var>number</var> <code>...</code></code></p> <p><var>command</var> is always executed in a sub-shell, and the restrictions placed on commands in simple <code>if</code> statements apply.</p> </dd> 
<dt><code>nohup</code> [<var>command</var>]</dt> 
<dd>With <var>command</var>, runs <var>command</var> such that it will ignore hangup signals. Note that commands may set their own response to hangups, overriding <code>nohup</code>. <p>Without an argument, causes the non-interactive shell only to ignore hangups for the remainder of the script. See also Signal handling and the <code>hup</code> builtin command.</p> </dd> 
<dt><code>notify</code> [<code>%</code><var>job</var> ...]</dt> 
<dd>Causes the shell to notify the user asynchronously when the status of any of the specified jobs (or, without <code>%</code><var>job</var>, the current job) changes, instead of waiting until the next prompt as is usual. <var>job</var> may be a number, a string, ‘<code></code>’, ‘<code>%</code>’, ‘<code>+</code>’, or ‘<code>-</code>’ as described under Jobs. See also the <code>notify</code> shell variable.</dd> 
<dt><code>onintr</code> [<code>-</code>|<var>label</var>]</dt> 
<dd>Controls the action of the shell on interrupts. Without arguments, restores the default action of the shell on interrupts, which is to terminate shell scripts or to return to the terminal command input level. <p>With ‘<code>-</code>’, causes all interrupts to be ignored.</p> <p>With <var>label</var>, causes the shell to execute a</p> <p><code>goto <var>label</var></code></p> when an interrupt is received or a child process terminates because it was interrupted. <p><code>onintr</code> is ignored if the shell is running detached and in system startup files (see FILES), where interrupts are disabled anyway.</p> </dd> 
<dt><code>popd</code> [<code>-p</code>] [<code>-l</code>] [<code>-n</code>|<code>-v</code>] [<code>+</code><var>n</var>]</dt> 
<dd>Without arguments, pops the directory stack and returns to the new top directory. <p>With a number ‘<code>+<var>n</var></code>’, discards the <var>n</var>th entry in the stack.</p> <p>Finally, all forms of <code>popd</code> print the final directory stack, just like <code>dirs</code>. The <code>pushdsilent</code> shell variable can be set to prevent this and the <code>-p</code> flag can be given to override <code>pushdsilent</code>. The <code>-l</code>, <code>-n</code>, and <code>-v</code> flags have the same effect on <code>popd</code> as on <code>dirs</code>. (+)</p> </dd> 
<dt><code>printenv</code> [<var>name</var>] (+)</dt> 
<dd>Prints the names and values of all environment variables or, with <var>name</var>, the value of the environment variable <var>name</var>.</dd> 
<dt><code>pushd</code> [<code>-p</code>] [<code>-l</code>] [<code>-n</code>|<code>-v</code>] [<var>name</var>|<code>+</code><var>n</var>]</dt> 
<dd>Without arguments, exchanges the top two elements of the directory stack. If <code>pushdtohome</code> is set, <code>pushd</code> without arguments acts as <p><code>pushd ~</code></p> like <code>cd</code>. (+) <p>With <var>name</var>, pushes the current working directory onto the directory stack and changes to <var>name</var>. If <var>name</var> is ‘<code>-</code>’ it is interpreted as the previous working directory (see Filename substitution). (+) If <code>dunique</code> is set, <code>pushd</code> removes any instances of <var>name</var> from the stack before pushing it onto the stack. (+)</p> <p>With a number ‘<code>+<var>n</var></code>’, rotates the <var>n</var>th element of the directory stack around to be the top element and changes to it. If <code>dextract</code> is set, however,</p> <p><code>pushd +<var>n</var></code></p> extracts the <var>n</var>th directory, pushes it onto the top of the stack and changes to it. (+) <p>Finally, all forms of <code>pushd</code> print the final directory stack, just like <code>dirs</code>. The <code>pushdsilent</code> shell variable can be set to prevent this and the <code>-p</code> flag can be given to override <code>pushdsilent</code>. The <code>-l</code>, <code>-n</code>, and <code>-v</code> flags have the same effect on <code>pushd</code> as on <code>dirs</code>. (+)</p> </dd> 
<dt><code>rehash</code></dt> 
<dd>Causes the internal hash table of the contents of the directories in the <code>path</code> variable to be recomputed. This is needed if the <code>autorehash</code> shell variable is not set and new commands are added to directories in <code>path</code> while you are logged in. With <code>autorehash</code>, a new command will be found automatically, except in the special case where another command of the same name which is located in a different directory already exists in the hash table. Also flushes the cache of home directories built by tilde expansion.</dd> 
<dt><code>repeat</code> <var>count</var> <var>command</var></dt> 
<dd>The specified <var>command</var>, which is subject to the same restrictions as the <var>command</var> in the one line <code>if</code> statement above, is executed <var>count</var> times. I/O redirections occur exactly once, even if <var>count</var> is 0.</dd> 
<dt><code>rootnode</code> <code>//</code><var>nodename</var> (+)</dt> 
<dd>Changes the rootnode to //<var>nodename</var>, so that ‘<code>/</code>’ will be interpreted as ‘<code>//<var>nodename</var></code>’. (Domain/OS only)</dd>
</dl>

<dl> 
<dt><code>sched</code> (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>sched</code> [<code>+</code>]<var>hh</var><code>:</code><var>mm</var> <var>command</var> (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>sched</code> <code>-</code><var>n</var> (+)</dt> 
<dd>The first form prints the scheduled-event list. The <code>sched</code> shell variable may be set to define the format in which the scheduled-event list is printed. <p>The second form adds <var>command</var> to the scheduled-event list. For example,</p> <pre>&gt; sched 11:00 echo It\'s eleven o\'clock.</pre> <p>causes the shell to echo</p> <p><code>It's eleven o'clock.</code></p> at 11 AM. <p>The time may be in 12-hour AM/PM format</p> <pre>&gt; sched 5pm set prompt='[%h] It\'s after 5; go home: &gt;'</pre> <p>or may be relative to the current time:</p> <pre>&gt; sched +2:15 /usr/lib/uucp/uucico -r1 -sother</pre> <p>A relative time specification may not use AM/PM format.</p> <p>The third form removes item <var>n</var> from the event list:</p> <pre>&gt; sched
1  Wed Apr  4 15:42  /usr/lib/uucp/uucico -r1 -sother
2  Wed Apr  4 17:00  set prompt=[%h] It's after 5; go home: &gt;
&gt; sched -2
&gt; sched
1  Wed Apr  4 15:42  /usr/lib/uucp/uucico -r1 -sother</pre> <p>A command in the scheduled-event list is executed just before the first prompt is printed after the time when the command is scheduled. It is possible to miss the exact time when the command is to be run, but an overdue command will execute at the next prompt. A command which comes due while the shell is waiting for user input is executed immediately. However, normal operation of an already-running command will not be interrupted so that a scheduled-event list element may be run.</p> <p>This mechanism is similar to, but not the same as, the <a href="/docs/linux/man/1-at/">at</a>(1) command on some Unix systems. Its major disadvantage is that it may not run a command at exactly the specified time. Its major advantage is that because <code>sched</code> runs directly from the shell, it has access to shell variables and other structures. This provides a mechanism for changing one's working environment based on the time of day.</p>  </dd> 
<dt><code>set</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var> ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var><code>=</code><var>word</var> ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> [<code>-r</code>] [<code>-f</code>|<code>-l</code>] <var>name</var><code>=(</code><var>wordlist</var><code>)</code> ... (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var><code>[</code><var>index</var><code>]=</code><var>word</var> ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <code>-r</code> (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <code>-r</code> <var>name</var> ... (+)</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <code>-r</code> <var>name</var><code>=</code><var>word</var> ... (+)</dt> 
<dd>The first form of the command prints the value of all shell variables. Variables which contain more than a single word print as a parenthesized word list. <p>The second form sets <var>name</var> to the null string.</p> <p>The third form sets <var>name</var> to the single <var>word</var>.</p> <p>The fourth form sets <var>name</var> to the list of words in <var>wordlist</var>.</p> <p>In all cases the value is command and filename expanded. If <code>-r</code> is specified, the value is set read-only. If <code>-f</code> or <code>-l</code> are specified, set only unique words keeping their order. <code>-f</code> prefers the first occurrence of a word, and <code>-l</code> the last.</p> <p>The fifth form sets the <var>index</var>'th component of <var>name</var> to <var>word</var>; this component must already exist.</p> <p>The sixth form lists only the names of all shell variables that are read-only.</p> <p>The seventh form makes <var>name</var> read-only, whether or not it has a value.</p> <p>The eighth form is the same as the third form, but make <var>name</var> read-only at the same time.</p> <p>These arguments can be repeated to set and/or make read-only multiple variables in a single set command. Note, however, that variable expansion happens for all arguments before any setting occurs. Note also that ‘<code>=</code>’ can be adjacent to both <var>name</var> and <var>word</var> or separated from both by whitespace, but cannot be adjacent to only one or the other. See also the <code>unset</code> builtin command.</p> </dd>
</dl>
<dl> 
<dt><code>setenv</code> [<var>name</var> [<var>value</var>]]</dt> 
<dd>Without arguments, prints the names and values of all environment variables. <p>With <var>name</var>, sets the environment variable <var>name</var> to <var>value</var> or, without <var>value</var>, to the null string.</p> </dd> 
<dt><code>setpath</code> <var>path</var> (+)</dt> 
<dd>Equivalent to setpath(1). (Mach only)</dd> 
<dt><code>setspath</code> <code>LOCAL</code>|<var>site</var>|<var>cpu</var> ... (+)</dt> 
<dd>Sets the system execution path. (TCF only)</dd> 
<dt><code>settc</code> <var>cap value</var> (+)</dt> 
<dd>Tells the shell to believe that the terminal capability <var>cap</var> (as defined in <a href="/docs/linux/man/5-termcap/">termcap</a>(5)) has the value <var>value</var>. No sanity checking is done. Concept terminal users may have to <p><code>settc xn no</code></p> to get proper wrapping at the rightmost column.</dd> 
<dt><code>setty</code> [<code>-d</code>|<code>-q</code>|<code>-x</code>] [<code>-a</code>] [[<code>+</code>|<code>-</code>]<var>mode</var>] (+)</dt> 
<dd>Controls which tty modes (see Terminal management (+)) the shell does not allow to change. <code>-d</code>, <code>-q</code>, or <code>-x</code> tells <code>setty</code> to act on the ‘edit’, ‘quote’, or ‘execute’ set of tty modes respectively; without <code>-d</code>, <code>-q</code>, or <code>-x</code>, ‘execute’ is used. <p>Without other arguments, <code>setty</code> lists the modes in the chosen set which are fixed on (‘<code>+</code><var>mode</var>’) or off (‘<code>-</code><var>mode</var>’). The available modes, and thus the display, vary from system to system. With <code>-a</code>, lists all tty modes in the chosen set whether or not they are fixed. With <code>+</code><var>mode</var>, <code>-</code><var>mode</var>, or <var>mode</var>, fixes <var>mode</var> on or off or removes control from <var>mode</var> in the chosen set. For example,</p> <p><code>setty +echok echoe</code></p> fixes ‘<code>echok</code>’ mode on and allows commands to turn ‘<code>echoe</code>’ mode on or off, both when the shell is executing commands.</dd> 
<dt><code>setxvers</code> [<var>string</var>] (+)</dt> 
<dd>Set the experimental version prefix to <var>string</var>, or removes it if <var>string</var> is omitted. (TCF only)</dd> 
<dt><code>shift</code> [<var>variable</var>]</dt> 
<dd>Without arguments, discards <code>argv</code>[1] and shifts the members of <code>argv</code> to the left. It is an error for <code>argv</code> not to be set or to have fewer than one word as value. <p>With <var>variable</var>, performs the same function on <var>variable</var>.</p> </dd> 
<dt><code>source</code> [<code>-h</code>] <var>name</var> [<var>args</var> ...]</dt> 
<dd>The shell reads and executes commands from <var>name</var>. The commands are not placed on the history list. If any <var>args</var> are given, they are placed in <code>argv</code>. (+) <code>source</code> commands may be nested; if they are nested too deeply the shell may run out of file descriptors. An error in a <code>source</code> at any level terminates all nested <code>source</code> commands. <p>With <code>-h</code>, commands are placed on the history list instead of being executed, much like</p> <p><code>history -L</code></p> </dd> 
<dt><code>stop %</code><var>job</var>|<var>pid</var> ...</dt> 
<dd>Stops the specified jobs or processes which are executing in the background. <var>job</var> may be a number, a string, ‘<code></code>’, ‘<code>%</code>’, ‘<code>+</code>’, or ‘<code>-</code>’ as described under Jobs. <p>There is no default <var>job</var>; entering just</p> <p><code>stop</code></p> does not stop the current job.</dd> 
<dt><code>suspend</code></dt> 
<dd>Causes the shell to stop in its tracks, much as if it had been sent a stop signal with <code>^Z</code>. This is most often used to stop shells started by <a href="/docs/linux/man/1-su/">su</a>(1).</dd>
</dl>

<dl> 
<dt><code>switch</code> <code>(</code><var>string</var><code>)</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>case</code> <var>str1</var>:</dt> <dd style="width: auto;"> </dd> 
<dt><code>    ...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>    breaksw</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>default:</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>    ...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>    breaksw</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endsw</code></dt> 
<dd>Each case label is successively matched, against the specified <var>string</var> which is first command and filename expanded. The file metacharacters ‘<code>*</code>’, ‘<code>?</code>’, and ‘<code>[...]</code>’ may be used in the case labels, which are variable expanded. If none of the labels match before a <code>default</code> label is found, then the execution begins after the <code>default</code> label. Each case label and the <code>default</code> label must appear at the beginning of a line. The command <code>breaksw</code> causes execution to continue after the <code>endsw</code>. Otherwise control may fall through case labels and default labels as in C. If no label matches and there is no default, execution continues after the <code>endsw</code>.</dd>
</dl>
<dl> 
<dt><code>telltc</code> (+)</dt> 
<dd>Lists the values of all terminal capabilities (see <a href="/docs/linux/man/5-termcap/">termcap</a>(5)).</dd> 
<dt><code>termname</code> [<var>termtype</var>] (+)</dt> 
<dd>Tests if <var>termtype</var> (or the current value of <code>TERM</code> if no <var>termtype</var> is given) has an entry in the hosts <a href="/docs/linux/man/5-termcap/">termcap</a>(5) or <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) database. Prints the terminal type to stdout and returns 0 if an entry is present otherwise returns 1.</dd> 
<dt><code>time</code> [<var>command</var>]</dt> 
<dd>Executes <var>command</var> (which must be a simple command, not an alias, a pipeline, a command list or a parenthesized command list) and prints a time summary as described under the <code>time</code> variable. If necessary, an extra shell is created to print the time statistic when the command completes. <p>Without <var>command</var>, prints a time summary for the current shell and its children.</p> </dd> 
<dt><code>umask</code> [<var>value</var>]</dt> 
<dd>Sets the file creation mask to <var>value</var>, which is given in octal. Common values for the mask are 002, giving all access to the group and read and execute access to others, and 022, giving read and execute access to the group and others. <p>Without <var>value</var>, prints the current file creation mask.</p> </dd> 
<dt><code>unalias</code> <var>pattern</var></dt> 
<dd>Removes all aliases whose names match <var>pattern</var>. Thus <p><code>unalias *</code></p> removes all aliases. It is not an error for nothing to be <code>unalias</code>ed.</dd> 
<dt><code>uncomplete</code> <var>pattern</var> (+)</dt> 
<dd>Removes all completions whose names match <var>pattern</var>. Thus <p><code>uncomplete *</code></p> removes all completions. It is not an error for nothing to be <code>uncomplete</code>d.</dd> 
<dt><code>unhash</code></dt> 
<dd>Disables use of the internal hash table to speed location of executed programs.</dd> 
<dt><code>universe</code> <var>universe</var> (+)</dt> 
<dd>Sets the universe to <var>universe</var>. (Masscomp/RTU only)</dd> 
<dt><code>unlimit</code> [<code>-hf</code>] [<var>resource</var>]</dt> 
<dd>Removes the limitation on <var>resource</var> or, if no <var>resource</var> is specified, all <var>resource</var> limitations. <p>With <code>-h</code>, the corresponding hard limits are removed. Only the super-user may do this.</p> <p>Note that <code>unlimit</code> may not exit successful, since most systems do not allow <code>descriptors</code> to be unlimited.</p> <p>With <code>-f</code> errors are ignored.</p> </dd> 
<dt><code>unset</code> <var>pattern</var></dt> 
<dd>Removes all variables whose names match <var>pattern</var>, unless they are read-only. Thus <p><code>unset *</code></p> removes all variables unless they are read-only; this is a bad idea. <p>It is not an error for nothing to be <code>unset</code>.</p> </dd> 
<dt><code>unsetenv</code> <var>pattern</var></dt> 
<dd>Removes all environment variables whose names match <var>pattern</var>. Thus <p><code>unsetenv *</code></p> removes all environment variables; this is a bad idea. <p>It is not an error for nothing to be <code>unsetenv</code>ed.</p> </dd> 
<dt><code>ver</code> [<var>systype</var> [<var>command</var>]] (+)</dt> 
<dd>Without arguments, prints <code>SYSTYPE</code>. <p>With <var>systype</var>, sets <code>SYSTYPE</code> to <var>systype</var>.</p> <p>With <var>systype</var> and <var>command</var>, executes <var>command</var> under <var>systype</var>. <var>systype</var> may be ‘<code>bsd4.3</code>’ or ‘<code>sys5.3</code>’.</p> <p>(Domain/OS only)</p> </dd> 
<dt><code>wait</code></dt> 
<dd>The shell waits for all background jobs. If the shell is interactive, an interrupt will disrupt the wait and cause the shell to print the names and job numbers of all outstanding jobs.</dd> 
<dt><code>warp</code> <var>universe</var> (+)</dt> 
<dd>Sets the universe to <var>universe</var>. (Convex/OS only)</dd> 
<dt><code>watchlog</code> (+)</dt> 
<dd>An alternate name for the <code>log</code> builtin command. Available only if the shell was so compiled; see the <code>version</code> shell variable.</dd> 
<dt><code>where</code> <var>command</var> (+)</dt> 
<dd>Reports all known instances of <var>command</var>, including aliases, builtins and executables in <code>path</code>.</dd> 
<dt><code>which</code> <var>command</var> (+)</dt> 
<dd>Displays the command that will be executed by the shell after substitutions, <code>path</code> searching, etc. The builtin command is just like <a href="/docs/linux/man/1-which/">which</a>(1), but it correctly reports <code>tcsh</code> aliases and builtins and is 10 to 100 times faster. See also the <code>which-command</code> editor command.</dd>
</dl>

<dl> 
<dt><code>while</code> <code>(</code><var>expr</var><code>)</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>...</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> 
<dd>Executes the commands between the <code>while</code> and the matching <code>end</code> while <var>expr</var> (an expression, as described under Expressions) evaluates non-zero. <code>while</code> and <code>end</code> must appear alone on their input lines. <code>break</code> and <code>continue</code> may be used to terminate or continue the loop prematurely. If the input is a terminal, the user is prompted the first time through the loop as with <code>foreach</code>.</dd>
</dl> <h3>Special aliases (+)</h3>
<p>If set, each of these aliases executes automatically at the indicated time. They are all initially undefined.</p>
<p>Supported special aliases are:</p>
<dl> 
<dt><code>beepcmd</code></dt> 
<dd>Runs when the shell wants to ring the terminal bell.</dd> 
<dt><code>cwdcmd</code></dt> 
<dd>Runs after every change of working directory. For example, if the user is working on an X window system using <a href="/docs/linux/man/1-xterm/">xterm</a>(1) and a re-parenting window manager that supports title bars such as <a href="/docs/linux/man/1-twm/">twm</a>(1) and does <pre>&gt; alias cwdcmd  'echo -n &quot;^[]2;${HOST}:$cwd ^G&quot;'</pre> <p>then the shell will change the title of the running <a href="/docs/linux/man/1-xterm/">xterm</a>(1) to be the name of the host, a ‘<code>:</code>’, and the full current working directory. A fancier way to do that is</p> <pre>&gt; alias cwdcmd 'echo -n &quot;^[]2;${HOST}:$cwd^G^[]1;${HOST}^G&quot;'</pre> <p>This will put the hostname and working directory on the title bar but only the hostname in the icon manager menu.</p> <p>Note that putting a <code>cd</code>, <code>pushd</code>, or <code>popd</code> in <code>cwdcmd</code> may cause an infinite loop. It is the author's opinion that anyone doing so will get what they deserve.</p> </dd> 
<dt><code>jobcmd</code></dt> 
<dd>Runs before each command gets executed, or when the command changes state. This is similar to <code>postcmd</code>, but it does not print builtins. <pre>&gt; alias jobcmd  'echo -n &quot;^[]2\;\!#:q^G&quot;'</pre> <p>then executing</p> <p><code>vi foo.c</code></p> will put the command string in the xterm title bar.</dd> 
<dt><code>helpcommand</code></dt> 
<dd>Invoked by the <code>run-help</code> editor command. The command name for which help is sought is passed as sole argument. For example, if one does <pre>&gt; alias helpcommand '\!:1 --help'</pre> <p>then the help display of the command itself will be invoked, using the GNU help calling convention.</p> <p>Currently there is no easy way to account for various calling conventions (e.g., the customary Unix ‘<code>-h</code>’), except by using a table of many commands.</p> </dd> 
<dt><code>periodic</code></dt> 
<dd>Runs every <code>tperiod</code> minutes. This provides a convenient means for checking on common but infrequent changes such as new mail. For example, if one does <pre>&gt; set tperiod = 30
&gt; alias periodic checknews</pre> <p>then the checknews(1) program runs every 30 minutes.</p> <p>If <code>periodic</code> is set but <code>tperiod</code> is unset or set to 0, <code>periodic</code> behaves like <code>precmd</code>.</p> </dd> 
<dt><code>precmd</code></dt> 
<dd>Runs just before each prompt is printed. For example, if one does <pre>&gt; alias precmd date</pre> <p>then <a href="/docs/linux/man/1-date/">date</a>(1) runs just before the shell prompts for each command.</p> <p>There are no limits on what <code>precmd</code> can be set to do, but discretion should be used.</p> </dd> 
<dt><code>postcmd</code></dt> 
<dd>Runs before each command gets executed. <pre>&gt; alias postcmd  'echo -n &quot;^[]2\;\!#:q^G&quot;'</pre> <p>then executing</p> <p><code>vi foo.c</code></p> will put the command string in the xterm title bar.</dd> 
<dt><code>shell</code></dt> 
<dd>Specifies the interpreter for executable scripts which do not themselves specify an interpreter. The first word should be a full path name to the desired interpreter (e.g., ‘<code>/bin/csh</code>’ or ‘<code>/usr/local/bin/tcsh</code>’).</dd>
</dl> <h3>Special shell variables</h3>
<p>The variables described in this section have special meaning to the shell.</p>
<p>The shell sets <code>addsuffix</code>, <code>argv</code>, <code>autologout</code>, <code>csubstnonl</code>, <code>command</code>, <code>echo_style</code>, <code>edit</code>, <code>gid</code>, <code>group</code>, <code>home</code>, <code>loginsh</code>, <code>oid</code>, <code>path</code>, <code>prompt</code>, <code>prompt2</code>, <code>prompt3</code>, <code>shell</code>, <code>shlvl</code>, <code>tcsh</code>, <code>term</code>, <code>tty</code>, <code>uid</code>, <code>user</code>, and <code>version</code> at startup; they do not change thereafter unless changed by the user. The shell updates <code>cwd</code>, <code>dirstack</code>, <code>owd</code>, and <code>status</code> when necessary, and sets <code>logout</code> on logout.</p>
<p>The shell synchronizes <code>group</code>, <code>home</code>, <code>path</code>, <code>shlvl</code>, <code>term</code>, and <code>user</code> with the environment variables of the same names: whenever the environment variable changes the shell changes the corresponding shell variable to match (unless the shell variable is read-only) and vice versa. Note that although <code>cwd</code> and <code>PWD</code> have identical meanings, they are not synchronized in this manner, and that the shell automatically converts between the different formats of <code>path</code> and <code>PATH</code>.</p>
<p>Supported special shell variables are:</p>
<dl> 
<dt><code>addsuffix</code> (+)</dt> 
<dd>If set, filename completion adds ‘<code>/</code>’ to the end of directories and a space to the end of normal files when they are matched exactly. Set by default.</dd> 
<dt><code>afsuser</code> (+)</dt> 
<dd>If set, <code>autologout</code>'s autolock feature uses its value instead of the local username for kerberos authentication.</dd> 
<dt><code>ampm</code> (+)</dt> 
<dd>If set, all times are shown in 12-hour AM/PM format.</dd> 
<dt><code>anyerror</code> (+)</dt> 
<dd>This variable selects what is propagated to the value of the <code>status</code> variable. For more information see the description of the <code>status</code> variable below.</dd> 
<dt><code>argv</code></dt> 
<dd>The arguments to the shell. Positional parameters are taken from <code>argv</code>, i.e., ‘<code>$1</code>’ is replaced by ‘<code>$argv[1]</code>’, etc. Set by default, but usually empty in interactive shells.</dd> 
<dt><code>autocorrect</code> (+)</dt> 
<dd>If set, the <code>spell-word</code> editor command is invoked automatically before each completion attempt.</dd> 
<dt><code>autoexpand</code> (+)</dt> 
<dd>If set, the <code>expand-history</code> editor command is invoked automatically before each completion attempt. <p>If this is set to ‘<code>onlyhistory</code>’, then only history will be expanded and a second completion will expand filenames.</p> </dd> 
<dt><code>autolist</code> (+)</dt> 
<dd>If set, possibilities are listed after an ambiguous completion. <p>If set to ‘<code>ambiguous</code>’, possibilities are listed only when no new characters are added by completion.</p> </dd> 
<dt><code>autologout</code> (+)</dt> 
<dd>The first word is the number of minutes of inactivity before automatic logout. The optional second word is the number of minutes of inactivity before automatic locking. When the shell automatically logs out, it prints <p><code>auto-logout</code></p> sets the variable <code>logout</code> to ‘<code>automatic</code>’ and exits. When the shell automatically locks, the user is required to enter their password to continue working. Five incorrect attempts result in automatic logout. <p>Set to ‘<code>60</code>’ (automatic logout after 60 minutes, and no locking) by default in login and superuser shells, but not if the shell thinks it is running under a window system (i.e., the <code>DISPLAY</code> environment variable is set), the tty is a pseudo-tty (pty) or the shell was not so compiled (see the <code>version</code> shell variable).</p> <p>Unset <code>autologout</code> or set it to ‘<code>0</code>’ to disable automatic logout. See also the <code>afsuser</code> and <code>logout</code> shell variables.</p> </dd> 
<dt><code>autorehash</code> (+)</dt> 
<dd>If set, the internal hash table of the contents of the directories in the <code>path</code> variable will be recomputed if a command is not found in the hash table. In addition, the list of available commands will be rebuilt for each command completion or spelling correction attempt if set to ‘<code>complete</code>’ or ‘<code>correct</code>’ respectively; if set to ‘<code>always</code>’, this will be done for both cases.</dd> 
<dt><code>backslash_quote</code> (+)</dt> 
<dd>If set, backslashes (`\') always quote ‘<code>\</code>’, ‘<code>'</code>’, and ‘<code>&quot;</code>’. This may make complex quoting tasks easier, but it can cause syntax errors in <a href="/docs/linux/man/1-csh/">csh</a>(1) scripts.</dd> 
<dt><code>catalog</code></dt> 
<dd>The file name of the message catalog. If set, <code>tcsh</code> uses tcsh.${catalog} as a message catalog instead of default tcsh.</dd> 
<dt><code>cdpath</code></dt> 
<dd>A list of directories in which <code>cd</code> should search for subdirectories if they aren't found in the current directory.</dd> 
<dt><code>cdtohome</code> (+)</dt> 
<dd>If not set, <code>cd</code> requires a directory <var>name</var>, and will not go to the <code>home</code> directory if it's omitted. This is set by default.</dd> 
<dt><code>color</code></dt> 
<dd>If set, it enables color display for the builtin <code>ls-F</code> and it passes <code>--color=auto</code> to <a href="/docs/linux/man/1-ls/">ls</a>(1) (or <code>--color=always</code> if <code>CLICOLOR_FORCE</code> is set). Alternatively, it can be set to only ‘<code>ls-F</code>’ or only ‘<code>ls</code>’ to enable color for a specific command. Setting it to nothing is equivalent to setting it to ‘<code>(ls-F ls)</code>’. Color is disabled if the output is not directed to a terminal, unless <code>CLICOLOR_FORCE</code> is set.</dd> 
<dt><code>colorcat</code></dt> 
<dd>If set, it enables color escape sequence for NLS message files, and display colorful NLS messages.</dd> 
<dt><code>command</code> (+)</dt> 
<dd>If set, the command which was passed to the shell with the <code>-c</code> flag.</dd> 
<dt><code>compat_expr</code> (+)</dt> 
<dd>If set, the shell will evaluate expressions right to left, like the original <a href="/docs/linux/man/1-csh/">csh</a>(1).</dd> 
<dt><code>complete</code> (+)</dt> 
<dd>If set to ‘<code>igncase</code>’, the completion becomes case insensitive. <p>If set to ‘<code>enhance</code>’, completion ignores case and considers hyphens and underscores to be equivalent; it will also treat periods, hyphens and underscores (‘<code>.</code>’, ‘<code>-</code>’, and ‘<code>_</code>’) as word separators.</p> <p>If set to ‘<code>Enhance</code>’, completion matches uppercase and underscore characters explicitly and matches lowercase and hyphens in a case-insensitive manner; it will treat periods, hyphens and underscores as word separators.</p> </dd> 
<dt><code>continue</code> (+)</dt> 
<dd>If set to a list of commands, the shell will continue the listed commands, instead of starting a new one.</dd> 
<dt><code>continue_args</code> (+)</dt> 
<dd>Same as continue, but the shell will execute: <pre>echo `pwd` $argv &gt; ~/.&lt;cmd&gt;_pause; %&lt;cmd&gt;</pre> </dd> 
<dt><code>correct</code> (+)</dt> 
<dd>If set to ‘<code>cmd</code>’, commands are automatically spelling-corrected. <p>If set to ‘<code>complete</code>’, commands are automatically completed.</p> <p>If set to ‘<code>all</code>’, the entire command line is corrected.</p> </dd> 
<dt><code>csubstnonl</code> (+)</dt> 
<dd>If set, newlines and carriage returns in command substitution are replaced by spaces. Set by default.</dd> 
<dt><code>cwd</code></dt> 
<dd>The full pathname of the current directory. See also the <code>dirstack</code> and <code>owd</code> shell variables.</dd> 
<dt><code>dextract</code> (+)</dt> 
<dd>If set, <p><code>pushd +<var>n</var></code></p> extracts the <var>n</var>th directory from the directory stack rather than rotating it to the top.</dd> 
<dt><code>dirsfile</code> (+)</dt> 
<dd>The default location in which <p><code>dirs -S</code></p> and <p><code>dirs -L</code></p> look for a history file. If unset, ~/.cshdirs is used. Because only ~/.tcshrc is normally sourced before ~/.cshdirs, <code>dirsfile</code> should be set in ~/.tcshrc rather than ~/.login.</dd> 
<dt><code>dirstack</code> (+)</dt> 
<dd>An array of all the directories on the directory stack. ‘$dirstack[1]’ is the current working directory, ‘$dirstack[2]’ the first directory on the stack, etc. Note that the current working directory is ‘$dirstack[1]’ but ‘<code>=0</code>’ in directory stack substitutions, etc. One can change the stack arbitrarily by setting <code>dirstack</code>, but the first element (the current working directory) is always correct. See also the <code>cwd</code> and <code>owd</code> shell variables.</dd> 
<dt><code>dspmbyte</code> (+)</dt> 
<dd>Has an effect only if ‘<code>dspm</code>’ is listed as part of the <code>version</code> shell variable. <p>If set to ‘<code>euc</code>’, it enables display and editing EUC-kanji(Japanese) code.</p> <p>If set to ‘<code>sjis</code>’, it enables display and editing Shift-JIS(Japanese) code.</p> <p>If set to ‘<code>big5</code>’, it enables display and editing Big5(Chinese) code.</p> <p>If set to ‘<code>utf8</code>’, it enables display and editing Utf8(Unicode) code.</p> <p>If set to <i>exactly</i> 256 characters in the following format, it enables display and editing of original multi-byte code format:</p>  <p><code>&gt; set dspmbyte = <var>NNN</var>...<i>[250 characters]</i>...<var>NNN</var></code></p> <p>Each character <var>N</var> in the 256 character value corresponds (from left to right) to the ASCII codes 0x00, 0x01, 0x02, ..., 0xfd, 0xfe, 0xff at the same index. Each character is set to number 0, 1, 2 or 3, with the meaning:</p>  <dl> 
<dt><b>Number</b></dt> 
<dd><b>Multi-byte purpose</b>  </dd> 
<dt><code>0</code></dt> 
<dd>Not used for multi-byte characters.</dd> 
<dt><code>1</code></dt> 
<dd>Used for the first byte of a multi-byte character.</dd> 
<dt><code>2</code></dt> 
<dd>Used for the second byte of a multi-byte character.</dd> 
<dt><code>3</code></dt> 
<dd>Used for both the first byte and second byte of a multi-byte character.</dd> </dl> <p>For example, if set to 256 characters starting with ‘<code>001322</code>’, the value is interpreted as:</p> <table> <tr> <td><b>Character</b></td> <td><b>ASCII</b></td> <td><b>Multi-byte character use</b>  </td> </tr> <tr> <td><code>0</code></td> <td>0x00</td> <td>Not used.</td> </tr> <tr> <td><code>0</code></td> <td>0x01</td> <td>Not used.</td> </tr> <tr> <td><code>1</code></td> <td>0x02</td> <td>First byte.</td> </tr> <tr> <td><code>3</code></td> <td>0x03</td> <td>First byte and second byte.</td> </tr> <tr> <td><code>2</code></td> <td>0x04</td> <td>Second byte.</td> </tr> <tr> <td><code>2</code></td> <td>0x05</td> <td>Second byte.</td> </tr> </table> <p>The GNU coreutils version of <a href="/docs/linux/man/1-ls/">ls</a>(1) cannot display multi-byte filenames without the <code>-N</code> (<code>--literal</code>) option. If you are using this version, set the second word of dspmbyte to ‘<code>ls</code>’. If not, for example,</p> <p><code>ls-F -l</code></p> cannot display multi-byte filenames. <p>Note that this variable can only be used if KANJI and DSPMBYTE has been defined at compile time.</p> </dd> 
<dt><code>dunique</code> (+)</dt> 
<dd>If set, <code>pushd</code> removes any instances of <var>name</var> from the stack before pushing it onto the stack.</dd> 
<dt><code>echo</code></dt> 
<dd>If set, each command with its arguments is echoed just before it is executed. For non-builtin commands all expansions occur before echoing. Builtin commands are echoed before command and filename substitution, because these substitutions are then done selectively. Set by the <code>-x</code> command line option.</dd> 
<dt><code>echo_style</code> (+)</dt> 
<dd>The style of the <code>echo</code> builtin. May be set to: <dl> 
<dt><b>Value</b></dt> 
<dd><code>echo</code> <b>style</b></dd> 
<dt><code>bsd</code></dt> 
<dd>Don't echo a newline if the first argument is <code>-n</code>; the default for <a href="/docs/linux/man/1-csh/">csh</a>(1).</dd> 
<dt><code>sysv</code></dt> 
<dd>Recognize backslashed escape sequences in echo strings.</dd> 
<dt><code>both</code></dt> 
<dd>Recognize both the <code>-n</code> flag and backslashed escape sequences; the default for <code>tcsh</code>.</dd> 
<dt><code>none</code></dt> 
<dd>Recognize neither.</dd> </dl> <p>Set by default to the local system default. The BSD and System V options are described in the <a href="/docs/linux/man/1-echo/">echo</a>(1) man pages on the appropriate systems.</p> </dd> 
<dt><code>edit</code> (+)</dt> 
<dd>If set, the command-line editor is used. Set by default in interactive shells.</dd> 
<dt><code>editors</code> (+)</dt> 
<dd>A list of command names for the <code>run-fg-editor</code> editor command to match. If not set, the <code>EDITOR</code> (‘<code>ed</code>’ if unset) and <code>VISUAL</code> (‘<code>vi</code>’ if unset) environment variables will be used instead.</dd> 
<dt><code>ellipsis</code> (+)</dt> 
<dd>If set, the ‘<code>%c</code>’, ‘<code>%.</code>’, and ‘<code>%C</code>’ prompt sequences (see the <code>prompt</code> shell variable) indicate skipped directories with an ellipsis (‘<code>...</code>’) instead of ‘<code>/&lt;<var>skipped</var><code>&gt;</code></code>’.</dd> 
<dt><code>euid</code> (+)</dt> 
<dd>The user's effective user ID.</dd> 
<dt><code>euser</code> (+)</dt> 
<dd>The first matching passwd entry name corresponding to the effective user ID.</dd> 
<dt><code>fignore</code> (+)</dt> 
<dd>Lists file name suffixes to be ignored by completion.</dd> 
<dt><code>filec</code></dt> 
<dd>In <code>tcsh</code>, completion is always used and this variable is ignored by default. <p>If <code>edit</code> is unset, then the traditional <a href="/docs/linux/man/1-csh/">csh</a>(1) completion is used.</p> <p>If set in <a href="/docs/linux/man/1-csh/">csh</a>(1), filename completion is used.</p> </dd> 
<dt><code>gid</code> (+)</dt> 
<dd>The user's real group ID.</dd> 
<dt><code>globdot</code> (+)</dt> 
<dd>If set, wild-card glob patterns will match files and directories beginning with ‘<code>.</code>’ except for ‘.’ and ‘..’.</dd> 
<dt><code>globstar</code> (+)</dt> 
<dd>If set, the ‘<code>**</code>’ and ‘<code>***</code>’ file glob patterns will match any string of characters including ‘<code>/</code>’ traversing any existing sub-directories. For example, <p><code>ls **.c</code></p> will list all the .c files in the current directory tree. <p>If used by itself, it will match zero or more sub-directories. For example,</p> <p><code>ls /usr/include/**/time.h</code></p> will list any file named ‘<code>time.h</code>’ in the /usr/include directory tree; whereas <p><code>ls /usr/include/**time.h</code></p> will match any file in the /usr/include directory tree ending in ‘<code>time.h</code>’. <p>To prevent problems with recursion, the ‘<code>**</code>’ glob-pattern will not descend into a symbolic link containing a directory. To override this, use ‘<code>***</code>’.</p> </dd> 
<dt><code>group</code> (+)</dt> 
<dd>The user's group name.</dd> 
<dt><code>highlight</code></dt> 
<dd>If set, the incremental search match (in <code>i-search-back</code> and <code>i-search-fwd</code>) and the region between the mark and the cursor are highlighted in reverse video. <p>Highlighting requires more frequent terminal writes, which introduces extra overhead. If you care about terminal performance, you may want to leave this unset.</p> </dd> 
<dt><code>histchars</code></dt> 
<dd>A string value determining the characters used in History substitution. <p>The first character of its value is used as the history substitution character, replacing the default character ‘<code>!</code>’.</p> <p>The second character of its value replaces the character ‘<code>^</code>’ in quick substitutions.</p> </dd> 
<dt><code>histdup</code> (+)</dt> 
<dd>Controls handling of duplicate entries in the history list. <p>If set to ‘<code>all</code>’ only unique history events are entered in the history list.</p> <p>If set to ‘<code>prev</code>’ and the last history event is the same as the current command, then the current command is not entered in the history.</p> <p>If set to ‘<code>erase</code>’ and the same event is found in the history list, that old event gets erased and the current one gets inserted.</p> <p>Note that the ‘<code>prev</code>’ and ‘<code>all</code>’ options renumber history events so there are no gaps.</p> </dd> 
<dt><code>histfile</code> (+)</dt> 
<dd>The default location in which <p><code>history -S</code></p> and <p><code>history -L</code></p> look for a history file. <p>If unset, ~/.history is used.</p> <p><code>histfile</code> is useful when sharing the same home directory between different machines, or when saving separate histories on different terminals. Because only ~/.tcshrc is normally sourced before ~/.history, <code>histfile</code> should be set in ~/.tcshrc rather than ~/.login.</p> </dd> 
<dt><code>histlit</code> (+)</dt> 
<dd>If set, builtin and editor commands and the <code>savehist</code> mechanism use the literal (unexpanded) form of lines in the history list. See also the <code>toggle-literal-history</code> editor command.</dd> 
<dt><code>history</code></dt> 
<dd>The first word indicates the number of history events to save. <p>The optional second word (+) indicates the format in which history is printed; if not given, ‘<code>%h\t%T\t%R\n</code>’ is used. The format sequences are described below under <code>prompt</code>; note the variable meaning of ‘<code>%R</code>’.</p> <p>Set to ‘<code>100</code>’ by default.</p> </dd> 
<dt><code>home</code></dt> 
<dd>Initialized to the home directory of the invoker. The filename expansion of ‘<code>~</code>’ refers to this variable.</dd> 
<dt><code>ignoreeof</code></dt> 
<dd>If set to the empty string or ‘<code>0</code>’ and the input device is a terminal, the <code>end-of-file</code> command (usually generated by the user by typing <code>^D</code> on an empty line) causes the shell to print <p><code>Use &quot;exit&quot; to leave tcsh.</code></p> instead of exiting. This prevents the shell from accidentally being killed. Historically this setting exited after 26 successive EOF's to avoid infinite loops. <p>If set to a number ‘<i>n</i>’, the shell ignores <i>n</i> - 1 consecutive <code>end-of-file</code>s and exits on the <i>n</i>th (+).</p> <p>If unset, ‘<code>1</code>’ is used, i.e., the shell exits on a single <code>^D</code>.</p> </dd> 
<dt><code>implicitcd</code> (+)</dt> 
<dd>If set, the shell treats a directory name typed as a command as though it were a request to change to that directory. <p>If set to <code>verbose</code>, the change of directory is echoed to the standard output.</p> <p>This behavior is inhibited in non-interactive shell scripts, or for command strings with more than one word. Changing directory takes precedence over executing a like-named command, but it is done after alias substitutions. Tilde and variable expansions work as expected.</p> </dd> 
<dt><code>inputmode</code> (+)</dt> 
<dd>If set to ‘<code>insert</code>’ or ‘<code>overwrite</code>’, puts the editor into that input mode at the beginning of each line.</dd> 
<dt><code>killdup</code> (+)</dt> 
<dd>Controls handling of duplicate entries in the kill ring. <p>If set to ‘<code>all</code>’ only unique strings are entered in the kill ring.</p> <p>If set to ‘<code>prev</code>’ and the last killed string is the same as the current killed string, then the current string is not entered in the ring.</p> <p>If set to ‘<code>erase</code>’ and the same string is found in the kill ring, the old string is erased and the current one is inserted.</p> </dd> 
<dt><code>killring</code> (+)</dt> 
<dd>Indicates the number of killed strings to keep in memory. <p>Set to ‘<code>30</code>’ by default.</p> <p>If unset or set to less than ‘<code>2</code>’, the shell will only keep the most recently killed string.</p> <p>Strings are put in the killring by the editor commands that delete (kill) strings of text, e.g. <code>backward-delete-word</code>, <code>kill-line</code>, etc, as well as the <code>copy-region-as-kill</code> command. The <code>yank</code> editor command will yank the most recently killed string into the command-line, while <code>yank-pop</code> (see Editor commands (+)) can be used to yank earlier killed strings.</p> </dd> 
<dt><code>listflags</code> (+)</dt> 
<dd>If set to ‘<code>x</code>’, ‘<code>a</code>’, or ‘<code>A</code>’, or any combination thereof (e.g., ‘<code>xA</code>’), they are used as flags to <code>ls-F</code>, making it act like <pre>ls -xF
ls -Fa
ls -FA</pre> <p>or a combination, for example</p> <p><code>ls -FxA</code></p> <p>If the first word contains ‘<code>a</code>’, shows all files (even if they start with a ‘<code>.</code>’).</p> <p>If the first word contains ‘<code>A</code>’, shows all files but ‘<code>.</code>’ and ‘<code>..</code>’.</p> <p>If the first word contains ‘<code>x</code>’, sorts across instead of down.</p> <p>If the second word of <code>listflags</code> is set, it is used as the path to <a href="/docs/linux/man/1-ls/">ls</a>(1).</p> </dd> 
<dt><code>listjobs</code> (+)</dt> 
<dd>If set, all jobs are listed when a job is suspended. <p>If set to ‘<code>long</code>’, the listing is in long format.</p> </dd> 
<dt><code>listlinks</code> (+)</dt> 
<dd>If set, the <code>ls-F</code> builtin command shows the type of file to which each symbolic link points.</dd> 
<dt><code>listmax</code> (+)</dt> 
<dd>The maximum number of items which the <code>list-choices</code> editor command will list without asking first.</dd> 
<dt><code>listmaxrows</code> (+)</dt> 
<dd>The maximum number of rows of items which the <code>list-choices</code> editor command will list without asking first.</dd> 
<dt><code>loginsh</code> (+)</dt> 
<dd>Set by the shell if it is a login shell. Setting or unsetting it within a shell has no effect. See also <code>shlvl</code>.</dd> 
<dt><code>logout</code> (+)</dt> 
<dd>Set by the shell to ‘<code>normal</code>’ before a normal logout, ‘<code>automatic</code>’ before an automatic logout, and ‘<code>hangup</code>’ if the shell was killed by a hangup signal (see Signal handling). See also the <code>autologout</code> shell variable.</dd> 
<dt><code>mail</code></dt> 
<dd>A list of files and directories to check for incoming mail, optionally preceded by a numeric word. Before each prompt, if 10 minutes have passed since the last check, the shell checks each file and displays <p><code>You have new mail.</code></p> (or, if <code>mail</code> contains multiple files, <p><code>You have new mail in <var>name</var>.</code></p> ) if the filesize is greater than zero in size and has a modification time greater than its access time. <p>If you are in a login shell, then no mail file is reported unless it has been modified after the time the shell has started up, to prevent redundant notifications. Most login programs will tell you whether or not you have mail when you log in.</p> <p>If a file specified in <code>mail</code> is a directory, the shell will count each file within that directory as a separate message, and will report</p> <p><code>You have <var>n</var> mails.</code></p> or <p><code>You have <var>n</var> mails in <var>name</var>.</code></p> as appropriate. This functionality is provided primarily for those systems which store mail in this manner, such as the Andrew Mail System. <p>If the first word of <code>mail</code> is numeric it is taken as a different mail checking interval, in seconds.</p> <p>Under very rare circumstances, the shell may report</p> <p><code>You have mail.</code></p> instead of <p><code>You have new mail.</code></p> </dd> 
<dt><code>matchbeep</code> (+)</dt> 
<dd>If set to ‘<code>never</code>’, completion never beeps. <p>If set to ‘<code>nomatch</code>’, it beeps only when there is no match.</p> <p>If set to ‘<code>ambiguous</code>’, it beeps when there are multiple matches.</p> <p>If set to ‘<code>notunique</code>’, it beeps when there is one exact and other longer matches.</p> <p>If unset, ‘<code>ambiguous</code>’ is used.</p> </dd> 
<dt><code>nobeep</code> (+)</dt> 
<dd>If set, beeping is completely disabled. See also <code>visiblebell</code>.</dd> 
<dt><code>noclobber</code></dt> 
<dd>If set, restrictions are placed on output redirection to insure that files are not accidentally destroyed and that ‘<code>&gt;&gt;</code>’ redirections refer to existing files, as described in the Input/output section. <p>If contains ‘<code>ask</code>’, an interacive confirmation is presented, rather than an error.</p> <p>If contains ‘<code>notempty</code>’, ‘<code>&gt;</code>’ is allowed on empty files.</p> </dd> 
<dt><code>noding</code></dt> 
<dd>If set, disable the printing of <p><code>DING!</code></p> in the <code>prompt</code> time specifiers at the change of hour.</dd> 
<dt><code>noglob</code></dt> 
<dd>If set, Filename substitution and Directory stack substitution (+) are inhibited. This is most useful in shell scripts which do not deal with filenames, or after a list of filenames has been obtained and further expansions are not desirable.</dd> 
<dt><code>nokanji</code> (+)</dt> 
<dd>If set and the shell supports Kanji (see the <code>version</code> shell variable), it is disabled so that the meta key can be used.</dd> 
<dt><code>nonomatch</code></dt> 
<dd>If set, a Filename substitution or Directory stack substitution (+) which does not match any existing files is left untouched rather than causing an error. It is still an error for the substitution to be malformed. For example, <p><code>echo [</code></p> still gives an error.</dd> 
<dt><code>nostat</code> (+)</dt> 
<dd>A list of directories (or glob-patterns which match directories; see Filename substitution) that should not be <a href="/docs/linux/man/2-stat/">stat</a>(2)ed during a completion operation. This is usually used to exclude directories which take too much time to <a href="/docs/linux/man/2-stat/">stat</a>(2), for example /afs.</dd> 
<dt><code>notify</code></dt> 
<dd>If set, the shell announces job completions asynchronously. The default is to present job completions just before printing a prompt.</dd> 
<dt><code>oid</code> (+)</dt> 
<dd>The user's real organization ID. (Domain/OS only)</dd> 
<dt><code>owd</code> (+)</dt> 
<dd>The old working directory, equivalent to the ‘<code>-</code>’ used by <code>cd</code> and <code>pushd</code>. See also the <code>cwd</code> and <code>dirstack</code> shell variables.</dd> 
<dt><code>padhour</code></dt> 
<dd>If set, enable the printing of padding '0' for hours, in 24 and 12 hour formats. E.g., ‘07:45:42’ versus ‘7:45:42’.</dd> 
<dt><code>parseoctal</code></dt> 
<dd>To retain compatibily with older versions numeric variables starting with 0 are not interpreted as octal. Setting this variable enables proper octal parsing.</dd> 
<dt><code>path</code></dt> 
<dd>A list of directories in which to look for executable commands. <p>A null word specifies the current directory.</p> <p>If there is no <code>path</code> variable then only full path names will execute.</p> <p><code>path</code> is set by the shell at startup from the <code>PATH</code> environment variable or, if <code>PATH</code> does not exist, to a system-dependent default, such as</p> <p><code>(/usr/local/bin /usr/bsd /bin /usr/bin .)</code></p> <p>The shell may put ‘<code>.</code>’ first or last in <code>path</code> or omit it entirely depending on how it was compiled; see the <code>version</code> shell variable.</p> <p>A shell which is given neither the <code>-c</code> nor the <code>-t</code> option hashes the contents of the directories in <code>path</code> after reading ~/.tcshrc and each time <code>path</code> is reset.</p> <p>If one adds a new command to a directory in <code>path</code> while the shell is active, one may need to do a <code>rehash</code> for the shell to find it.</p> </dd> 
<dt><code>printexitvalue</code> (+)</dt> 
<dd>If set and an interactive program exits with a non-zero status, the shell prints <p><code>Exit <var>status</var></code></p> </dd> 
<dt><code>prompt</code></dt> 
<dd>The string which is printed before reading each command from the terminal. <p><code>prompt</code> may include any of the following formatting sequences (+), which are replaced by the given information:</p> <dl> 
<dt><b>Format</b></dt> 
<dd><b>Prompt information</b></dd> 
<dt><code>%/</code></dt> 
<dd>The current working directory.</dd> 
<dt><code>%~</code></dt> 
<dd>The current working directory, but with one's home directory represented by ‘<code>~</code>’ and other users' home directories represented by ‘<code>~<var>user</var></code>’ as per Filename substitution. ‘<code>~<var>user</var></code>’ substitution happens only if the shell has already used ‘<code>~<var>user</var></code>’ in a pathname in the current session.</dd> 
<dt><code>%c[[0]</code><var>n</var><code>]</code>, <code>%.[[0]</code><var>n</var><code>]</code></dt> 
<dd>The trailing component of the current working directory, or <var>n</var> trailing components if a digit <var>n</var> is given. If <var>n</var> begins with ‘<code>0</code>’, the number of skipped components precede the trailing component(s) in the format ‘<code>/&lt;<var>skipped</var><code>&gt;trailing</code></code>’. If the <code>ellipsis</code> shell variable is set, skipped components are represented by an ellipsis so the whole becomes ‘<code>...trailing</code>’. ‘<code>~</code>’ substitution is done as in ‘<code>%~</code>’ above, but the ‘<code>~</code>’ component is ignored when counting trailing components.</dd> 
<dt><code>%C</code></dt> 
<dd>Like ‘<code>%c</code>’, but without ‘<code>~</code>’ substitution.</dd> 
<dt><code>%h</code>, <code>%!</code>, <code>!</code></dt> 
<dd>The current history event number.</dd> 
<dt><code>%M</code></dt> 
<dd>The full hostname.</dd> 
<dt><code>%m</code></dt> 
<dd>The hostname up to the first ‘<code>.</code>’.</dd> 
<dt><code>%S</code> (<code>%s</code>)</dt> 
<dd>Start (stop) standout mode.</dd> 
<dt><code>%B</code> (<code>%b</code>)</dt> 
<dd>Start (stop) boldfacing mode.</dd> 
<dt><code>%U (%u)</code></dt> 
<dd>Start (stop) underline mode.</dd> 
<dt><code>%t</code>, <code>%@</code></dt> 
<dd>The time of day in 12-hour AM/PM format.</dd> 
<dt><code>%T</code></dt> 
<dd>Like ‘<code>%t</code>’, but in 24-hour format (but see the <code>ampm</code> shell variable).</dd> 
<dt><code>%p</code></dt> 
<dd>The ‘precise’ time of day in 12-hour AM/PM format, with seconds.</dd> 
<dt><code>%P</code></dt> 
<dd>Like ‘<code>%p</code>’, but in 24-hour format (but see the <code>ampm</code> shell variable).</dd> 
<dt><code>\</code><var>c</var></dt> 
<dd><var>c</var> is parsed as in <code>bindkey</code>.</dd> 
<dt><code>^</code><var>c</var></dt> 
<dd><var>c</var> is parsed as in <code>bindkey</code>.</dd> 
<dt><code>%%</code></dt> 
<dd>A single ‘<code>%</code>’.</dd> 
<dt><code>%n</code></dt> 
<dd>The user name.</dd> 
<dt><code>%N</code></dt> 
<dd>The effective user name.</dd> 
<dt><code>%j</code></dt> 
<dd>The number of jobs.</dd> 
<dt><code>%d</code></dt> 
<dd>The weekday in ‘Day’ format.</dd> 
<dt><code>%D</code></dt> 
<dd>The day in ‘dd’ format.</dd> 
<dt><code>%w</code></dt> 
<dd>The month in ‘Mon’ format.</dd> 
<dt><code>%W</code></dt> 
<dd>The month in ‘mm’ format.</dd> 
<dt><code>%y</code></dt> 
<dd>The year in ‘yy’ format.</dd> 
<dt><code>%Y</code></dt> 
<dd>The year in ‘yyyy’ format.</dd> 
<dt><code>%l</code></dt> 
<dd>The shell's tty.</dd> 
<dt><code>%L</code></dt> 
<dd>Clears from the end of the prompt to end of the display or the end of the line.</dd> 
<dt><code>%$</code></dt> 
<dd>Expands the shell or environment variable name immediately after the ‘<code>$</code>’.</dd> 
<dt><code>%#</code></dt> 
<dd>‘<code>&gt;</code>’ (or the first character of the <code>promptchars</code> shell variable) for normal users, ‘<code>#</code>’ (or the second character of <code>promptchars</code>) for the superuser.</dd> 
<dt><code>%{</code><var>string</var><code>%}</code></dt> 
<dd>Includes <code>string</code> as a literal escape sequence. It should be used only to change terminal attributes and should not move the cursor location. This cannot be the last sequence in <code>prompt</code>.</dd> 
<dt><code>%?</code></dt> 
<dd>The return code of the command executed just before the prompt.</dd> 
<dt><code>%R</code></dt> 
<dd>In <code>prompt2</code>, the status of the parser. In <code>prompt3</code>, the corrected string. In <code>history</code>, the history string.</dd> </dl> <p>‘<code>%B</code>’, ‘<code>%S</code>’, ‘<code>%U</code>’, and ‘<code>%{<var>string</var><code>%}</code></code>’ are available in only eight-bit-clean shells; see the <code>version</code> shell variable.</p> <p>The bold, standout and underline sequences are often used to distinguish a superuser shell. For example,</p>  <dl> 
<dt><code>&gt; set prompt = &quot;%m [%h] %B[%@]%b [%/] you rang? &quot;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>tut [37]</code> <code>[2:54pm]</code> <code>[/usr/accts/sys] you rang? _</code></dt> <dd style="width: auto;"> </dd> </dl> <p>If ‘<code>%t</code>’, ‘<code>%@</code>’, ‘<code>%T</code>’, ‘<code>%p</code>’, or ‘<code>%P</code>’ is used, and <code>noding</code> is not set, then print</p> <p><code>DING!</code></p> on the change of hour (i.e, ‘:00’ minutes) instead of the actual time. <p>Set by default to ‘<code>%# </code>’ in interactive shells.</p> </dd> 
<dt><code>prompt2</code> (+)</dt> 
<dd>The string with which to prompt in <code>while</code> and <code>foreach</code> loops and after lines ending in ‘<code>\</code>’. The same format sequences may be used as in <code>prompt</code>; note the variable meaning of ‘<code>%R</code>’. <p>Set by default to ‘<code>%R? </code>’ in interactive shells.</p> </dd> 
<dt><code>prompt3</code> (+)</dt> 
<dd>The string with which to prompt when confirming automatic spelling correction. The same format sequences may be used as in <code>prompt</code>; note the variable meaning of ‘<code>%R</code>’. <p>Set by default to ‘<code>CORRECT&gt;%R (y|n|e|a)? </code>’ in interactive shells.</p> </dd> 
<dt><code>promptchars</code> (+)</dt> 
<dd>If set (to a two-character string), the ‘<code>%#</code>’ formatting sequence in the <code>prompt</code> shell variable is replaced with the first character for normal users and the second character for the superuser.</dd> 
<dt><code>pushdtohome</code> (+)</dt> 
<dd>If set, <code>pushd</code> without arguments does <p><code>pushd ~</code></p> like <code>cd</code>.</dd> 
<dt><code>pushdsilent</code> (+)</dt> 
<dd>If set, <code>pushd</code> and <code>popd</code> do not print the directory stack.</dd> 
<dt><code>recexact</code> (+)</dt> 
<dd>If set, completion completes on an exact match even if a longer match is possible.</dd> 
<dt><code>recognize_only_executables</code> (+)</dt> 
<dd>If set, command listing displays only files in the path that are executable. Slow.</dd> 
<dt><code>rmstar</code> (+)</dt> 
<dd>If set, the user is prompted before <p><code>rm *</code></p> is executed.</dd> 
<dt><code>rprompt</code> (+)</dt> 
<dd>The string to print on the right-hand side of the screen (after the command input) when the prompt is being displayed on the left. It recognizes the same formatting characters as <code>prompt</code>. It will automatically disappear and reappear as necessary, to ensure that command input isn't obscured, and will appear only if the prompt, command input, and itself will fit together on the first line. <p>If <code>edit</code> isn't set, then <code>rprompt</code> will be printed after the prompt and before the command input.</p> </dd> 
<dt><code>savedirs</code> (+)</dt> 
<dd>If set, the shell does <p><code>dirs -S</code></p> before exiting. <p>If the first word is set to a number, at most that many directory stack entries are saved.</p> </dd> 
<dt><code>savehist</code></dt> 
<dd>If set, the shell does <p><code>history -S</code></p> before exiting. <p>If the first word is set to a number, at most that many lines are saved. (The number should be less than or equal to the number <code>history</code> entries; if it is set to greater than the number of <code>history</code> settings, only <code>history</code> entries will be saved.)</p> <p>If the second word is set to ‘<code>merge</code>’, the history list is merged with the existing history file instead of replacing it (if there is one) and sorted by time stamp and the most recent events are retained.</p> <p>If the second word is set to ‘<code>merge</code>’ and the third word is set to ‘<code>lock</code>’, the history file update will be serialized with other shell sessions that would possibly like to merge history at exactly the same time. (+)</p> </dd> 
<dt><code>sched</code> (+)</dt> 
<dd>The format in which the <code>sched</code> builtin command prints scheduled events; if not given, ‘<code>%h\t%T\t%R\n</code>’ is used. The format sequences are described above under <code>prompt</code>; note the variable meaning of ‘<code>%R</code>’.</dd> 
<dt><code>shell</code></dt> 
<dd>The file in which the shell resides. This is used in forking shells to interpret files which have execute bits set, but which are not executable by the system. (See the description of Builtin and non-builtin command execution.) Initialized to the (system-dependent) home of the shell.</dd> 
<dt><code>shlvl</code> (+)</dt> 
<dd>The number of nested shells. Reset to 1 in login shells. See also <code>loginsh</code>.</dd> 
<dt><code>status</code></dt> 
<dd>The exit status from the last command or backquote expansion, or any command in a pipeline is propagated to <code>status</code>. (This is also the default <a href="/docs/linux/man/1-csh/">csh</a>(1) behavior.) This default does not match what POSIX mandates (to return the status of the last command only). To match the POSIX behavior, you need to unset <code>anyerror</code>. <p>If the <code>anyerror</code> variable is unset, the exit status of a pipeline is determined only from the last command in the pipeline, and the exit status of a backquote expansion is <i>not</i> propagated to <code>status</code>.</p> <p>If a command terminated abnormally, then 0200 is added to the status. Builtin commands which fail return exit status ‘<code>1</code>’, all other builtin commands return status ‘<code>0</code>’.</p> </dd> 
<dt><code>symlinks</code> (+)</dt> 
<dd>Can be set to several different values to control symbolic link (‘symlink’) resolution: <p>If set to ‘<code>chase</code>’, whenever the current directory changes to a directory containing a symbolic link, it is expanded to the real name of the directory to which the link points. This does not work for the user's home directory; this is a bug.</p> <p>If set to ‘<code>ignore</code>’, the shell tries to construct a current directory relative to the current directory before the link was crossed. This means that</p> <p><code>cd</code></p> through a symbolic link and then <p><code>cd ..</code></p> returns one to the original directory. This affects only builtin commands and filename completion. <p>If set to ‘<code>expand</code>’, the shell tries to fix symbolic links by actually expanding arguments which look like path names. This affects any command, not just builtins. Unfortunately, this does not work for hard-to-recognize filenames, such as those embedded in command options. Expansion may be prevented by quoting. While this setting is usually the most convenient, it is sometimes misleading and sometimes confusing when it fails to recognize an argument which should be expanded. A compromise is to use ‘<code>ignore</code>’ and use the editor command <code>normalize-path</code> (bound by default to <code>^X-n</code>) when necessary.</p> <p>Some examples are in order. First, let's set up some play directories:</p> <pre>&gt; cd /tmp
&gt; mkdir from from/src to
&gt; ln -s from/src to/dst</pre> <p>Here's the behavior with <code>symlinks</code> unset,</p> <pre>&gt; cd /tmp/to/dst; echo $cwd
/tmp/to/dst
&gt; cd ..; echo $cwd
/tmp/from</pre> <p>Here's the behavior with <code>symlinks</code> set to ‘<code>chase</code>’,</p> <pre>&gt; cd /tmp/to/dst; echo $cwd
/tmp/from/src
&gt; cd ..; echo $cwd
/tmp/from</pre> <p>Here's the behavior with <code>symlinks</code> set to ‘<code>ignore</code>’,</p> <pre>&gt; cd /tmp/to/dst; echo $cwd
/tmp/to/dst
&gt; cd ..; echo $cwd
/tmp/to</pre> <p>Here's the behavior with <code>symlinks</code> set to ‘<code>expand</code>’.</p> <pre>&gt; cd /tmp/to/dst; echo $cwd
/tmp/to/dst
&gt; cd ..; echo $cwd
/tmp/to
&gt; cd /tmp/to/dst; echo $cwd
/tmp/to/dst
&gt; cd &quot;..&quot;; echo $cwd
/tmp/from
&gt; /bin/echo ..
/tmp/to
&gt; /bin/echo &quot;..&quot;
..</pre> <p>Note that ‘<code>expand</code>’ expansion:</p> <ol> <li>Works just like ‘<code>ignore</code>’ for builtins like <code>cd</code>.</li> <li>Is prevented by quoting.</li> <li>Happens before filenames are passed to non-builtin commands.</li> </ol> </dd> 
<dt><code>tcsh</code> (+)</dt> 
<dd>The version number of the shell in the format ‘<var>R</var>.<var>VV</var>.<var>PP</var>’, where ‘<var>R</var>’ is the major release number, ‘<var>VV</var>’ the current version, and ‘<var>PP</var>’ the patchlevel.</dd> 
<dt><code>term</code></dt> 
<dd>The terminal type. Usually set in ~/.login as described under Startup and shutdown.</dd> 
<dt><code>time</code></dt> 
<dd>If set to a number, then the <code>time</code> builtin executes automatically after each command which takes more than that many CPU seconds. <p>If there is a second word, it is used as a format string for the output of the <code>time</code> builtin.</p> <p>(u) The following sequences may be used in the <code>time</code> format string:</p> <dl> 
<dt><b>Format</b></dt> 
<dd><b>Time information</b></dd> 
<dt><code>%U</code></dt> 
<dd>The time the process spent in user mode in cpu seconds.</dd> 
<dt><code>%S</code></dt> 
<dd>The time the process spent in kernel mode in cpu seconds.</dd> 
<dt><code>%E</code></dt> 
<dd>The elapsed (wall clock) time in seconds.</dd> 
<dt><code>%P</code></dt> 
<dd>The CPU percentage computed as (%U + %S) / %E.</dd> 
<dt><code>%W</code></dt> 
<dd>Number of times the process was swapped.</dd> 
<dt><code>%X</code></dt> 
<dd>The average amount in (shared) text space used in Kbytes.</dd> 
<dt><code>%D</code></dt> 
<dd>The average amount in (unshared) data/stack space used in Kbytes.</dd> 
<dt><code>%K</code></dt> 
<dd>The total space used (%X + %D) in Kbytes.</dd> 
<dt><code>%M</code></dt> 
<dd>The maximum memory the process had in use at any time in Kbytes.</dd> 
<dt><code>%F</code></dt> 
<dd>The number of major page faults (page needed to be brought from disk).</dd> 
<dt><code>%R</code></dt> 
<dd>The number of minor page faults.</dd> 
<dt><code>%I</code></dt> 
<dd>The number of input operations.</dd> 
<dt><code>%O</code></dt> 
<dd>The number of output operations.</dd> 
<dt><code>%r</code></dt> 
<dd>The number of socket messages received.</dd> 
<dt><code>%s</code></dt> 
<dd>The number of socket messages sent.</dd> 
<dt><code>%k</code></dt> 
<dd>The number of signals received.</dd> 
<dt><code>%w</code></dt> 
<dd>The number of voluntary context switches (waits).</dd> 
<dt><code>%c</code></dt> 
<dd>The number of involuntary context switches.</dd> </dl> <p>Only the first four sequences are supported on systems without BSD resource limit functions. The default time format is ‘<code>%Uu %Ss %E %P %X+%Dk %I+%Oio %Fpf+%Ww</code>’ for systems that support resource usage reporting and ‘<code>%Uu %Ss %E %P</code>’ for systems that do not.</p> <p>Under Sequent's DYNIX/ptx, ‘<code>%X</code>’, ‘<code>%D</code>’, ‘<code>%K</code>’, ‘<code>%r</code>’, and ‘<code>%s</code>’ are not available, but the following additional sequences are:</p> <dl> 
<dt><b>Format</b></dt> 
<dd><b>Description</b> <b>Sequent DYNIX/ptx time information</b></dd> 
<dt><code>%Y</code></dt> 
<dd>The number of system calls performed.</dd> 
<dt><code>%Z</code></dt> 
<dd>The number of pages which are zero-filled on demand.</dd> 
<dt><code>%i</code></dt> 
<dd>The number of times a process's resident set size was increased by the kernel.</dd> 
<dt><code>%d</code></dt> 
<dd>The number of times a process's resident set size was decreased by the kernel.</dd> 
<dt><code>%l</code></dt> 
<dd>The number of read system calls performed.</dd> 
<dt><code>%m</code></dt> 
<dd>The number of write system calls performed.</dd> 
<dt><code>%p</code></dt> 
<dd>The number of reads from raw disk devices.</dd> 
<dt><code>%q</code></dt> 
<dd>The number of writes to raw disk devices.</dd> </dl> <p>and the default time format is ‘<code>%Uu %Ss %E %P %I+%Oio %Fpf+%Ww</code>’.</p> <p>Note that the CPU percentage can be higher than 100% on multi-processors.</p> </dd> 
<dt><code>tperiod</code> (+)</dt> 
<dd>The period, in minutes, between executions of the <code>periodic</code> special alias.</dd> 
<dt><code>tty</code> (+)</dt> 
<dd>The name of the tty, or empty if not attached to one.</dd> 
<dt><code>uid</code> (+)</dt> 
<dd>The user's real user ID.</dd> 
<dt><code>user</code></dt> 
<dd>The user's login name.</dd> 
<dt><code>verbose</code></dt> 
<dd>If set, causes the words of each command to be printed, after history substitution (if any). Set by the <code>-v</code> command line option.</dd> 
<dt><code>version</code> (+)</dt> 
<dd>The version ID stamp. It contains the shell's version number (see <code>tcsh</code>), origin, release date, vendor, operating system and machine (see <code>VENDOR</code>, <code>OSTYPE</code>, and <code>MACHTYPE</code>) and a comma-separated list of options which were set at compile time. Options which are set by default in the distribution are noted. <p>Supported <code>version</code> options include:</p> <dl> 
<dt><b>Option</b></dt> 
<dd><b>Description</b></dd> 
<dt><code>8b</code></dt> 
<dd>The shell is eight bit clean; default.</dd> 
<dt><code>7b</code></dt> 
<dd>The shell is not eight bit clean.</dd> 
<dt><code>wide</code></dt> 
<dd>The shell is multi-byte encoding clean (like UTF-8).</dd> 
<dt><code>nls</code></dt> 
<dd>The system's NLS is used; default for systems with NLS.</dd> 
<dt><code>lf</code></dt> 
<dd>Login shells execute /etc/csh.login before instead of after /etc/csh.cshrc and ~/.login before instead of after ~/.tcshrc and ~/.history.</dd> 
<dt><code>dl</code></dt> 
<dd>‘<code>.</code>’ is put last in <code>path</code> for security; default.</dd> 
<dt><code>nd</code></dt> 
<dd>‘<code>.</code>’ is omitted from <code>path</code> for security.</dd> 
<dt><code>vi</code></dt> 
<dd><a href="/docs/linux/man/1-vi/">vi</a>(1)-style editing is the default rather than <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-style.</dd> 
<dt><code>dtr</code></dt> 
<dd>Login shells drop DTR when exiting.</dd> 
<dt><code>bye</code></dt> 
<dd><code>bye</code> is a synonym for <code>logout</code> and <code>log</code> is an alternate name for <code>watchlog</code>.</dd> 
<dt><code>al</code></dt> 
<dd><code>autologout</code> is enabled; default.</dd> 
<dt><code>kan</code></dt> 
<dd>Kanji is used if appropriate according to locale settings, unless the <code>nokanji</code> shell variable is set.</dd> 
<dt><code>sm</code></dt> 
<dd>The system's <a href="/docs/linux/man/3-malloc/">malloc</a>(3) is used.</dd> 
<dt><code>hb</code></dt> 
<dd>The <p><code>#!<var>interpreter arg</var> <code>...</code></code></p> convention is emulated when executing shell scripts.</dd> 
<dt><code>ng</code></dt> 
<dd>The <code>newgrp</code> builtin is available.</dd> 
<dt><code>rh</code></dt> 
<dd>The shell attempts to set the <code>REMOTEHOST</code> environment variable.</dd> 
<dt><code>afs</code></dt> 
<dd>The shell verifies your password with the kerberos server if local authentication fails. The <code>afsuser</code> shell variable or the <code>AFSUSER</code> environment variable override your local username if set.</dd> </dl> <p>An administrator may enter additional strings to indicate differences in the local version.</p> </dd> 
<dt><code>vimode</code> (+)</dt> 
<dd>If unset, various key bindings change behavior to be more <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-style: word boundaries are determined by <code>wordchars</code> versus other characters. <p>If set, various key bindings change behavior to be more <a href="/docs/linux/man/1-vi/">vi</a>(1)-style: word boundaries are determined by <code>wordchars</code> versus whitespace versus other characters; cursor behavior depends upon current vi mode (command, delete, insert, replace).</p> <p>This variable is unset by <code>bindkey</code> <code>-e</code> and set by <code>bindkey</code> <code>-v</code>. <code>vimode</code> may be explicitly set or unset by the user after those <code>bindkey</code> operations if required.</p> </dd> 
<dt><code>visiblebell</code> (+)</dt> 
<dd>If set, a screen flash is used rather than the audible bell. See also <code>nobeep</code>.</dd> 
<dt><code>watch</code> (+)</dt> 
<dd>A list of user/terminal pairs to watch for logins and logouts. If either the user is ‘<code>any</code>’ all terminals are watched for the given user and vice versa. Setting <code>watch</code> to <p><code>(any any)</code></p> watches all users and terminals. For example, <pre>set watch = (george ttyd1 any console $user any)</pre> <p>reports activity of the user ‘<code>george</code>’ on ‘<code>ttyd1</code>’, any user on the console, and oneself (or a trespasser) on any terminal.</p> <p>Logins and logouts are checked every 10 minutes by default, but the first word of <code>watch</code> can be set to a number to check every so many minutes. For example,</p> <pre>set watch = (1 any any)</pre> <p>reports any login/logout once every minute. For the impatient, the <code>log</code> builtin command triggers a <code>watch</code> report at any time. All current logins are reported (as with the <code>log</code> builtin) when <code>watch</code> is first set.</p> <p>The <code>who</code> shell variable controls the format of <code>watch</code> reports.</p> </dd> 
<dt><code>who</code> (+)</dt> 
<dd>The format string for <code>watch</code> messages. The following sequences are replaced by the given information: <dl> 
<dt><b>Format</b></dt> 
<dd><b>Who information</b></dd> 
<dt><code>%n</code></dt> 
<dd>The name of the user who logged in/out.</dd> 
<dt><code>%a</code></dt> 
<dd>The observed action, i.e., ‘logged on’, ‘logged off’, or ‘replaced <var>olduser</var> on’.</dd> 
<dt><code>%l</code></dt> 
<dd>The terminal (tty) on which the user logged in/out.</dd> 
<dt><code>%M</code></dt> 
<dd>The full hostname of the remote host, or ‘local’ if the login/logout was from the local host.</dd> 
<dt><code>%m</code></dt> 
<dd>The hostname of the remote host up to the first ‘.’. The full name is printed if it is an IP address or an X Window System display.</dd> </dl> <p>‘<code>%M</code>’ and ‘<code>%m</code>’ are available on only systems that store the remote hostname in /etc/utmp.</p> <p>If unset,</p> <p><code>%n has %a %l from %m.</code></p> is used, or <p><code>%n has %a %l.</code></p> on systems which don't store the remote hostname.</dd> 
<dt><code>wordchars</code> (+)</dt> 
<dd>A list of non-alphanumeric characters to be considered part of a word by the <code>forward-word</code>, <code>backward-word</code>, etc., editor commands. <p>If unset, the default value is determined based on the state of <code>vimode</code>: if <code>vimode</code> is unset, ‘<code>*?_-.[]~=</code>’ is used as the default; if <code>vimode</code> is set, ‘<code>_</code>’ is used as the default.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>AFSUSER</code> (+)</dt> 
<dd>Equivalent to the <code>afsuser</code> shell variable.</dd> 
<dt><code>CLICOLOR_FORCE</code></dt> 
<dd>Color sequences for <code>ls-F</code> are normally disabled if the output is not directed to a terminal. This can be overridden by setting this variable, which also changes the <code>ls-F</code> invocation of <a href="/docs/linux/man/1-ls/">ls</a>(1) to use <code>--color=always</code> instead of <code>--color=auto</code>. <p>Note that <code>color</code> must be set for this environment variable to be effective; by itself <code>CLICOLOR_FORCE</code> does not enable color <code>ls-F</code>.</p> </dd> 
<dt><code>COMMAND_LINE</code></dt> 
<dd>Set by <code>tcsh</code> to the current command line when invoking programs for the <code>complete</code> <var>list</var> mode ‘<code>`...`</code>’. See <code>complete</code> in Builtin commands.</dd> 
<dt><code>COLUMNS</code></dt> 
<dd>The number of columns in the terminal. See Terminal management (+).</dd> 
<dt><code>DISPLAY</code></dt> 
<dd>Used by X Window System (see X(1)). If set, the shell does not set <code>autologout</code>.</dd> 
<dt><code>EDITOR</code></dt> 
<dd>The pathname to a default editor. Used by the <code>run-fg-editor</code> editor command if the the <code>editors</code> shell variable is unset. See also the <code>VISUAL</code> environment variable.</dd> 
<dt><code>GROUP</code> (+)</dt> 
<dd>Equivalent to the <code>group</code> shell variable.</dd> 
<dt><code>HOME</code></dt> 
<dd>Equivalent to the <code>home</code> shell variable.</dd> 
<dt><code>HOST</code> (+)</dt> 
<dd>Initialized to the name of the machine on which the shell is running, as determined by the <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2) system call.</dd> 
<dt><code>HOSTTYPE</code> (+)</dt> 
<dd>Initialized to the type of machine on which the shell is running, as determined at compile time. This variable is obsolete and will be removed in a future version.</dd> 
<dt><code>HPATH</code> (+)</dt> 
<dd>A ‘<code>:</code>’-separated list of directories in which the <code>run-help</code> editor command looks for command documentation.</dd> 
<dt><code>LANG</code></dt> 
<dd>Gives the preferred character environment. See Native Language System support (+).</dd> 
<dt><code>LC_CTYPE</code></dt> 
<dd>If set, only ctype character handling is changed. See Native Language System support (+).</dd> 
<dt><code>LINES</code></dt> 
<dd>The number of lines in the terminal. See Terminal management (+).</dd> 
<dt><code>LSCOLORS</code></dt> 
<dd>One of two environment variables that may be used to define the per-file colors used by <code>ls-F</code> (along with <code>LS_COLORS</code>). This variable is used by some BSD versions of <a href="/docs/linux/man/1-ls/">ls</a>(1). <p>On <code>tcsh</code> startup, <code>LS_COLORS</code> takes priority over <code>LSCOLORS</code>. If both <code>LSCOLORS</code> or <code>LS_COLORS</code> are <code>setenv</code>, the most recent <code>setenv</code> is used. If <code>LSCOLORS</code> is <code>unsetenv</code> while <code>LS_COLORS</code> is still <code>setenv</code>, then <code>LS_COLORS</code> is parsed again (with any warnings suppressed) to reapply its settings.</p> <p>This variable is a 22 character string containing a concatenation of 11 pairs of the format <var>f</var><var>b</var>, where <var>f</var> is the foreground color and <var>b</var> is the background color. If fewer than 11 pairs are provided, default colors are used for the remaining entries. If more than 11 pairs are provided, the extra values are ignored.</p> <p>The order of the color attribute pairs to the equivalent <code>LS_COLORS</code> variable, the file type, and default color, is as follows:</p> <table> <tr> <td><b>Index</b></td> <td><b>Var</b></td> <td><b>File type. [Default color]</b></td> </tr> <tr> <td>1</td> <td><code>di</code></td> <td>Directory. [Bold blue]</td> </tr> <tr> <td>2</td> <td><code>ln</code></td> <td>Symbolic link. [Bold cyan]</td> </tr> <tr> <td>3</td> <td><code>so</code></td> <td>Socket. [Bold magenta]</td> </tr> <tr> <td>4</td> <td><code>pi</code></td> <td>Named pipe (FIFO). [Yellow (or brown)]</td> </tr> <tr> <td>5</td> <td><code>ex</code></td> <td>Executable file. [Bold green]</td> </tr> <tr> <td>6</td> <td><code>bd</code></td> <td>Block device. [Bold yellow]</td> </tr> <tr> <td>7</td> <td><code>cd</code></td> <td>Character device. [Bold yellow]</td> </tr> <tr> <td>8</td> <td><code>su</code></td> <td>Setuid file. [White on red]</td> </tr> <tr> <td>9</td> <td><code>sg</code></td> <td>Setgid file. [Black on yellow]</td> </tr> <tr> <td>10</td> <td><code>tw</code></td> <td>Sticky and other writable directory. [Black on green]</td> </tr> <tr> <td>11</td> <td><code>ow</code></td> <td>Other writable but not sticky directory. [Blue on green]</td> </tr> </table> <p>The color code designators are as follows:</p>  <dl> 
<dt><b>Code</b></dt> 
<dd><b>Description</b></dd> 
<dt><code>a</code></dt> 
<dd>Black.</dd> 
<dt><code>b</code></dt> 
<dd>Red.</dd> 
<dt><code>c</code></dt> 
<dd>Green.</dd> 
<dt><code>d</code></dt> 
<dd>Yellow (or brown).</dd> 
<dt><code>e</code></dt> 
<dd>Blue.</dd> 
<dt><code>f</code></dt> 
<dd>Magenta.</dd> 
<dt><code>g</code></dt> 
<dd>Cyan.</dd> 
<dt><code>h</code></dt> 
<dd>Light grey.</dd> 
<dt><code>A</code></dt> 
<dd>Bold black, usually shows up as dark grey.</dd> 
<dt><code>B</code></dt> 
<dd>Bold red.</dd> 
<dt><code>C</code></dt> 
<dd>Bold green.</dd> 
<dt><code>D</code></dt> 
<dd>Bold yellow.</dd> 
<dt><code>E</code></dt> 
<dd>Bold blue.</dd> 
<dt><code>F</code></dt> 
<dd>Bold magenta.</dd> 
<dt><code>G</code></dt> 
<dd>Bold cyan.</dd> 
<dt><code>H</code></dt> 
<dd>Bold light grey; looks like bright white.</dd> 
<dt><code>x</code></dt> 
<dd>Default foreground or background.</dd> </dl> <p>Note that the above are standard ANSI colors. The actual display may differ depending on the color capabilities of the terminal in use.</p> <p>The default colors are as per the color variables in <code>LS_COLORS</code>, and are not the same default colors as those used by some BSD versions of <a href="/docs/linux/man/1-ls/">ls</a>(1).</p> </dd> 
<dt><code>LS_COLORS</code></dt> 
<dd>One of two environment variables that may be used to define the per-file colors used by <code>ls-F</code> (along with <code>LSCOLORS</code>). This variable is used by the GNU coreutils version of <a href="/docs/linux/man/1-ls/">ls</a>(1) and may be setup by <a href="/docs/linux/man/1-dircolors/">dircolors</a>(1). <p>On <code>tcsh</code> startup, <code>LS_COLORS</code> takes priority over <code>LSCOLORS</code>. If both <code>LSCOLORS</code> or <code>LS_COLORS</code> are <code>setenv</code>, the most recent <code>setenv</code> is used. If <code>LS_COLORS</code> is <code>unsetenv</code> while <code>LSCOLORS</code> is still <code>setenv</code>, then <code>LSCOLORS</code> is parsed again (with any warnings suppressed) to reapply its settings.</p> <p>The format of this variable is reminiscent of the <a href="/docs/linux/man/5-termcap/">termcap</a>(5) file format; a ‘<code>:</code>’-separated list of expressions of the form <code>&quot;</code><var>xx</var><code>=</code><var>value</var><code>&quot;</code> or <code>&quot;*</code><var>ext</var><code>=</code><var>value</var><code>&quot;</code>.</p> <p>The first form <code>&quot;</code><var>xx</var><code>=</code><var>value</var><code>&quot;</code>, where <code>&quot;</code><var>xx</var><code>&quot;</code> is a two-character variable name, supports the following variables, their associated default ISO 6429 color code or escape sequences, and file type:</p> <table> <tr> <td><b>Var</b></td> <td><b>Default</b></td> <td><b>File type. [Default color]</b></td> </tr> <tr> <td><code>no</code></td> <td><code>0</code></td> <td>Normal (non-filename) text.</td> </tr> <tr> <td><code>fi</code></td> <td><code>0</code></td> <td>Regular file.</td> </tr> <tr> <td><code>di</code></td> <td><code>01;34</code></td> <td>Directory. [Bold blue]</td> </tr> <tr> <td><code>ln</code></td> <td><code>01;36</code></td> <td>Symbolic link. [Bold cyan]</td> </tr> <tr> <td><code>pi</code></td> <td><code>33</code></td> <td>Named pipe (FIFO). [Yellow (or brown)]</td> </tr> <tr> <td><code>so</code></td> <td><code>01;35</code></td> <td>Socket. [Bold magenta]</td> </tr> <tr> <td><code>do</code></td> <td><code>01;35</code></td> <td>Door. [Bold magenta]</td> </tr> <tr> <td><code>bd</code></td> <td><code>01;33</code></td> <td>Block device. [Bold yellow]</td> </tr> <tr> <td><code>cd</code></td> <td><code>01;33</code></td> <td>Character device. [Bold yellow]</td> </tr> <tr> <td><code>ex</code></td> <td><code>01;32</code></td> <td>Executable file. [Bold green]</td> </tr> <tr> <td><code>mi</code></td> <td>(none)</td> <td>Missing file (orphaned symbolic link target). Defaults to <code>fi</code>.</td> </tr> <tr> <td><code>or</code></td> <td>(none)</td> <td>Orphaned (broken) symbolic link. Defaults to <code>ln</code>.</td> </tr> <tr> <td><code>lc</code></td> <td><code>^[[</code></td> <td>Left code.</td> </tr> <tr> <td><code>rc</code></td> <td><code>m</code></td> <td>Right code.</td> </tr> <tr> <td><code>ec</code></td> <td>(none)</td> <td>End code. Replaces <code>lc</code>+<code>no</code>+<code>rc</code>.</td> </tr> <tr> <td><code>su</code></td> <td><code>37;41</code></td> <td>Setuid file. [White on red]</td> </tr> <tr> <td><code>sg</code></td> <td><code>30;43</code></td> <td>Setgid file. [Black on yellow]</td> </tr> <tr> <td><code>tw</code></td> <td><code>30;42</code></td> <td>Sticky and other writable directory. [Black on green]</td> </tr> <tr> <td><code>ow</code></td> <td><code>34;42</code></td> <td>Other writable but not sticky directory. [Blue on green]</td> </tr> <tr> <td><code>st</code></td> <td><code>37;44</code></td> <td>Sticky but not other writable directory. [White on blue]</td> </tr> <tr> <td><code>mh</code></td> <td>(none)</td> <td>File with multiple hard links.</td> </tr> </table> <p>You need to include only the variables you want to change from the default.</p> <p>The second form <code>&quot;*</code><var>ext</var><code>=</code><var>value</var><code>&quot;</code> colorizes file names based on extension. For example, using ISO 6429 codes, to color all C-language source files blue you would specify <code>&quot;*.c=34&quot;</code>. This would color all files ending in ‘<code>.c</code>’ in blue foreground (34) color.</p> <p>Control characters can be written either in C-style-escaped notation, or in stty-like ^-notation. The C-style notation adds ‘<code>^[</code>’ for Escape, ‘<code>_</code>’ for a normal space character, and ‘<code>?</code>’ for Delete. In addition, the ‘<code>^[</code>’ escape character can be used to override the default interpretation of ‘<code>^[</code>’, ‘<code>^</code>’, ‘<code>:</code>’, and ‘<code>=</code>’.</p> <p>Each filename will be output to the terminal as</p> <p><code>lc <var>color-code</var> <code>rc</code> <var>filename</var> <code>ec</code></code></p> <p>If the ‘<code>ec</code>’ code is undefined, the sequence</p> <p><code>lc no rc</code></p> will be used instead. This is generally more convenient to use, but less general. <p>The left code (‘<code>lc</code>’), right code (‘<code>rc</code>’), and end codes (‘<code>ec</code>’) are provided so you don't have to type common parts over and over again and to support weird terminals; you will generally not need to change them at all unless your terminal does not use ISO 6429 color codes but a different system.</p> <p>If your terminal uses ISO 6429 color codes, you can compose the type codes (i.e., all except the ‘<code>lc</code>’, ‘<code>rc</code>’, and ‘<code>ec</code>’ codes) from numerical ISO 6429 color codes separated by ‘<code>;</code>’. For example, ‘<code>01;32</code>’ is bright green foreground with default background.</p> <p>The most common ISO 6429 color codes are:</p>  <dl> 
<dt><b>Color</b></dt> 
<dd><b>Description</b>  </dd> 
<dt><code>0</code></dt> 
<dd>To restore default color.</dd> 
<dt><code>1</code></dt> 
<dd>Bold / brighter colors.</dd> 
<dt><code>4</code></dt> 
<dd>Underlined text.</dd> 
<dt><code>5</code></dt> 
<dd>Flashing text.</dd> 
<dt><code>30</code></dt> 
<dd>Black foreground.</dd> 
<dt><code>31</code></dt> 
<dd>Red foreground.</dd> 
<dt><code>32</code></dt> 
<dd>Green foreground.</dd> 
<dt><code>33</code></dt> 
<dd>Yellow (or brown) foreground.</dd> 
<dt><code>34</code></dt> 
<dd>Blue foreground.</dd> 
<dt><code>35</code></dt> 
<dd>Magenta foreground.</dd> 
<dt><code>36</code></dt> 
<dd>Cyan foreground.</dd> 
<dt><code>37</code></dt> 
<dd>White (or gray) foreground.</dd> 
<dt><code>40</code></dt> 
<dd>Black background.</dd> 
<dt><code>41</code></dt> 
<dd>Red background.</dd> 
<dt><code>42</code></dt> 
<dd>Green background.</dd> 
<dt><code>43</code></dt> 
<dd>Yellow (or brown) background.</dd> 
<dt><code>44</code></dt> 
<dd>Blue background.</dd> 
<dt><code>45</code></dt> 
<dd>Magenta background.</dd> 
<dt><code>46</code></dt> 
<dd>Cyan background.</dd> 
<dt><code>47</code></dt> 
<dd>White (or gray) background.</dd> </dl> <p>Not all ISO 6429 color codes will work on all systems or display devices.</p> <p>A few terminal programs do not recognize the default end code properly. If all text gets colorized after you do a directory listing, try changing the ‘<code>no</code>’ and ‘<code>fi</code>’ codes from 0 to the numerical codes for your standard foreground and background colors.</p> <p>For symbolic links the ‘<code>ln</code>’ keyword can be set to ‘<code>target</code>’, which makes the file color the same as the color of the link target.</p> </dd> 
<dt><code>MACHTYPE</code> (+)</dt> 
<dd>The machine type (microprocessor class or machine model), as determined at compile time.</dd> 
<dt><code>NOREBIND</code> (+)</dt> 
<dd>If set, printable characters are not rebound to <code>self-insert-command</code>. See Native Language System support (+).</dd> 
<dt><code>OSTYPE</code> (+)</dt> 
<dd>The operating system, as determined at compile time.</dd> 
<dt><code>PATH</code></dt> 
<dd>A ‘<code>:</code>’-separated list of directories in which to look for executables. Equivalent to the <code>path</code> shell variable, but in a different format.</dd> 
<dt><code>PWD</code> (+)</dt> 
<dd>Equivalent to the <code>cwd</code> shell variable, but not synchronized to it; updated only after an actual directory change.</dd> 
<dt><code>REMOTEHOST</code> (+)</dt> 
<dd>The host from which the user has logged in remotely, if this is the case and the shell is able to determine it. Set only if the shell was so compiled; see the <code>version</code> shell variable.</dd> 
<dt><code>SHLVL</code> (+)</dt> 
<dd>Equivalent to the <code>shlvl</code> shell variable.</dd> 
<dt><code>SYSTYPE</code> (+)</dt> 
<dd>The current system type. (Domain/OS only)</dd> 
<dt><code>TERM</code></dt> 
<dd>Equivalent to the <code>term</code> shell variable.</dd> 
<dt><code>TERMCAP</code></dt> 
<dd>The terminal capability string. See Terminal management (+).</dd> 
<dt><code>USER</code></dt> 
<dd>Equivalent to the <code>user</code> shell variable.</dd> 
<dt><code>VENDOR</code> (+)</dt> 
<dd>The vendor, as determined at compile time.</dd> 
<dt><code>VISUAL</code></dt> 
<dd>The pathname to a default full-screen editor. Used by the <code>run-fg-editor</code> editor command if the the <code>editors</code> shell variable is unset. See also the <code>EDITOR</code> environment variable.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/csh.cshrc</dt> 
<dd>Read first by every shell. <p>ConvexOS, Stellix and Intel use /etc/cshrc.</p> <p>NeXTs use /etc/cshrc.std.</p> <p>A/UX, AMIX, Cray and IRIX have no equivalent in <a href="/docs/linux/man/1-csh/">csh</a>(1), but read this file in <code>tcsh</code> anyway.</p> <p>Solaris 2.x does not have it either, but <code>tcsh</code> reads /etc/.cshrc.</p> <p>(+)</p> </dd> 
<dt>/etc/csh.login</dt> 
<dd>Read by login shells after /etc/csh.cshrc. <p>ConvexOS, Stellix and Intel use /etc/login.</p> <p>NeXTs use /etc/login.std.</p> <p>Solaris 2.x uses /etc/.login.</p> <p>A/UX, AMIX, Cray and IRIX use /etc/cshrc.</p> </dd> 
<dt>~/.tcshrc (+)</dt> 
<dd>Read by every shell after /etc/csh.cshrc or its equivalent.</dd> 
<dt>~/.cshrc</dt> 
<dd>Read by every shell, if ~/.tcshrc doesn't exist, after /etc/csh.cshrc or its equivalent. <p>This manual uses ‘~/.tcshrc’ to mean “~/.tcshrc or, if ~/.tcshrc is not found, ~/.cshrc”.</p> </dd> 
<dt>~/.history</dt> 
<dd>Read by login shells after ~/.tcshrc if <code>savehist</code> is set, but see also <code>histfile</code>.</dd> 
<dt>~/.login</dt> 
<dd>Read by login shells after ~/.tcshrc or ~/.history. <p>The shell may be compiled to read ~/.login before instead of after ~/.tcshrc and ~/.history; see the <code>version</code> shell variable.</p> </dd> 
<dt>~/.cshdirs (+)</dt> 
<dd>Read by login shells after ~/.login if <code>savedirs</code> is set, but see also <code>dirsfile</code>.</dd> 
<dt>/etc/csh.logout</dt> 
<dd>Read by login shells at logout. <p>ConvexOS, Stellix and Intel use /etc/logout. NeXTs use /etc/logout.std.</p> <p>A/UX, AMIX, Cray and IRIX have no equivalent in <a href="/docs/linux/man/1-csh/">csh</a>(1), but read this file in <code>tcsh</code> anyway.</p> <p>Solaris 2.x does not have it either, but <code>tcsh</code> reads /etc/.logout. (+)</p> </dd> 
<dt>~/.logout</dt> 
<dd>Read by login shells at logout after /etc/csh.logout or its equivalent.</dd> 
<dt>/bin/sh</dt> 
<dd>Used to interpret shell scripts not starting with a ‘<code>#</code>’.</dd> 
<dt>/tmp/sh*</dt> 
<dd>Temporary file for ‘<code>&lt;&lt;</code>’.</dd> 
<dt>/etc/passwd</dt> 
<dd>Source of home directories for ‘~name’ substitutions.</dd>
</dl>
<p>The order in which startup files are read may differ if the shell was so compiled; see Startup and shutdown and the <code>version</code> shell variable.</p> <h2>NEW FEATURES (+)</h2>
<p>This manual describes <code>tcsh</code> as a single entity, but experienced <a href="/docs/linux/man/1-csh/">csh</a>(1) users will want to pay special attention to <code>tcsh</code>'s new features.</p>
<p>A command-line editor, which supports <a href="/docs/linux/man/1-emacs/">emacs</a>(1)-style or <a href="/docs/linux/man/1-vi/">vi</a>(1)-style key bindings. See The command-line editor (+) and Editor commands (+).</p>
<p>Programmable, interactive word completion and listing. See Completion and listing (+) and the <code>complete</code> and <code>uncomplete</code> builtin commands.</p>
<p>Spelling correction (+) of filenames, commands and variables.</p>
<p>Editor commands (+) which perform other useful functions in the middle of typed commands, including documentation lookup (<code>run-help</code>), quick editor restarting (<code>run-fg-editor</code>), and command resolution (<code>which-command</code>).</p>
<p>An enhanced history mechanism. Events in the history list are time-stamped. See also the <code>history</code> command and its associated shell variables, the previously undocumented ‘<code>#</code>’ event specifier and new modifiers under History substitution, the <code>down-history</code>, <code>expand-history</code>, <code>history-search-backward</code>, <code>history-search-forward</code>, <code>i-search-back</code>, <code>i-search-fwd</code>, <code>toggle-literal-history</code>, <code>vi-search-back</code>, <code>vi-search-fwd</code>, and <code>up-history</code> editor commands and the <code>histlit</code> shell variable.</p>
<p>Enhanced directory parsing and directory stack handling. See the <code>cd</code>, <code>pushd</code>, <code>popd</code>, and <code>dirs</code> commands and their associated shell variables, the description of Directory stack substitution (+), the <code>dirstack</code>, <code>owd</code>, and <code>symlinks</code> shell variables and the <code>normalize-command</code> and <code>normalize-path</code> editor commands.</p>
<p>Negation in glob-patterns. See Filename substitution.</p>
<p>New File inquiry operators and a <code>filetest</code> builtin which uses them.</p>
<p>A variety of Automatic, periodic and timed events (+) including scheduled events, special aliases, automatic logout and terminal locking, command timing and watching for logins and logouts.</p>
<p>Support for the Native Language System (see Native Language System support (+)), OS variant features (see OS variant support (+) and the <code>echo_style</code> shell variable) and system-dependent file locations (see FILES).</p>
<p>Extensive terminal-management capabilities. See Terminal management (+).</p>
<p>New builtin commands including <code>builtins</code>, <code>hup</code>, <code>ls-F</code>, <code>newgrp</code>, <code>printenv</code>, <code>which</code>, and <code>where</code>.</p>
<p>New variables that make useful information easily available to the shell. See the <code>gid</code>, <code>loginsh</code>, <code>oid</code>, <code>shlvl</code>, <code>tcsh</code>, <code>tty</code>, <code>uid</code>, and <code>version</code> shell variables and the <code>HOST</code>, <code>REMOTEHOST</code>, <code>VENDOR</code>, <code>OSTYPE</code>, and <code>MACHTYPE</code> environment variables.</p>
<p>A new syntax for including useful information in the prompt string (see <code>prompt</code>), and special prompts for loops and spelling correction (see <code>prompt2</code> and <code>prompt3</code>).</p>
<p>Read-only variables. See Variable substitution.</p> <h2>THE T IN TCSH</h2>
<p>In 1964, DEC produced the PDP-6. The PDP-10 was a later re-implementation. It was re-christened the DECsystem-10 in 1970 or so when DEC brought out the second model, the KI10.</p>
<p>TENEX was created at Bolt, Beranek &amp; Newman (a Cambridge, Massachusetts think tank) in 1972 as an experiment in demand-paged virtual memory operating systems. They built a new pager for the DEC PDP-10 and created the OS to go with it. It was extremely successful in academia.</p>
<p>In 1975, DEC brought out a new model of the PDP-10, the KL10; they intended to have only a version of TENEX, which they had licensed from BBN, for the new box. They called their version TOPS-20 (their capitalization is trademarked). A lot of TOPS-10 users (`The OPerating System for PDP-10') objected; thus DEC found themselves supporting two incompatible systems on the same hardware--but then there were 6 on the PDP-11!</p>
<p>TENEX, and TOPS-20 to version 3, had command completion via a user-code-level subroutine library called ULTCMD. With version 3, DEC moved all that capability and more into the monitor (`kernel' for you Unix types), accessed by the COMND% JSYS (`Jump to SYStem' instruction, the supervisor call mechanism [are my IBM roots also showing?]).</p>
<p>The creator of tcsh was impressed by this feature and several others of TENEX and TOPS-20, and created a version of csh which mimicked them.</p> <h2>LIMITATIONS</h2>
<p>The system limits argument lists to ARG_MAX characters.</p>
<p>The number of arguments to a command which involves filename expansion is limited to 1/6th the number of characters allowed in an argument list.</p>
<p>Command substitutions may substitute no more characters than are allowed in an argument list.</p>
<p>To detect looping, the shell restricts the number of <code>alias</code> substitutions on a single line to 20.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-csh/">csh</a>(1), <a href="/docs/linux/man/1-dircolors/">dircolors</a>(1), <a href="/docs/linux/man/1-emacs/">emacs</a>(1), <a href="/docs/linux/man/1-ls/">ls</a>(1), <a href="/docs/linux/man/1-newgrp/">newgrp</a>(1), setpath(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-stty/">stty</a>(1), <a href="/docs/linux/man/1-su/">su</a>(1), <a href="/docs/linux/man/1-tset/">tset</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1), x(1), <a href="/docs/linux/man/2-access/">access</a>(2), <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-killpg/">killpg</a>(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2), sigvec(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-umask/">umask</a>(2), <a href="/docs/linux/man/2-vfork/">vfork</a>(2), <a href="/docs/linux/man/2-wait/">wait</a>(2), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3), <a href="/docs/linux/man/4-tty/">tty</a>(4), a.out(5), <a href="/docs/linux/man/5-termcap/">termcap</a>(5), <a href="/docs/linux/man/7-environ/">environ</a>(7), <a href="/docs/linux/man/7-termio/">termio</a>(7), <i>Introduction to the C Shell</i></p> <h2>VERSION</h2>
<p>This manual documents tcsh 6.24.13 (Astron) 2024-06-12.</p> <h2>AUTHORS</h2>
<dl> 
<dt>William Joy.</dt> 
<dd>Original author of <a href="/docs/linux/man/1-csh/">csh</a>(1).</dd> 
<dt>J.E. Kulp,</dt> 
<dd>IIASA, Laxenburg, Austria. <br/> Job control and directory stack features.</dd> 
<dt>Ken Greer,</dt> 
<dd>HP Labs, 1981. <br/> File name completion.</dd> 
<dt>Mike Ellis,</dt> 
<dd>Fairchild, 1983. <br/> Command name recognition/completion.</dd> 
<dt>Paul Placeway,</dt> 
<dd>Ohio State CIS Dept., 1983-1993. <br/> Command line editor, prompt routines, new glob syntax and numerous fixes and speedups.</dd> 
<dt>Karl Kleinpaste,</dt> 
<dd>CCI, 1983-4. <br/> Special aliases, directory stack extraction stuff, login/logout watch, scheduled events, and the idea of the new prompt format.</dd> 
<dt>Rayan Zachariassen,</dt> 
<dd>University of Toronto, 1984. <br/> <code>ls-F</code> and <code>which</code> builtins and numerous bug fixes, modifications and speedups.</dd> 
<dt>Chris Kingsley,</dt> 
<dd>Caltech. <br/> Fast storage allocator routines.</dd> 
<dt>Chris Grevstad,</dt> 
<dd>TRW, 1987. <br/> Incorporated 4.3BSD <a href="/docs/linux/man/1-csh/">csh</a>(1) into <code>tcsh</code>.</dd> 
<dt>Christos S. Zoulas,</dt> 
<dd>Cornell U. EE Dept., 1987-94. <br/> Ports to HPUX, SVR2 and SVR3, a SysV version of getwd.c, SHORT_STRINGS support and a new version of sh.glob.c.</dd> 
<dt>James J Dempsey,</dt> 
<dd>BBN, and Paul Placeway, OSU, 1988. <br/> A/UX port.</dd> 
<dt>Daniel Long,</dt> 
<dd>NNSC, 1988. <br/> <code>wordchars</code>.</dd> 
<dt>Patrick Wolfe,</dt> 
<dd>Kuck and Associates, Inc., 1988. <br/> <code>vi</code> mode cleanup.</dd> 
<dt>David C Lawrence,</dt> 
<dd>Rensselaer Polytechnic Institute, 1989. <br/> <code>autolist</code> and ambiguous completion listing.</dd> 
<dt>Alec Wolman,</dt> 
<dd>DEC, 1989. <br/> Newlines in the prompt.</dd> 
<dt>Matt Landau,</dt> 
<dd>BBN, 1989. <br/> ~/.tcshrc.</dd> 
<dt>Ray Moody,</dt> 
<dd>Purdue Physics, 1989. <br/> Magic space bar history expansion.</dd> 
<dt>Mordechai ????,</dt> 
<dd>Intel, 1989. <br/> <code>printprompt</code>() fixes and additions.</dd> 
<dt>Kazuhiro Honda,</dt> 
<dd>Dept. of Computer Science, Keio University, 1989. <br/> Automatic spelling correction and <code>prompt3</code>.</dd> 
<dt>Per Hedeland,</dt> 
<dd>Ellemtel, Sweden, 1990-. <br/> Various bugfixes, improvements and manual updates.</dd> 
<dt>Hans J. Albertsson,</dt> 
<dd>Sun Sweden. <br/> <code>ampm</code>, <code>settc</code>, and <code>telltc</code>.</dd> 
<dt>Michael Bloom.</dt> 
<dd>Interrupt handling fixes.</dd> 
<dt>Michael Fine,</dt> 
<dd>Digital Equipment Corp. <br/> Extended key support.</dd> 
<dt>Eric Schnoebelen,</dt> 
<dd>Convex, 1990. <br/> Convex support, lots of <a href="/docs/linux/man/1-csh/">csh</a>(1) bug fixes, save and restore of directory stack.</dd> 
<dt>Ron Flax,</dt> 
<dd>Apple, 1990. <br/> A/UX 2.0 (re)port.</dd> 
<dt>Dan Oscarsson,</dt> 
<dd>LTH Sweden, 1990. <br/> NLS support and simulated NLS support for non NLS sites, fixes.</dd> 
<dt>Johan Widen,</dt> 
<dd>SICS Sweden, 1990. <br/> <code>shlvl</code>, Mach support, <code>correct-line</code>, 8-bit printing.</dd> 
<dt>Matt Day,</dt> 
<dd>Sanyo Icon, 1990. <br/> POSIX termio support, SysV limit fixes.</dd> 
<dt>Jaap Vermeulen,</dt> 
<dd>Sequent, 1990-91. <br/> Vi mode fixes, expand-line, window change fixes, Symmetry port.</dd> 
<dt>Martin Boyer,</dt> 
<dd>Institut de recherche d'Hydro-Quebec, 1991. <br/> <code>autolist</code> beeping options, modified the history search to search for the whole string from the beginning of the line to the cursor.</dd> 
<dt>Scott Krotz,</dt> 
<dd>Motorola, 1991. <br/> Minix port.</dd> 
<dt>David Dawes,</dt> 
<dd>Sydney U. Australia, Physics Dept., 1991. <br/> SVR4 job control fixes.</dd> 
<dt>Kimmo Suominen,</dt> 
<dd>1991-. <br/> Various portability and other fixes. Added ‘<code>$''</code>’ (dollar-single-quotes).</dd> 
<dt>Jose Sousa,</dt> 
<dd>Interactive Systems Corp., 1991. <br/> Extended <code>vi</code> fixes and <code>vi</code> delete command.</dd> 
<dt>Marc Horowitz,</dt> 
<dd>MIT, 1991. <br/> ANSIfication fixes, new exec hashing code, imake fixes, <code>where</code>.</dd> 
<dt>Luke Mewburn,</dt> 
<dd>1991-. <br/> Enhanced directory printing in <code>prompt</code>. Added <code>ellipsis</code> and <code>rprompt</code>. <code>vimode</code> improvements. Manual page improvements.</dd> 
<dt>Bruce Sterling Woodcock,</dt> 
<dd>sterling@netcom.com, 1991-1995. <br/> ETA and Pyramid port, Makefile and lint fixes, <code>ignoreeof=</code><var>n</var> addition, and various other portability changes and bug fixes.</dd> 
<dt>Jeff Fink,</dt> 
<dd>1992. <br/> <code>complete-word-fwd</code> and <code>complete-word-back</code>.</dd> 
<dt>Harry C. Pulley,</dt> 
<dd>1992. <br/> Coherent port.</dd> 
<dt>Andy Phillips,</dt> 
<dd>Mullard Space Science Lab U.K., 1992. <br/> VMS-POSIX port.</dd> 
<dt>Beto Appleton,</dt> 
<dd>IBM Corp., 1992. <br/> Walking process group fixes, <a href="/docs/linux/man/1-csh/">csh</a>(1) bug fixes, POSIX file tests, POSIX SIGHUP.</dd> 
<dt>Scott Bolte,</dt> 
<dd>Cray Computer Corp., 1992. <br/> CSOS port.</dd> 
<dt>Kaveh R. Ghazi,</dt> 
<dd>Rutgers University, 1992. <br/> Tek, m88k, Titan and Masscomp ports and fixes. Added autoconf support.</dd> 
<dt>Mark Linderman,</dt> 
<dd>Cornell University, 1992. <br/> OS/2 port.</dd> 
<dt>Mika Liljeberg,</dt> 
<dd>liljeber@kruuna.Helsinki.FI, 1992. <br/> Linux port.</dd> 
<dt>Tim P. Starrin,</dt> 
<dd>NASA Langley Research Center Operations, 1993. <br/> Read-only variables.</dd> 
<dt>Dave Schweisguth,</dt> 
<dd>Yale University, 1993-4. <br/> New man page and tcsh.man2html.</dd> 
<dt>Larry Schwimmer,</dt> 
<dd>Stanford University, 1993. <br/> AFS and HESIOD patches.</dd> 
<dt>Edward Hutchins,</dt> 
<dd>Silicon Graphics Inc., 1996. <br/> Added implicit cd.</dd> 
<dt>Martin Kraemer,</dt> 
<dd>1997. <br/> Ported to Siemens Nixdorf EBCDIC machine.</dd> 
<dt>Amol Deshpande,</dt> 
<dd>Microsoft, 1997. <br/> Ported to WIN32 (Windows/95 and Windows/NT); wrote all the missing library and message catalog code to interface to Windows.</dd> 
<dt>Taga Nayuta,</dt> 
<dd>1998. <br/> Color ls additions.</dd>
</dl> <h2>THANKS TO</h2>
<p>Bryan Dunlap, Clayton Elwell, Karl Kleinpaste, Bob Manson, Steve Romig, Diana Smetters, Bob Sutterfield, Mark Verber, Elizabeth Zwicky and all the other people at Ohio State for suggestions and encouragement</p>
<p>All the people on the net, for putting up with, reporting bugs in, and suggesting new additions to each and every version</p>
<p>Richard M. Alderson III, for writing the T in tcsh section</p> <h2>BUGS</h2>
<p>When a suspended command is restarted, the shell prints the directory it started in if this is different from the current directory. This can be misleading (i.e., wrong) as the job may have changed directories internally.</p>
<p>Shell builtin functions are not stoppable/restartable. Command sequences of the form</p>
<p><code>a ; b ; c</code></p><p>are also not handled gracefully when stopping is attempted. If you suspend ‘<code>b</code>’, the shell will then immediately execute ‘<code>c</code>’. This is especially noticeable if this expansion results from an <code>alias</code>. It suffices to place the sequence of commands in ‘<code>()</code>’'s to force it to a subshell, i.e.,</p><p><code>( a ; b ; c )</code></p>
<p>Control over tty output after processes are started is primitive; perhaps this will inspire someone to work on a good virtual terminal interface. In a virtual terminal interface much more interesting things could be done with output control.</p>
<p>Alias substitution is most often used to clumsily simulate shell procedures; shell procedures should be provided rather than aliases.</p>
<p>Control structures should be parsed rather than being recognized as built-in commands. This would allow control commands to be placed anywhere, to be combined with ‘<code>|</code>’, and to be used with ‘<code>&amp;</code>’ and ‘<code>;</code>’ metasyntax.</p>
<p><code>foreach</code> doesn't ignore here documents when looking for its <code>end</code>.</p>
<p>It should be possible to use the ‘<code>:</code>’ modifiers on the output of command substitutions.</p>
<p>The screen update for lines longer than the screen width is very poor if the terminal cannot move the cursor up (i.e., terminal type ‘<code>dumb</code>’).</p>
<p><code>HPATH</code> and <code>NOREBIND</code> don't need to be environment variables.</p>
<p>Glob-patterns which do not use ‘<code>?</code>’, ‘<code>*</code>’, or ‘<code>[]</code>’, or which use ‘<code>{}</code>’ or ‘<code>~</code>’ are not negated correctly.</p>
<p>The single-command form of <code>if</code> does output redirection even if the expression is false and the command is not executed.</p>
<p><code>ls-F</code> includes file identification characters when sorting filenames and does not handle control characters in filenames well. It cannot be interrupted.</p>
<p>Command substitution supports multiple commands and conditions, but not cycles or backward <code>goto</code>s.</p>
<p>Report bugs at <a href="https://bugs.astron.com/">https://bugs.astron.com/</a> preferably with fixes. If you want to help maintain and test tcsh, add yourself to the mailing list in <a href="https://mailman.astron.com/mailman/listinfo/tcsh">https://mailman.astron.com/mailman/listinfo/tcsh</a></p>
