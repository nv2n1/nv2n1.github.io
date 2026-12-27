---
title: "mksh-static(1)"
name: "mksh-static"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mksh-static/"
description: "mksh, sh – MirBSD Korn shell"
---

<p><code>mksh</code>, <code>sh</code> – MirBSD Korn shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mksh</code></td> <td>[<code>-+abCefhiklmnprUuvXx</code>] [<code>-+o</code> <var>option</var>] [<code>-T</code> [<var>!</var>]<var>tty</var>|<var>-</var>] [<var>file</var> [<var>arg1 ...</var>]]</td> </tr>
</table><table> <tr> <td><code>mksh</code></td> <td>[<code>-+abCefhiklmnprUuvXx</code>] [<code>-+o</code> <var>option</var>] [<code>-T</code> [<var>!</var>]<var>tty</var>|<var>-</var>] <code>-c</code> <var>cmd</var> [<var>arg0 ...</var>]</td> </tr>
</table><table> <tr> <td><code>mksh</code></td> <td>[<code>-+abCefhiklmnprUuvXx</code>] [<code>-+o</code> <var>option</var>] [<code>-T</code> [<var>!</var>]<var>tty</var>|<var>-</var>] <code>-s</code> [<var>arg1 ...</var>]</td> </tr>
</table><table> <tr> <td><code>builtin-name</code></td> <td>[<var>argument ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mksh</code> is a command interpreter intended for both interactive and shell script use. Its command language is a superset of both sh(C) and POSIX shell language and largely compatible to the original Korn shell. At times, this manual page may give scripting advice; while it sometimes does take portable shell scripting or various standards into account all information is first and foremost presented with <code>mksh</code> in mind and should be taken as such.</p> <h3>I use Android, OS/2, etc. so what...?</h3>
<p>Please refer to: http://www.mirbsd.org/mksh-faq.htm#sowhatismksh</p> <h3>Invocation</h3>
<p>Most builtins can be called directly, for example if a link or <a href="/docs/linux/man/7-symlink/">symlink</a>(7) points to <code>mksh</code>, or if <var>argv[0]</var> is set correspondingly; this does not make sense for, or works properly with, all built-in utilities though. Debug builds can also be invoked as <code>--unparse</code> to display the parse tree of each command before running it.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd><code>mksh</code> will execute the command(s) contained in <var>cmd</var>, setting <code>$0</code> to <var>arg0</var> (if present), <code>$1</code> to the next argument, etc. If compiled with <code>-DMKSH_MIDNIGHTBSD01ASH_COMPAT</code> and in <code>-o</code> <code>sh</code> mode, a “<code>--</code>” argument directly following <var>cmd</var> is ignored for compatibility with the legacy FreeBSD <code>sh</code>; this is deprecated and may go away in the future.</dd> 
<dt><code>-i</code></dt> 
<dd>Interactive shell. A shell that reads commands from standard input is “interactive” if this option is used or if both standard input and standard error are attached to a <a href="/docs/linux/man/4-tty/">tty</a>(4). An interactive shell has job control enabled, ignores the <code>SIGINT</code>, <code>SIGQUIT</code> and <code>SIGTERM</code> signals, and prints prompts before reading input (see the <code>PS1</code> and <code>PS2</code> parameters). It also processes the <code>ENV</code> parameter or the mkshrc file (see below). For non-interactive shells, the <code>trackall</code> option is on by default (see the <code>set</code> command below).</dd> 
<dt><code>-l</code></dt> 
<dd>Login shell. If the name the shell is called as (i.e. <var>argv[0]</var>) or its basename begins with a dash (hyphen-minus) ‘<code>-</code>’ or if this option is given, the shell is a “login shell”; see Startup files below.</dd> 
<dt><code>-p</code></dt> 
<dd>Privileged shell. A shell is “privileged” if the real user ID from <a href="/docs/linux/man/2-getuid/">getuid</a>(2) or group ID from <a href="/docs/linux/man/2-getgid/">getgid</a>(2) does not match the effective user ID or group ID. Clearing the privileged option causes the shell to set its effective user ID and group ID to its initial real user ID and group ID, respectively. For further implications, see <code>set</code> <code>-p</code> and Startup files. If the shell is privileged and this flag is not set explicitly on invocation, nor during processing the startup files, the “privileged” flag is cleared automatically afterwards.</dd> 
<dt><code>-r</code></dt> 
<dd>Restricted shell. A shell is “restricted” if the basename the shell is called with, after dash removal, begins with ‘<code>r</code>’ or if this option is used. The following restrictions come into effect after the shell processes any profile and <code>ENV</code> files:  <ul> <li>Command names cannot be specified with pathnames, either absolute or relative; the <code>-p</code> flag of the <code>command</code> built-in utility is not usable. The <code>ENV</code>, <code>PATH</code> and <code>SHELL</code> parameters cannot be changed.</li> <li>The current location is fixed: the <code>cd</code> builtin is disabled.</li> <li>Redirections that create files, i.e. “<code>&gt;</code>”, “<code>&gt;|</code>”, “<code>&gt;&gt;</code>” and “<code>&lt;&gt;</code>”, cannot be used, and the <code>HISTFILE</code> parameter cannot be changed.</li> </ul> </dd> 
<dt><code>-s</code></dt> 
<dd><code>mksh</code> will read and execute commands from standard input; all non-option arguments are assigned to the positional parameters.</dd> 
<dt><code>-T</code> <var>-</var></dt> 
<dd>Detach from the controlling terminal, return immediately (daemonise).</dd> 
<dt><code>-T</code> [<var>!</var>]<var>name</var></dt> 
<dd>Spawn <code>mksh</code> on the <a href="/docs/linux/man/4-tty/">tty</a>(4) device given. The paths <var>name</var>, <code>/dev/ttyC</code><var>name</var> and <code>/dev/tty</code><var>name</var> are attempted in order. If <var>name</var> is prefixed with an exclamation mark (‘<code>!</code>’), wait for the spawned shell to return, report its exit status or terminating signal visually. Exit 0 if spawned.</dd>
</dl>
<p>In addition to the above, the flags [<code>-+abCefhkmnUuvXx</code>] and [<code>-+o</code> <var>option</var>], respectively for single-letter and long options, as described for the <code>set</code> built-in utility, can be used on the command line.</p>
<p>If neither the <code>-c</code> nor the <code>-s</code> options are specified, <code>mksh</code> will read and execute commands as if the <code>-s</code> flag was passed iff the <var>file</var> argument is absent or “<code>-</code>”; otherwise, it sets $0 to <var>file</var> and reads commands from it. Further arguments <var>arg1 ...</var> are assigned to positional parameters.</p>
<p>The exit status of the shell is 127 if the <var>file</var> specified on the command line could not be opened, or non-zero if a fatal error occurred during execution of the script. Otherwise, the errorlevel is that of the last command executed, 0 if no command was executed.</p> <h3>Startup files</h3>
<p>For the actual location of these files, see FILES. A login shell processes the system profile first. A privileged shell then processes the suid profile. A non-privileged login shell processes the user profile next. A non-privileged interactive shell checks the value of the <code>ENV</code> parameter after subjecting it to parameter, command, arithmetic and tilde (‘<code>~</code>’) substitution; if unset or empty, the user mkshrc profile is processed; otherwise, if a file whose name is the substitution result exists, it is processed; non-existence is silently ignored. A privileged shell then drops privileges if neither was the <code>-p</code> option given on the command line nor set during execution of the startup files.</p> <h3>Command syntax</h3>
<p>The shell begins parsing its input by removing any backslash-newline combinations, then breaking it into <i>words</i>. Words (which are sequences of characters) are delimited by unquoted whitespace characters (space, tab and newline) or meta-characters (‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>|</code>’, ‘<code>;</code>’, ‘<code>(</code>’, ‘<code>)</code>’ and ‘<code>&amp;</code>’). Aside from delimiting words, spaces and tabs are ignored, while newlines usually delimit commands. The meta-characters are used in building the following <i>tokens</i>: “<code>&lt;</code>”, “<code>&lt;&amp;</code>”, “<code>&lt;&lt;</code>”, “<code>&lt;&lt;&lt;</code>”, “<code>&gt;</code>”, “<code>&gt;&amp;</code>”, “<code>&gt;&gt;</code>”, “<code>&amp;&gt;</code>”, etc. are used to specify redirections (see Input/output redirection below); “|” is used to create pipelines; “<code>|&amp;</code>” is used to create co-processes (see Co-processes below); “<code>;</code>” is used to separate commands; “<code>&amp;</code>” is used to create asynchronous pipelines; “<code>&amp;&amp;</code>” and “<code>||</code>” are used to specify conditional execution; “<code>;;</code>”, “<code>;&amp;</code>” and “<code>;|</code>” are used in <code>case</code> statements; “<code>(( ... ))</code>” is used in arithmetic expressions; and lastly, “<code>( ... )</code>” is used to create subshells.</p>
<p>Whitespace and meta-characters can be quoted individually using a backslash (‘<code>\</code>’), or in groups using double (‘<code>&quot;</code>’) or single (“<code>'</code>”) quotes. Note that the following characters are also treated specially by the shell and must be quoted if they are to represent themselves: ‘<code>\</code>’, ‘<code>&quot;</code>’, “<code>'</code>”, ‘<code>#</code>’, ‘<code>$</code>’, ‘<code>`</code>’, ‘<code>~</code>’, ‘<code>{</code>’, ‘<code>}</code>’, ‘<code>*</code>’, ‘<code>?</code>’ and ‘<code>[</code>’. The first three of these are the above mentioned quoting characters (see Quoting below); ‘<code>#</code>’, if used at the beginning of a word, introduces a comment — everything after the ‘<code>#</code>’ up to the nearest newline is ignored; ‘<code>$</code>’ is used to introduce parameter, command and arithmetic substitutions (see Substitution below); ‘<code>`</code>’ introduces an old-style command substitution (see Substitution below); ‘<code>~</code>’ begins a directory expansion (see Tilde expansion below); ‘<code>{</code>’ and ‘<code>}</code>’ delimit <a href="/docs/linux/man/1-csh/">csh</a>(1)-style alternations (see Brace expansion below); and finally, ‘<code>*</code>’, ‘<code>?</code>’ and ‘<code>[</code>’ are used in file name generation (see File name patterns below).</p>
<p>As words and tokens are parsed, the shell builds commands, of which there are two basic types: <i>simple-commands</i>, typically programmes that are executed, and <i>compound-commands</i>, such as <code>for</code> and <code>if</code> statements, grouping constructs and function definitions.</p>
<p>A simple-command consists of some combination of parameter assignments (see Parameters below), input/output redirections (see Input/output redirections below) and command words; the only restriction is that parameter assignments come before any command words. The command words, if any, define the command that is to be executed and its arguments. The command may be a shell built-in command, a function or an external command (i.e. a separate executable file that is located using the <code>PATH</code> parameter; see Command execution below). Note that all command constructs have an exit status: for external commands, this is related to the status returned by <a href="/docs/linux/man/2-wait/">wait</a>(2) (if the command could not be found, the exit status is 127; if it could not be executed, the exit status is 126); the exit status of other command constructs (built-in commands, functions, compound-commands, pipelines, lists, etc.) are all well-defined and are described where the construct is described. The exit status of a command consisting only of parameter assignments is that of the last command substitution performed during the parameter assignment or 0 if there were no command substitutions.</p>
<p>Commands can be chained together using the “|” token to form pipelines, in which the standard output of each command but the last is piped (see <a href="/docs/linux/man/2-pipe/">pipe</a>(2)) to the standard input of the following command. The exit status of a pipeline is that of its last command, unless the <code>pipefail</code> option is set (see there). All commands of a pipeline are executed in separate subshells; this is allowed by POSIX but differs from both variants of AT&amp;T UNIX <code>ksh</code>, where all but the last command were executed in subshells; see the <code>read</code> builtin's description for implications and workarounds. A pipeline may be prefixed by the “<code>!</code>” reserved word which causes the exit status of the pipeline to be logically complemented: if the original status was 0, the complemented status will be 1; if the original status was not 0, the complemented status will be 0.</p>
<p><i>Lists</i> of commands can be created by separating pipelines by any of the following tokens: “<code>&amp;&amp;</code>”, “<code>||</code>”, “<code>&amp;</code>”, “<code>|&amp;</code>” and “<code>;</code>”. The first two are for conditional execution: “<var>cmd1</var> &amp;&amp; <var>cmd2</var>” executes <var>cmd2</var> only if the exit status of <var>cmd1</var> is zero; “<code>||</code>” is the opposite — <var>cmd2</var> is executed only if the exit status of <var>cmd1</var> is non-zero. “<code>&amp;&amp;</code>” and “<code>||</code>” have equal precedence which is higher than that of “<code>&amp;</code>”, “<code>|&amp;</code>” and “<code>;</code>”, which also have equal precedence. Note that the “<code>&amp;&amp;</code>” and “<code>||</code>” operators are &quot;left-associative&quot;. For example, both of these commands will print only &quot;bar&quot;:</p> <pre>$ false &amp;&amp; echo foo || echo bar
$ true || echo foo &amp;&amp; echo bar</pre> <p>The “<code>&amp;</code>” token causes the preceding command to be executed asynchronously; that is, the shell starts the command but does not wait for it to complete (the shell does keep track of the status of asynchronous commands; see Job control below). When an asynchronous command is started when job control is disabled (i.e. in most scripts), the command is started with signals <code>SIGINT</code> and <code>SIGQUIT</code> ignored and with input redirected from /dev/null (however, redirections specified in the asynchronous command have precedence). The “<code>|&amp;</code>” operator starts a co-process which is a special kind of asynchronous process (see Co-processes below). Note that a command must follow the “<code>&amp;&amp;</code>” and “<code>||</code>” operators, while it need not follow “<code>&amp;</code>”, “<code>|&amp;</code>” or “<code>;</code>”. The exit status of a list is that of the last command executed, with the exception of asynchronous lists, for which the exit status is 0.</p>
<p>Compound commands are created using the following reserved words. These words are only recognised if they are unquoted and if they are used as the first word of a command (i.e. they can't be preceded by parameter assignments or redirections):</p> <pre>case     else     function     then      !       (
do       esac     if           time      [[      ((
done     fi       in           until     {
elif     for      select       while     }</pre> <p>In the following compound command descriptions, command lists (denoted as <i>list</i>) that are followed by reserved words must end with a semicolon, a newline or a (syntactically correct) reserved word. For example, the following are all valid:</p> <pre>$ { echo foo; echo bar; }
$ { echo foo; echo bar&lt;newline&gt;}
$ { { echo foo; echo bar; } }</pre> <p>This is not valid:</p>

<p><code>$ { echo foo; echo bar }</code></p>
<dl> 
<dt><code>case</code> <var>word</var> <code>in</code> [[(] <var>pattern</var> [| <var>pattern</var>] ...) <var>list</var> ⟨terminator⟩] ... <code>esac</code></dt> 
<dd>The <code>case</code> statement attempts to match <var>word</var> against a specified <var>pattern</var>; the <var>list</var> associated with the first successfully matched pattern is executed. Patterns used in <code>case</code> statements are the same as those used for file name patterns except that the restrictions regarding ‘<code>.</code>’ and ‘<code>/</code>’ are dropped. Note that any unquoted space before and after a pattern is stripped; any space within a pattern must be quoted. Both the word and the patterns are subject to parameter, command and arithmetic substitution, as well as tilde substitution. <p>For historical reasons, open and close braces may be used instead of <code>in</code> and <code>esac</code>, for example: “<code>case $foo { (ba[rz]|blah) date ;; }</code>”</p> <p>The list ⟨terminator⟩s are:</p> <dl> 
<dt>“<code>;;</code>”</dt> 
<dd>Terminate after the list.</dd> 
<dt>“<code>;&amp;</code>”</dt> 
<dd>Fall through into the next list.</dd> 
<dt>“<code>;|</code>”</dt> 
<dd>Evaluate the remaining pattern-list tuples.</dd> </dl> <p>The exit status of a <code>case</code> statement is that of the executed <var>list</var>; if no <var>list</var> is executed, the exit status is zero.</p> </dd> 
<dt><code>for</code> <var>name</var> [<code>in</code> <var>word ...</var>] ; <code>do</code> <var>list</var>; <code>done</code></dt> 
<dd>For each <var>word</var> in the specified word list, the parameter <var>name</var> is set to the word and <var>list</var> is executed. The exit status of a <code>for</code> statement is the last exit status of <var>list</var>; if <var>list</var> is never executed, the exit status is zero. If <code>in</code> is not used to specify a word list, the positional parameters ($1, $2, etc.) are used instead; in this case, use a newline instead of the semicolon (‘<code>;</code>’) for portability. For historical reasons, open and close braces may be used instead of <code>do</code> and <code>done</code>, as in “<code>for i; { echo $i; }</code>” (not portable).</dd> 
<dt><code>function</code> <var>name</var> { <var>list</var>; }</dt> 
<dd>Defines the function <var>name</var> (see Functions below). All redirections specified after a function definition are performed whenever the function is executed, not when the function definition is executed.</dd> 
<dt><var>name</var>() <var>command</var></dt> 
<dd>Mostly the same as <code>function</code> (see above and Functions below). Most amounts of space and tab after <var>name</var> will be ignored.</dd> 
<dt><code>function</code> <var>name</var>() { <var>list</var>; }</dt> 
<dd><code>bash</code>ism for <var>name</var><code>() {</code> <var>list</var><code>; }</code> (the <code>function</code> keyword is ignored).</dd> 
<dt><code>if</code> <var>list</var>; <code>then</code> <var>list</var>; [<code>elif</code> <var>list</var>; <code>then</code> <var>list</var>;] ... [<code>else</code> <var>list</var>;] <code>fi</code></dt> 
<dd>If the exit status of the first <var>list</var> is zero, the second <var>list</var> is executed; otherwise, the <var>list</var> following the <code>elif</code>, if any, is executed with similar consequences. If all the lists following the <code>if</code> and <code>elif</code>s fail (i.e. exit with non-zero status), the <var>list</var> following the <code>else</code> is executed. The exit status of an <code>if</code> statement is that of whatever non-conditional (not the first) <var>list</var> that is executed; if no non-conditional <var>list</var> is executed, the exit status is zero.</dd> 
<dt><code>select</code> <var>name</var> [<code>in</code> <var>word</var> ...]; <code>do</code> <var>list</var>; <code>done</code></dt> 
<dd>The <code>select</code> statement provides an automatic method of presenting the user with a menu and selecting from it. An enumerated list of the specified <var>word</var>s is printed on standard error, followed by a prompt (<code>PS3</code>: normally “<code>#? </code>”). A number corresponding to one of the enumerated words is then read from standard input, <var>name</var> is set to the selected word (or unset if the selection is not valid), <code>REPLY</code> is set to what was read (leading and trailing space is stripped), and <var>list</var> is executed. If a blank line (i.e. zero or more <code>IFS</code> octets) is entered, the menu is reprinted without executing <var>list</var>. <p>When <var>list</var> completes, the enumerated list is printed if <code>REPLY</code> is empty, the prompt is printed, and so on. This process continues until an end-of-file is read, an interrupt is received, or a <code>break</code> statement is executed inside the loop. The exit status of a <code>select</code> statement is zero if a <code>break</code> statement is used to exit the loop, non-zero otherwise. If “<code>in</code> <var>word ...</var>” is omitted, the positional parameters are used. For historical reasons, open and close braces may be used instead of <code>do</code> and <code>done</code>, as in: “<code>select i; { echo $i; }</code>”</p> </dd> 
<dt><code>time</code> [<code>-p</code>] [<var>pipeline</var>]</dt> 
<dd>The Command execution section describes the <code>time</code> reserved word. When not a reserved word, a builtin runs the passed command.</dd> 
<dt><code>until</code> <var>list</var>; <code>do</code> <var>list</var>; <code>done</code></dt> 
<dd>This works like <code>while</code> (see below), except that the body <var>list</var> is executed only while the exit status of the first <var>list</var> is non-zero.</dd> 
<dt><code>while</code> <var>list</var>; <code>do</code> <var>list</var>; <code>done</code></dt> 
<dd>A <code>while</code> is a pre-checked loop. Its body <var>list</var> is executed as often as the exit status of the first <var>list</var> is zero. The exit status of a <code>while</code> statement is the last exit status of the <var>list</var> in the body of the loop; if the body is not executed, the exit status is zero.</dd> 
<dt>[[<var> expression </var>]]</dt> 
<dd>Similar to the <code>test</code> and <code>[ ... ]</code> commands (described later), with the following exceptions: <ul> <li>Field splitting and globbing are not performed on arguments.</li> <li>The <code>-a</code> (AND) and <code>-o</code> (OR) operators are replaced, respectively, with “<code>&amp;&amp;</code>” and “<code>||</code>”.</li> <li>Operators (e.g. “<code>-f</code>”, “<code>=</code>”, “<code>!</code>”) must be unquoted.</li> <li>Parameter, command and arithmetic substitutions are performed as expressions are evaluated and lazy expression evaluation is used for the “<code>&amp;&amp;</code>” and “<code>||</code>” operators. This means that in the following statement, <code>$(&lt;foo)</code> is evaluated if and only if the file foo exists and is readable: <pre>$ [[ -r foo &amp;&amp; $(&lt;foo) = b*r ]]</pre> </li> <li>The second operand of the “<code>=</code>” and “<code>!=</code>” expressions is a pattern (e.g. the comparison <code>[[ foobar = f*r ]]</code> succeeds). This even works indirectly, while quoting forces literal interpretation: <pre>$ bar=foobar; baz='f*r'         # or: baz='f+(o)b?r'
$ [[ $bar = $baz ]]; echo $?    # 0
$ [[ $bar = &quot;$baz&quot; ]]; echo $?  # 1</pre> </li> </ul> </dd> 
<dt>{ <var>list</var>; }</dt> 
<dd>Compound construct; <var>list</var> is executed, but not in a subshell. <br/> Note that “<code>{</code>” and “<code>}</code>” are reserved words, not meta-characters.</dd> 
<dt>(<var>list</var>)</dt> 
<dd>Execute <var>list</var> in a subshell, forking. There is no implicit way to pass environment changes from a subshell back to its parent.</dd> 
<dt>(( <var>expression</var> ))</dt> 
<dd>The arithmetic expression <var>expression</var> is evaluated; equivalent to ‘<code>let &quot;</code><var>expression</var>&quot;’ in a compound construct. <br/> See the <code>let</code> command and Arithmetic expressions below.</dd>
</dl> <h3>Quoting</h3>
<p>Quoting is used to prevent the shell from treating characters or words specially. There are three methods of quoting. First, ‘<code>\</code>’ quotes the following character, unless it is at the end of a line, in which case both the ‘<code>\</code>’ and the newline are stripped. Second, a single quote (“<code>'</code>”) quotes everything up to the next single quote (this may span lines). Third, a double quote (‘<code>&quot;</code>’) quotes all characters, except ‘<code>$</code>’, ‘<code>\</code>’ and ‘<code>`</code>’, up to the next unescaped double quote. ‘<code>$</code>’ and ‘<code>`</code>’ inside double quotes have their usual meaning (i.e. parameter, arithmetic or command substitution) except no field splitting is carried out on the results of double-quoted substitutions, and the old-style form of command substitution has backslash-quoting for double quotes enabled. If a ‘<code>\</code>’ inside a double-quoted string is followed by ‘<code>&quot;</code>’, ‘<code>$</code>’, ‘<code>\</code>’ or ‘<code>`</code>’, only the ‘<code>\</code>’ is removed, i.e. the combination is replaced by the second character; if it is followed by a newline, both the ‘<code>\</code>’ and the newline are stripped; otherwise, both the ‘<code>\</code>’ and the character following are unchanged.</p>
<p>If a single-quoted string is preceded by an unquoted ‘<code>$</code>’, C style backslash expansion (see below) is applied (even single quote characters inside can be escaped and do not terminate the string then); the expanded result is treated as any other single-quoted string. If a double-quoted string is preceded by an unquoted ‘<code>$</code>’, the ‘<code>$</code>’ is simply ignored.</p> <h3>Backslash expansion</h3>
<p>In places where backslashes are expanded, certain C and AT&amp;T UNIX <code>ksh</code> or GNU <code>bash</code> style escapes are translated. These include “<code>\a</code>”, “<code>\b</code>”, “<code>\f</code>”, “<code>\n</code>”, “<code>\r</code>”, “<code>\t</code>”, “<code>\U########</code>”, “<code>\u####</code>” and “<code>\v</code>”. For “<code>\U########</code>” and “<code>\u####</code>”, ‘<code>#</code>’ means a hexadecimal digit (up to 4 or 8); these translate a Universal Coded Character Set codepoint to UTF-8 (see CAVEATS on UCS limitations). Furthermore, “<code>\E</code>” and “<code>\e</code>” expand to the escape character.</p>
<p>In the <code>print</code> builtin mode, octal sequences must have the optional up to three octal digits ‘<code>#</code>’ prefixed with the digit zero (“<code>\0###</code>”); hexadecimal sequences “<code>\x##</code>” are limited to up to two hexadecimal digits ‘<code>#</code>’; both octal and hexadecimal sequences convert to raw octets; “<code>\%</code>”, where ‘<code>%</code>’ is none of the above, translates to <code>\%</code> (backslashes are retained).</p>
<p>In C style mode, raw octet-yielding octal sequences “<code>\###</code>” must not have the one up to three octal digits prefixed with the digit zero; hexadecimal sequences “<code>\x##</code>” greedily eat up as many hexadecimal digits ‘<code>#</code>’ as they can and terminate with the first non-xdigit; below <code>\x100</code> these produce raw octets; above, they are equivalent to “<code>\U#</code>”. The sequence “<code>\c%</code>”, where ‘<code>%</code>’ is any octet, translates to <code>Ctrl-</code><code>%</code>, that is, “<code>\c?</code>” becomes DEL, everything else is bitwise ANDed with 0x9F. “<code>\%</code>”, where ‘<code>%</code>’ is none of the above, translates to <code>%</code>: backslashes are trimmed even before newlines.</p> <h3>Aliases</h3>
<p>There are two types of aliases: normal command aliases and tracked aliases. Command aliases are normally used as a short hand for a long or often used command. The shell expands command aliases (i.e. substitutes the alias name for its value) when it reads the first word of a command. An expanded alias is re-processed to check for more aliases. If a command alias ends in a space or tab, the following word is also checked for alias expansion. The alias expansion process stops when a word that is not an alias is found, when a quoted word is found, or when an alias word that is currently being expanded is found. Aliases are specifically an interactive feature: while they do happen to work in scripts and on the command line in some cases, aliases are expanded during lexing, so their use must be in a separate command tree from their definition; otherwise, the alias will not be found. Noticeably, command lists (separated by semicolon, in command substitutions also by newline) may be one same parse tree.</p>
<p>The following command aliases are defined automatically by the shell:</p> <pre>autoload='\\builtin typeset -fu'
functions='\\builtin typeset -f'
hash='\\builtin alias -t'
history='\\builtin fc -l'
integer='\\builtin typeset -i'
local='\\builtin typeset'
login='\\builtin exec login'
nameref='\\builtin typeset -n'
nohup='nohup '
r='\\builtin fc -e -'
type='\\builtin whence -v'</pre> <p>Tracked aliases allow the shell to remember where it found a particular command. The first time the shell does a path search for a command that is marked as a tracked alias, it saves the full path of the command. The next time the command is executed, the shell checks the saved path to see that it is still valid, and if so, avoids repeating the path search. Tracked aliases can be listed and created using <code>alias</code> <code>-t</code>. Note that changing the <code>PATH</code> parameter clears the saved paths for all tracked aliases. If the <code>trackall</code> option is set (i.e. <code>set</code> <code>-o</code> <code>trackall</code> or <code>set</code> <code>-h</code>), the shell tracks all commands. This option is set automatically for non-interactive shells. For interactive shells, only the following commands are automatically tracked: <a href="/docs/linux/man/1-cat/">cat</a>(1), <a href="/docs/linux/man/1-cc/">cc</a>(1), <a href="/docs/linux/man/1-chmod/">chmod</a>(1), <a href="/docs/linux/man/1-cp/">cp</a>(1), <a href="/docs/linux/man/1-date/">date</a>(1), <a href="/docs/linux/man/1-ed/">ed</a>(1), <a href="/docs/linux/man/1-emacs/">emacs</a>(1), <a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/1-ls/">ls</a>(1), <a href="/docs/linux/man/1-make/">make</a>(1), <a href="/docs/linux/man/1-mv/">mv</a>(1), <a href="/docs/linux/man/1-pr/">pr</a>(1), <a href="/docs/linux/man/1-rm/">rm</a>(1), <a href="/docs/linux/man/1-sed/">sed</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1) and <a href="/docs/linux/man/1-who/">who</a>(1).</p> <h3>Substitution</h3>
<p>The first step the shell takes in executing a simple-command is to perform substitutions on the words of the command. There are three kinds of substitution: parameter, command and arithmetic. Parameter substitutions, which are described in detail in the next section, take the form $<var>name</var> or ${<var>name...</var>}; arithmetic substitutions take the form $((<var>expression</var>)); and command substitutions take the form $(<var>command</var>) or (deprecated) `<var>command</var>` or (executed in the current environment) ${ <var>command</var>;} and evaluate to the output of <var>command</var> with any trailing newlines stripped. The latter form requires a space, tab or newline after the opening brace and that the closing brace be recognised as a keyword (i.e. is preceded by a newline or semicolon). They are also called funsubs (function substitutions) and behave similar to functions in that shell options are shared and <code>local</code> and <code>return</code> work, though, in contrast to valsubs (see below), <code>exit</code> does not terminate the parent shell for compatibility with AT&amp;T UNIX <code>ksh93</code>.</p>
<p>Another variant of substitution are the valsubs (value substitutions) ${|<var>command</var>;} which are also executed in the current environment, like funsubs, but share their I/O with the parent; instead, they evaluate to whatever the, initially empty, expression-local variable <code>REPLY</code> is set to within the <var>command</var>s; <code>exit</code> affects the parent like in a function call.</p>
<p>If a substitution appears outside of double quotes, the results of the substitution are generally subject to word or field splitting according to the current value of the <code>IFS</code> parameter. The <code>IFS</code> parameter specifies a list of octets which are used to break a string up into several words; any octets from the set space, tab and newline that appear in the <code>IFS</code> octets are called “IFS whitespace”. Sequences of one or more <code>IFS</code> whitespace octets, in combination with zero or one non-<code>IFS</code> whitespace octets, delimit a field. As a special case, leading and trailing <code>IFS</code> whitespace is stripped (i.e. no leading or trailing empty field is created by it); leading or trailing non-<code>IFS</code> whitespace does create an empty field.</p>
<p>Example: If <code>IFS</code> is set to “<code>&lt;space&gt;:</code>” and VAR is set to “<code>&lt;space&gt;A&lt;space&gt;:&lt;space&gt;&lt;space&gt;B::D</code>”, the substitution for $VAR results in four fields: “<code>A</code>”, “<code>B</code>”, “” (an empty field) and “<code>D</code>”. Note that if the <code>IFS</code> parameter is set to the empty string, no field splitting is done; if it is unset, the default value of space, tab and newline is used.</p>
<p>Also, note that the field splitting applies only to the immediate result of the substitution. Using the previous example, the substitution for $VAR:E results in the fields: “<code>A</code>”, “<code>B</code>”, “” and “<code>D:E</code>”, not “<code>A</code>”, “<code>B</code>”, “”, “<code>D</code>” and “<code>E</code>”. This behaviour is POSIX compliant but incompatible with some other shell implementations which do field splitting on the word which contained the substitution or use <code>IFS</code> as a general whitespace delimiter.</p>
<p>The results of substitution are, unless otherwise specified, also subject to brace expansion and file name expansion (see the relevant sections below).</p>
<p>A command substitution of the regular (comsub), deprecated, funsub or valsub form is replaced by the output generated by the specified <var>command</var> which is run in a subshell except for the funsub and valsub types which run in the current execution environment. For $(<var>command</var>), ${ <var>command</var>;} and ${|<var>command</var>;} forms, normal quoting rules are used when <var>command</var> is parsed; however, for the deprecated `<var>command</var>` form, a ‘<code>\</code>’ followed by any of ‘<code>$</code>’, ‘<code>`</code>’ or ‘<code>\</code>’ is stripped (as is ‘<code>&quot;</code>’ when the substitution is part of a double-quoted string); a backslash followed by any other character is unchanged. As a special case in command substitutions, a command of the form &lt;<var>file</var> is interpreted to mean substitute the contents of <var>file</var> so that <code>$(&lt;foo)</code> has the same effect, if foo is readable, as <code>$(cat foo)</code> but is much more performant.</p>
<p>Note that some shells do not use a recursive parser for command substitutions, leading to failure for certain constructs; to be portable, use as workaround “<code>x=$(cat) &lt;&lt;\EOF</code>” (or the newline-keeping “<code>x=&lt;&lt;\EOF</code>” extension) instead to merely slurp the string. IEEE Std 1003.1 (“POSIX.1”) recommends using case statements of the form <code>x=$(case $foo in (bar) echo $bar ;; (*) echo $baz ;; esac)</code> instead, which would work but not serve as example for this portability issue.</p> <pre>x=$(case $foo in bar) echo $bar ;; *) echo $baz ;; esac)
# above fails to parse on old shells; below is the workaround
x=$(eval $(cat)) &lt;&lt;\EOF
case $foo in bar) echo $bar ;; *) echo $baz ;; esac
EOF</pre> <p>Arithmetic substitutions are replaced by the value of the specified expression. For example, the command <code>print $((2+3*4))</code> displays 14. See Arithmetic expressions for a description of an expression.</p> <h3>Parameters</h3>
<p>Parameters are shell variables; they can be assigned values, and their values can be accessed using a parameter substitution. A parameter name is either one of the special single punctuation character or positional parameters described below, or a letter followed by zero or more letters, digits or underscores. The latter form can be accessed as array appending an index of the form <code>[</code><var>expr</var><code>]</code> (in which <var>expr</var> is an arithmetic expression). Array indices range from 0 to 4294967295 (2^32-1), inclusive, in <code>mksh</code>.</p>
<p>Parameter substitutions take the form $<var>name</var>, ${<var>name</var>} or ${<var>name</var>[<var>expr</var>]} where <var>name</var> is a parameter name. Substitutions of an array in scalar context, i.e. without an <var>expr</var> in the latter form mentioned above, expand the element with the key “0”. Substitution of all array elements with ${<var>name</var>[*]} and ${<var>name</var>[@]} works equivalent to $* and $@ for positional parameters. If substitution is performed on a parameter (or an array parameter element) that is not set, an empty string is substituted unless the <code>nounset</code> option (<code>set</code> <code>-u</code>) is set, in which case an error occurs.</p>
<p>Parameters can be assigned values in a number of ways. First, the shell implicitly sets some parameters like “<code>#</code>”, “<code>PWD</code>” and “<code>$</code>”; this is the only way the special single character parameters are set. Second, parameters are imported from the shell's environment at startup. Third, parameters can be assigned values on the command line: for example, <code>FOO=bar</code> sets the parameter “<code>FOO</code>” to “<code>bar</code>”; multiple parameter assignments can be given on a single command line and they can be followed by a simple-command, in which case the assignments are in effect only for the duration of the command (such assignments are also exported; see below for the implications of this). Note that both the parameter name and the ‘<code>=</code>’ must be unquoted for the shell to recognise a parameter assignment. The construct <code>FOO+=baz</code> is also recognised; the old and new values are string-concatenated with no separator. The fourth way of setting a parameter is with the <code>export</code>, <code>readonly</code> and <code>typeset</code> commands; see their descriptions in the Command execution section. Fifth, <code>for</code> and <code>select</code> loops set parameters as well as the <code>getopts</code>, <code>read</code> and <code>set</code> <code>-A</code> commands. Lastly, parameters can be assigned values using assignment operators inside arithmetic expressions (see Arithmetic expressions below) or using the ${<var>name</var>=<var>value</var>} form of the parameter substitution (see below).</p>
<p>Parameters with the export attribute (set using the <code>export</code> or <code>typeset</code> <code>-x</code> commands, or by parameter assignments followed by simple commands) are put in the environment (see <a href="/docs/linux/man/7-environ/">environ</a>(7)) of commands run by the shell as <var>name</var>=<var>value</var> pairs. When the shell starts up, it extracts parameters and their values from its environment setting the export attribute for those.</p>
<p>Modifiers can be applied to the ${<var>name</var>} form of parameter substitution:</p>
<dl> 
<dt>${<var>name</var>:-<var>word</var>}</dt> 
<dd> If <var>name</var> is set and not empty, it is substituted; otherwise, <var>word</var> is substituted.</dd> 
<dt>${<var>name</var>:+<var>word</var>}</dt> 
<dd> If <var>name</var> is set and not empty, <var>word</var> is substituted; otherwise, nothing is substituted.</dd> 
<dt>${<var>name</var>:=<var>word</var>}</dt> 
<dd> If <var>name</var> is set and not empty, it is substituted; otherwise, it is assigned <var>word</var> and the resulting value of <var>name</var> is substituted.</dd> 
<dt>${<var>name</var>:?<var>word</var>}</dt> 
<dd> If <var>name</var> is set and not empty, it is substituted; otherwise, <var>word</var> is printed on standard error (preceded by <var>name</var>:) and an error occurs (normally causing termination of a shell script, function, or a script sourced using the “<code>.</code>” built-in). If <var>word</var> is omitted, the string “<code>parameter null or not set</code>” is used instead.</dd>
</dl>
<p>Note that, for all of the above, <var>word</var> is actually considered quoted, and special parsing rules apply. The parsing rules also differ on whether the expression is double-quoted: <var>word</var> then uses double-quoting rules, except for the double quote itself (‘<code>&quot;</code>’) and the closing brace, which, if backslash escaped, gets quote removal applied.</p>
<p>In the above modifiers, the ‘<code>:</code>’ can be omitted, in which case the conditions only depend on <var>name</var> being set (as opposed to set and not empty). If <var>word</var> is needed, parameter, command, arithmetic and tilde substitution are performed on it; if <var>word</var> is not needed, it is not evaluated.</p>
<p>The following forms of parameter substitution can also be used:</p>

<dl> 
<dt>${#<var>name</var>}</dt> 
<dd>The number of positional parameters if <var>name</var> is “<code>*</code>”, “<code>@</code>” or not specified; otherwise the length (in characters) of the string value of parameter <var>name</var>.  </dd> 
<dt>${#<var>name</var>[*]}</dt> <dd style="width: auto;"> </dd> 
<dt>${#<var>name</var>[@]}</dt> 
<dd>The number of elements in the array <var>name</var>.  </dd> 
<dt>${%<var>name</var>}</dt> 
<dd>The width (in screen columns) of the string value of parameter <var>name</var>, or -1 if ${<var>name</var>} contains a control character.  </dd> 
<dt>${!<var>name</var>}</dt> 
<dd>The name of the variable referred to by <var>name</var>. This will be <var>name</var> except when <var>name</var> is a name reference (bound variable), created by the <code>nameref</code> command (which is an alias for <code>typeset</code> <code>-n</code>). <var>name</var> cannot be one of most special parameters (see below).  </dd> 
<dt>${!<var>name</var>[*]}</dt> <dd style="width: auto;"> </dd> 
<dt>${!<var>name</var>[@]}</dt> 
<dd>The names of indices (keys) in the array <var>name</var>.  </dd> 
<dt>${<var>name</var>#<var>pattern</var>}</dt> <dd style="width: auto;"> </dd> 
<dt>${<var>name</var>##<var>pattern</var>}</dt> 
<dd> If <var>pattern</var> matches the beginning of the value of parameter <var>name</var>, the matched text is deleted from the result of substitution. A single ‘<code>#</code>’ results in the shortest match, and two of them result in the longest match.  </dd> 
<dt>${<var>name</var>%<var>pattern</var>}</dt> <dd style="width: auto;"> </dd> 
<dt>${<var>name</var>%%<var>pattern</var>}</dt> 
<dd> Like ${...#...} but deletes from the end of the value.  </dd> 
<dt>${<var>name</var>/<var>pattern/</var><var>string</var>}</dt> <dd style="width: auto;"> </dd> 
<dt>${<var>name</var>/#<var>pattern/</var><var>string</var>}</dt> <dd style="width: auto;"> </dd> 
<dt>${<var>name</var>/%<var>pattern/</var><var>string</var>}</dt> <dd style="width: auto;"> </dd> 
<dt>${<var>name</var>//<var>pattern/</var><var>string</var>}</dt> 
<dd> The longest match of <var>pattern</var> in the value of parameter <var>name</var> is replaced with <var>string</var> (deleted if <var>string</var> is empty; the trailing slash (‘<code>/</code>’) may be omitted in that case). A leading slash followed by ‘<code>#</code>’ or ‘<code>%</code>’ causes the pattern to be anchored at the beginning or end of the value, respectively; empty unanchored <var>pattern</var>s cause no replacement; a single leading slash or use of a <var>pattern</var> that matches the empty string causes the replacement to happen only once; two leading slashes cause all occurrences of matches in the value to be replaced. May be slow on long strings.  </dd> 
<dt>${<var>name</var>@/<var>pattern/</var><var>string</var>}</dt> 
<dd> The same as ${<var>name</var>//<var>pattern/</var><var>string</var>}, except that both <var>pattern</var> and <var>string</var> are expanded anew for each iteration. Use with <code>KSH_MATCH</code>.  </dd> 
<dt>${<var>name</var>:<var>pos</var>:<var>len</var>}</dt> 
<dd> The first <var>len</var> characters of <var>name</var>, starting at position <var>pos</var>, are substituted. Both <var>pos</var> and :<var>len</var> are optional. If <var>pos</var> is negative, counting starts at the end of the string; if it is omitted, it defaults to 0. If <var>len</var> is omitted or greater than the length of the remaining string, all of it is substituted. Both <var>pos</var> and <var>len</var> are evaluated as arithmetic expressions.  </dd> 
<dt>${<var>name</var>@#}</dt> 
<dd>The hash (using the BAFH1-0 algorithm) of the expansion of <var>name</var>. This is also used internally for the shell's hashtables.  </dd> 
<dt>${<var>name</var>@Q}</dt> 
<dd>A quoted expression safe for re-entry, whose value is the value of the <var>name</var> parameter, is substituted.  </dd> 
<dt>${<var>name</var>@^}</dt> 
<dd>The value of <var>name</var> in extended caret notation, with both caret (‘<code>^</code>’) and backslash (‘<code>\</code>’) backslash-escaped to avoid ambiguity.</dd>
</dl>
<p>Note that <var>pattern</var> may need extended globbing pattern (@(...)), single ('...') or double (&quot;...&quot;) quote escaping unless <code>-o</code> <code>sh</code> is set.</p>
<p>The following special parameters are implicitly set by the shell and cannot be set directly using assignments:</p>
<dl> 
<dt><code>!</code></dt> 
<dd>Process ID of the last background process started. If no background processes have been started, the parameter is not set.</dd> 
<dt><code>#</code></dt> 
<dd>The number of positional parameters ($1, $2, etc.).</dd> 
<dt><code>$</code></dt> 
<dd>The PID of the shell or, if it is a subshell, the PID of the original shell. Do <i>NOT</i> use this mechanism for generating temporary file names; see <a href="/docs/linux/man/1-mktemp/">mktemp</a>(1) instead.</dd> 
<dt><code>-</code></dt> 
<dd>The concatenation of the current single letter options (see the <code>set</code> command below for a list of options).</dd> 
<dt><code>?</code></dt> 
<dd>The exit status of the last non-asynchronous command executed. If the last command was killed by a signal, <code>$?</code> is set to 128 plus the signal number, but at most 255.</dd> 
<dt><code>0</code></dt> 
<dd>The name of the shell, determined as follows: the first argument to <code>mksh</code> if it was invoked with the <code>-c</code> option and arguments were given; otherwise the <var>file</var> argument, if it was supplied; or else the name the shell was invoked with (i.e. <code>argv[0]</code>). <code>$0</code> is also set to the name of the current script, or to the name of the current function if it was defined with the <code>function</code> keyword (i.e. a Korn shell style function).</dd> 
<dt><code>1</code> .. <code>9</code></dt> 
<dd>The first nine positional parameters that were supplied to the shell, function, or script sourced using the “<code>.</code>” (“dot”) builtin. Further positional parameters may be accessed using ${<var>number</var>}.</dd> 
<dt><code>*</code></dt> 
<dd>All positional parameters (except 0), i.e. $1, $2, $3, ... <br/> If used outside of double quotes, parameters are separate words (which are subjected to word splitting); if used within double quotes, parameters are separated by the first character of the <code>IFS</code> parameter (or the empty string if <code>IFS</code> is unset.</dd> 
<dt><code>@</code></dt> 
<dd>Same as <code>$*</code>, unless it is used inside double quotes, in which case a separate word is generated for each positional parameter. If there are no positional parameters, no word is generated. <code>&quot;$@&quot;</code> can be used to access arguments, verbatim, without losing empty arguments or splitting arguments with spaces (IFS, actually).</dd>
</dl>
<p>The following parameters are set and/or used by the shell:</p>
<dl> 
<dt><code>_</code></dt> 
<dd>(underscore) When an external command is executed by the shell, this parameter is set in the environment of the new process to the path of the executed command. In interactive use, this parameter is also set in the parent shell to the last word of the previous command.</dd> 
<dt><code>BASHPID</code></dt> 
<dd>The PID of the shell or subshell.</dd> 
<dt><code>CDPATH</code></dt> 
<dd>Like <code>PATH</code>, but used to resolve the argument to the <code>cd</code> built-in command. Note that if <code>CDPATH</code> is set and does not contain “<code>.</code>” or an empty string element, the current directory is not searched. Also, the <code>cd</code> built-in command will display the resulting directory when a match is found in any search path other than the empty path.</dd> 
<dt><code>COLUMNS</code></dt> 
<dd>Set to the number of columns on the terminal or window. If never unset and not imported, always set dynamically; unless the value as reported by <a href="/docs/linux/man/1-stty/">stty</a>(1) is non-zero and sane enough (minimum is 12x3), defaults to 80; similar for <code>LINES</code>. This parameter is used by the interactive line editing modes and by the <code>select</code>, <code>set</code> <code>-o</code> and <code>kill</code> <code>-l</code> commands to format information columns. Importing from the environment or unsetting this parameter removes the binding to the actual terminal size in favour of the provided value.</dd> 
<dt><code>ENV</code></dt> 
<dd>If this parameter is found to be set after any profile files are executed, the expanded value is used as a shell startup file. It typically contains function and alias definitions.</dd> 
<dt><code>EPOCHREALTIME</code></dt> 
<dd>Time since the epoch, as returned by <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2), formatted as decimal <var>tv_sec</var> followed by a dot (‘<code>.</code>’) and <var>tv_usec</var> padded to exactly six decimal digits.</dd> 
<dt><code>EXECSHELL</code></dt> 
<dd>If set, this parameter is assumed to contain the shell that is to be used to execute commands that <a href="/docs/linux/man/2-execve/">execve</a>(2) fails to execute and which do not start with a “<code>#!</code><var>shell</var>” sequence.</dd> 
<dt><code>FCEDIT</code></dt> 
<dd>The editor used by the <code>fc</code> command (see below).</dd> 
<dt><code>FPATH</code></dt> 
<dd>Like <code>PATH</code>, but used when an undefined function is executed (or when a command cannot be found using <code>PATH</code>) to locate the function definition file. See Functions below.</dd> 
<dt><code>HISTFILE</code></dt> 
<dd>The name of the file used to store command history. When assigned to or unset, the file is opened, history is truncated then loaded from the file; subsequent new commands (possibly consisting of several lines) are appended once they successfully compiled. Also, several invocations of the shell will share history if their <code>HISTFILE</code> parameters all point to the same file. <p><b>Note</b>: If <code>HISTFILE</code> is unset or empty, no history file is used. This is different from AT&amp;T UNIX <code>ksh</code>.</p> </dd> 
<dt><code>HISTSIZE</code></dt> 
<dd>The number of commands normally stored for history. The default is 2047. The maximum is 65535.</dd> 
<dt><code>HOME</code></dt> 
<dd>The default directory for the <code>cd</code> command and the value substituted for an unqualified <code>~</code> (see Tilde expansion below).</dd> 
<dt><code>IFS</code></dt> 
<dd>Internal field separator, used during substitution and by the <code>read</code> command, to split values into distinct arguments; normally set to space, tab and newline. See Substitution above for details. <p><b>Note</b>: This parameter is not imported from the environment when the shell is started.</p> </dd> 
<dt><code>KSHEGID</code></dt> 
<dd>The effective group id of the shell at startup.</dd> 
<dt><code>KSHGID</code></dt> 
<dd>The real group id of the shell at startup.</dd> 
<dt><code>KSHUID</code></dt> 
<dd>The real user id of the shell at startup.</dd> 
<dt><code>KSH_MATCH</code></dt> 
<dd>The last matched string. In a future version, this will be an indexed array, with indexes 1 and up capturing matching groups. Set by string comparisons (= and !=) in double-bracket test expressions when a match is found (when != returns false), by <code>case</code> when a match is encountered, and by the substitution operations ${<var>x</var>#<var>pat</var>}, ${<var>x</var>##<var>pat</var>}, ${<var>x</var>%<var>pat</var>}, ${<var>x</var>%%<var>pat</var>}, ${<var>x</var>/<var>pat/</var><var>rpl</var>}, ${<var>x</var>/#<var>pat/</var><var>rpl</var>}, ${<var>x</var>/%<var>pat/</var><var>rpl</var>}, ${<var>x</var>//<var>pat/</var><var>rpl</var>}, and ${<var>x</var>@/<var>pat/</var><var>rpl</var>}. See the end of the Emacs editing mode documentation for an example.</dd> 
<dt><code>KSH_VERSION</code></dt> 
<dd>The name (self-identification) and version of the shell (read-only). See also the version commands in Emacs editing mode and Vi editing mode sections, below.</dd> 
<dt><code>LINENO</code></dt> 
<dd>The line number of the function or shell script that is currently being executed.</dd> 
<dt><code>LINES</code></dt> 
<dd>Set to the number of lines on the terminal or window. Defaults to 24; always set, unless imported or unset. See <code>COLUMNS</code>.</dd> 
<dt><code>OLDPWD</code></dt> 
<dd>The previous working directory. Unset if <code>cd</code> has not successfully changed directories since the shell started or if the shell doesn't know where it is.</dd> 
<dt><code>OPTARG</code></dt> 
<dd>When using <code>getopts</code>, it contains the argument for a parsed option, if it requires one.</dd> 
<dt><code>OPTIND</code></dt> 
<dd>The index of the next argument to be processed when using <code>getopts</code>. Assigning 1 to this parameter causes <code>getopts</code> to process arguments from the beginning the next time it is invoked.</dd> 
<dt><code>PATH</code></dt> 
<dd>A colon (semicolon on OS/2) separated list of directories that are searched when looking for commands and files sourced using the “<code>.</code>” command (see below). An empty string resulting from a leading or trailing (semi)colon, or two adjacent ones, is treated as a “<code>.</code>” (the current directory).</dd> 
<dt><code>PATHSEP</code></dt> 
<dd>A colon (semicolon on OS/2), for the user's convenience.</dd> 
<dt><code>PGRP</code></dt> 
<dd>The process ID of the shell's process group leader.</dd> 
<dt><code>PIPESTATUS</code></dt> 
<dd>An array containing the errorlevel (exit status) codes, one by one, of the last pipeline run in the foreground.</dd> 
<dt><code>PPID</code></dt> 
<dd>The process ID of the shell's parent.</dd> 
<dt><code>PS1</code></dt> 
<dd>The primary prompt for interactive shells. Parameter, command and arithmetic substitutions are performed, and ‘<code>!</code>’ is replaced with the current command number (see the <code>fc</code> command below). A literal ‘<code>!</code>’ can be put in the prompt by placing “<code>!!</code>” in <code>PS1</code>. <p>The default prompt is “<code>$ </code>” for non-root users, “<code># </code>” for root. If <code>mksh</code> is invoked by root and <code>PS1</code> does not contain a ‘<code>#</code>’ character, the default value will be used even if <code>PS1</code> already exists in the environment.</p> <p>The <code>mksh</code> distribution comes with a sample dot.mkshrc containing a sophisticated example, but you might like the following one (note that ${HOSTNAME:=$(hostname)} and the root-vs-user distinguishing clause are (in this example) executed at <code>PS1</code> assignment time, while the $USER and $PWD are escaped and thus will be evaluated each time a prompt is displayed):</p> <pre>PS1='${USER:=$(id -un)}'&quot;@${HOSTNAME:=$(hostname)}:\$PWD $(
	if (( USER_ID )); then print \$; else print \#; fi) &quot;</pre> <p>Note that since the command-line editors try to figure out how long the prompt is (so they know how far it is to the edge of the screen), escape codes in the prompt tend to mess things up. You can tell the shell not to count certain sequences (such as escape codes) by prefixing your prompt with a character (such as Ctrl-A) followed by a carriage return and then delimiting the escape codes with this character. Any occurrences of that character in the prompt are not printed. By the way, don't blame me for this hack; it's derived from the original ksh88(1), which did print the delimiter character so you were out of luck if you did not have any non-printing characters.</p> <p>Since backslashes and other special characters may be interpreted by the shell, to set <code>PS1</code> either escape the backslash itself or use double quotes. The latter is more practical. This is a more complex example, avoiding to directly enter special characters (for example with <code>^V</code> in the emacs editing mode), which embeds the current working directory, in reverse video (colour would work, too), in the prompt string:</p> <pre>x=$(print \\001) # otherwise unused char
PS1=&quot;$x$(print \\r)$x$(tput so)$x\$PWD$x$(tput se)$x&gt; &quot;</pre> <p>Due to a strong suggestion from David G. Korn, <code>mksh</code> now also supports the following form:</p> <pre>PS1=$'\1\r\1\e[7m\1$PWD\1\e[0m\1&gt; '</pre> </dd> 
<dt><code>PS2</code></dt> 
<dd>Secondary prompt string, by default “<code>&gt; </code>”, used when more input is needed to complete a command.</dd> 
<dt><code>PS3</code></dt> 
<dd>Prompt used by the <code>select</code> statement when reading a menu selection. The default is “<code>#? </code>”.</dd> 
<dt><code>PS4</code></dt> 
<dd>Used to prefix commands that are printed during execution tracing (see the <code>set</code> <code>-x</code> command below). Parameter, command and arithmetic substitutions are performed before it is printed. The default is “<code>+ </code>”. You may want to set it to “<code>[$EPOCHREALTIME] </code>” instead, to include timestamps.</dd> 
<dt><code>PWD</code></dt> 
<dd>The current working directory. May be unset or empty if the shell doesn't know where it is.</dd> 
<dt><code>RANDOM</code></dt> 
<dd>Each time <code>RANDOM</code> is referenced, it is assigned a number between 0 and 32767 from a Linear Congruential PRNG first.</dd> 
<dt><code>REPLY</code></dt> 
<dd>Default parameter for the <code>read</code> command if no names are given. Also used in <code>select</code> loops to store the value that is read from standard input.</dd> 
<dt><code>SECONDS</code></dt> 
<dd>The number of seconds since the shell started or, if the parameter has been assigned an integer value, the number of seconds since the assignment plus the value that was assigned.</dd> 
<dt><code>TMOUT</code></dt> 
<dd>If set to a positive integer in an interactive shell, it specifies the maximum number of seconds the shell will wait for input after printing the primary prompt (<code>PS1</code>). If the time is exceeded, the shell exits.</dd> 
<dt><code>TMPDIR</code></dt> 
<dd>The directory temporary shell files are created in. If this parameter is not set or does not contain the absolute path of a writable directory, temporary files are created in /tmp.</dd> 
<dt><code>USER_ID</code></dt> 
<dd>The effective user id of the shell at startup.</dd>
</dl> <h3>Tilde expansion</h3>
<p>Tilde expansion, which is done in parallel with parameter substitution, is applied to words starting with an unquoted ‘<code>~</code>’. In parameter assignments (such as those preceding a simple-command or those occurring in the arguments of a declaration utility), tilde expansion is done after any assignment (i.e. after the equals sign) or after an unquoted colon (‘<code>:</code>’); login names are also delimited by colons. The Korn shell, except in POSIX mode, always expands tildes after unquoted equals signs, not just in assignment context (see below), and enables tab completion for tildes after all unquoted colons during command line editing.</p>
<p>The characters following the tilde, up to the first ‘<code>/</code>’, if any, are assumed to be a login name. If the login name is empty, ‘<code>+</code>’ or ‘<code>-</code>’, the simplified value of the <code>HOME</code>, <code>PWD</code> or <code>OLDPWD</code> parameter is substituted, respectively. Otherwise, the password file is searched for the login name, and the tilde expression is substituted with the user's home directory. If the login name is not found in the password file or if any quoting or parameter substitution occurs in the login name, no substitution is performed.</p>
<p>The home directory of previously expanded login names are cached and re-used. The <code>alias</code> <code>-d</code> command may be used to list, change and add to this cache (e.g. <code>alias -d fac=/usr/local/facilities; cd ~fac/bin</code>).</p> <h3>Brace expansion (alternation)</h3>
<p>Brace expressions take the following form:</p> <pre><var>prefix</var>{<var>str1</var>,...,
<var>strN</var>}<var>suffix</var>
</pre> <p>The expressions are expanded to <var>N</var> words, each of which is the concatenation of <var>prefix</var>, <var>str</var>i and <var>suffix</var> (e.g. “<code>a{c,b{X,Y},d}e</code>” expands to four words: “<code>ace</code>”, “<code>abXe</code>”, “<code>abYe</code>” and “<code>ade</code>”). As noted in the example, brace expressions can be nested and the resulting words are not sorted. Brace expressions must contain an unquoted comma (‘<code>,</code>’) for expansion to occur (e.g. <code>{}</code> and <code>{foo}</code> are not expanded). Brace expansion is carried out after parameter substitution and before file name generation.</p> <h3>File name patterns</h3>
<p>A file name pattern is a word containing one or more unquoted ‘<code>?</code>’, ‘<code>*</code>’, ‘<code>+</code>’, ‘<code>@</code>’ or ‘<code>!</code>’ characters or “<code>[...]</code>” sequences. Once brace expansion has been performed, the shell replaces file name patterns with the sorted names of all the files that match the pattern (if no files match, the word is left unchanged). The pattern elements have the following meaning:</p>
<dl> 
<dt>?</dt> 
<dd>Matches any single character.</dd> 
<dt>*</dt> 
<dd>Matches any sequence of octets.</dd> 
<dt>[...]</dt> 
<dd>Matches any of the octets inside the brackets. Ranges of octets can be specified by separating two octets by a ‘<code>-</code>’ (e.g. “<code>[a0-9]</code>” matches the letter ‘<code>a</code>’ or any digit). Character classes can be specified by wrapping the name of the class between “<code>[:</code>” and “<code>:]</code>” (e.g. “<code>[[:alpha:][:digit:].]</code>” matches any ASCII letter or digit and the full stop). <p>In order to represent itself, a ‘<code>-</code>’ must either be quoted or the first or last octet in the octet list. Similarly, if it is to represent itself instead of the end of the list, a ‘<code>]</code>’ must be quoted or the first octet in the list. Also, an ‘<code>!</code>’ appearing at the start of the list has special meaning (see below), so to represent itself it must be quoted or appear later in the list. ‘<code>^</code>’ at the beginning of the list must be quoted or appear later.</p> </dd> 
<dt>[!...]</dt> 
<dd>Like [...], except it matches any octet not inside the brackets.</dd> 
<dt>*(<var>pattern|</var> ...| <var>pattern</var>)</dt> 
<dd> Matches any string of octets that matches zero or more occurrences of the specified patterns. Example: The pattern <code>*(foo|bar)</code> matches the strings “”, “<code>foo</code>”, “<code>bar</code>”, “<code>foobarfoo</code>”, etc.</dd> 
<dt>+(<var>pattern|</var> ...| <var>pattern</var>)</dt> 
<dd> Matches any string of octets that matches one or more occurrences of the specified patterns. Example: The pattern <code>+(foo|bar)</code> matches the strings “<code>foo</code>”, “<code>bar</code>”, “<code>foobar</code>”, etc.</dd> 
<dt>?(<var>pattern|</var> ...| <var>pattern</var>)</dt> 
<dd> Matches the empty string or a string that matches one of the specified patterns. Example: The pattern <code>?(foo|bar)</code> only matches the strings “”, “<code>foo</code>” and “<code>bar</code>”.</dd> 
<dt>@(<var>pattern|</var> ...| <var>pattern</var>)</dt> 
<dd> Matches a string that matches one of the specified patterns. Example: The pattern <code>@(foo|bar)</code> only matches the strings “<code>foo</code>” and “<code>bar</code>”.</dd> 
<dt>!(<var>pattern|</var> ...| <var>pattern</var>)</dt> 
<dd> Matches any string that does not match one of the specified patterns. Examples: The pattern <code>!(foo|bar)</code> matches all strings except “<code>foo</code>” and “<code>bar</code>”; the pattern <code>!(*)</code> matches no strings; the pattern <code>!(?)*</code> matches all strings (think about it).</dd>
</dl>
<p>The following character classes are supported (note all POSIX references assume the <code>C</code> locale; EBCDIC systems use the bytes from the codepage that map to the named ASCII characters so e.g. “<code>[[:upper:]]</code>” is correct while “<code>[A-Z]</code>” will contain probably-unwanted characters on EBCDIC systems):</p>
 <dl> 
<dt><code>&lt;</code></dt> 
<dd>(BSD) the null string at the beginning of a word</dd> 
<dt><code>&gt;</code></dt> 
<dd>(BSD) the null string at the end of a word</dd> 
<dt><code>alnum</code></dt> 
<dd>(POSIX) alphanumerical (<code>alpha</code> or <code>digit</code>)</dd> 
<dt><code>alpha</code></dt> 
<dd>(POSIX) alphabetical (<code>upper</code> or <code>lower</code>)</dd> 
<dt><code>ascii</code></dt> 
<dd>(GNU <code>bash</code>) any 7-bit ASCII character except <code>NUL</code></dd> 
<dt><code>blank</code></dt> 
<dd>(POSIX) space or horizontal tab</dd> 
<dt><code>cntrl</code></dt> 
<dd>(POSIX) ASCII C0 control characters (\x00–\x1F) or \x7F</dd> 
<dt><code>digit</code></dt> 
<dd>(POSIX) ASCII decimal digits (0–9)</dd> 
<dt><code>graph</code></dt> 
<dd>(POSIX) <code>alnum</code> or <code>punct</code> (!–~)</dd> 
<dt><code>lower</code></dt> 
<dd>(POSIX) ASCII lowercase letters (a–z)</dd> 
<dt><code>print</code></dt> 
<dd>(POSIX) space or <code>graph</code> (\x20–~)</dd> 
<dt><code>punct</code></dt> 
<dd>(POSIX) punctuation (<code>graph</code> except <code>alnum</code>): <code>!&quot;#$%&amp;'()*+,-./:;&lt;=&gt;?@[\\]^_`{|}~</code></dd> 
<dt><code>sh_alias</code></dt> 
<dd>(<code>mksh</code>) valid in alias names: <code>alnum</code> or <code>!%+,-.:@[]_</code></dd> 
<dt><code>sh_edq</code></dt> 
<dd>(<code>mksh</code>) quoted by tab completion: <code>&quot;#$&amp;'()*:;&lt;=&gt;?[\\`{|}~</code></dd> 
<dt><code>sh_ifs</code></dt> 
<dd>(<code>mksh</code>) IFS whitespace, IFS non-whitespace, <code>NUL</code> (via <code>$IFS</code>)</dd> 
<dt><code>sh_ifsws</code></dt> 
<dd>(<code>mksh</code>) IFS WS candidates: space, horizontal tab, linefeed</dd> 
<dt><code>sh_nl</code></dt> 
<dd>(<code>mksh</code>) linefeed or (OS/2 TEXTMODE only) carriage return</dd> 
<dt><code>sh_quote</code></dt> 
<dd>(<code>mksh</code>) characters requiring quoting, minus space: <code>\x09\x0A&quot;#$&amp;'()*;&lt;=&gt;?[\\]`{|}~</code></dd> 
<dt><code>space</code></dt> 
<dd>(POSIX) horizontal tab, line feed, vertical tab, form feed, carriage return, space (\x09–\x0D\x20)</dd> 
<dt><code>upper</code></dt> 
<dd>(POSIX) ASCII uppercase letters (A–Z)</dd> 
<dt><code>word</code></dt> 
<dd>(GNU <code>bash</code>) alphanumerical (<code>alnum</code>) or underscore (“<code>_</code>”)</dd> 
<dt><code>xdigit</code></dt> 
<dd>(POSIX) hexadecimal digits (0–9A–Fa–f) a.k.a. nybbles</dd>
</dl> <p>Note that complicated globbing, especially with alternatives, is slow; using separate comparisons may (or may not) be faster.</p>
<p>Note that <code>mksh</code> (and <code>pdksh</code>) never matches “<code>.</code>” and “<code>..</code>”, but AT&amp;T UNIX <code>ksh</code>, Bourne <code>sh</code> and GNU <code>bash</code> do.</p>
<p>Note that none of the above pattern elements match either a period (‘<code>.</code>’) at the start of a file name or a slash (‘<code>/</code>’), even if they are explicitly used in a [...] sequence; also, the names “<code>.</code>” and “<code>..</code>” are never matched, even by the pattern “<code>.*</code>”.</p>
<p>If the <code>markdirs</code> option is set, any directories that result from file name generation are marked with a trailing ‘<code>/</code>’.</p> <h3>Input/output redirection</h3>
<p>When a command is executed, its standard input, standard output and standard error (file descriptors 0, 1 and 2, respectively) are normally inherited from the shell. Three exceptions to this are commands in pipelines, for which standard input and/or standard output are those set up by the pipeline, asynchronous commands created when job control is disabled, for which standard input is initially set to /dev/null, and commands for which any of the following redirections have been specified:</p>
<dl> 
<dt>&gt;<var>file</var></dt> 
<dd>Standard output is redirected to <var>file</var>. If <var>file</var> does not exist, it is created; if it does exist, is a regular file, and the <code>noclobber</code> option is set, an error occurs; otherwise, the file is truncated. Note that this means the command <code>cmd &lt;foo &gt;foo</code> will open <var>foo</var> for reading and then truncate it when it opens it for writing, before <var>cmd</var> gets a chance to actually read <var>foo</var>.</dd> 
<dt>&gt;|<var>file</var></dt> 
<dd>Same as <code>&gt;</code>, except the file is truncated, even if the <code>noclobber</code> option is set.</dd> 
<dt>&gt;&gt;<var>file</var></dt> 
<dd>Same as <code>&gt;</code>, except if <var>file</var> exists it is appended to instead of being truncated. Also, the file is opened in append mode, so writes always go to the end of the file (see <a href="/docs/linux/man/2-open/">open</a>(2)).</dd> 
<dt>&lt;<var>file</var></dt> 
<dd>Standard input is redirected from <var>file</var>, which is opened for reading.</dd> 
<dt>&lt;&gt;<var>file</var></dt> 
<dd>Same as <code>&lt;</code>, except the file is opened for reading and writing.</dd> 
<dt>&lt;&lt;<var>marker</var></dt> 
<dd>After reading the command line containing this kind of redirection (called a “here document”), the shell copies lines from the command source into a temporary file until a line matching <var>marker</var> is read. When the command is executed, standard input is redirected from the temporary file. If <var>marker</var> contains no quoted characters, the contents of the temporary file are processed as if enclosed in double quotes each time the command is executed, so parameter, command and arithmetic substitutions are performed, along with backslash (‘<code>\</code>’) escapes for ‘<code>$</code>’, ‘<code>`</code>’, ‘<code>\</code>’ and “<code>\newline</code>”, but not for ‘<code>&quot;</code>’. If multiple here documents are used on the same command line, they are saved in order. <p>If no <var>marker</var> is given, the here document ends at the next <code>&lt;&lt;</code> and substitution will be performed. If <var>marker</var> is only a set of either single “<code>''</code>” or double ‘<code>&quot;&quot;</code>’ quotes with nothing in between, the here document ends at the next empty line and substitution will not be performed.</p> </dd> 
<dt>&lt;&lt;-<var>marker</var></dt> 
<dd>Same as <code>&lt;&lt;</code>, except leading tabs are stripped from lines in the here document.</dd> 
<dt>&lt;&lt;&lt;<var>word</var></dt> 
<dd>Same as <code>&lt;&lt;</code>, except that <var>word</var> <i>is</i> the here document. This is called a here string.</dd> 
<dt>&lt;&amp;<var>fd</var></dt> 
<dd>Standard input is duplicated from file descriptor <var>fd</var>. <var>fd</var> can be a single digit, indicating the number of an existing file descriptor; the letter ‘<code>p</code>’, indicating the file descriptor associated with the output of the current co-process; or the character ‘<code>-</code>’, indicating standard input is to be closed.</dd> 
<dt>&gt;&amp;<var>fd</var></dt> 
<dd>Same as <code>&lt;&amp;</code>, except the operation is done on standard output.</dd> 
<dt>&amp;&gt;<var>file</var></dt> 
<dd>Same as <code>&gt;</code><var>file 2&gt;&amp;1</var>. This is a deprecated (legacy) GNU <code>bash</code> extension supported by <code>mksh</code> which also supports the preceding explicit fd digit, for example, <code>3&amp;&gt;</code><var>file</var> is the same as <code>3&gt;</code><var>file 2&gt;&amp;3</var> in <code>mksh</code> but a syntax error in GNU <code>bash</code>.</dd> 
<dt>&amp;&gt;|<var>file</var>, &amp;&gt;&gt;<var>file</var>, &amp;&gt;&amp;<var>fd</var></dt> 
<dd>Same as <code>&gt;|</code><var>file</var>, <code>&gt;&gt;</code><var>file</var> or <code>&gt;&amp;</code><var>fd</var>, followed by <code>2&gt;&amp;1</code>, as above. These are <code>mksh</code> extensions.</dd>
</dl>
<p>In any of the above redirections, the file descriptor that is redirected (i.e. standard input or standard output) can be explicitly given by preceding the redirection with a single digit. Parameter, command and arithmetic substitutions, tilde substitutions, and, if the shell is interactive, file name generation are all performed on the <var>file</var>, <var>marker</var> and <var>fd</var> arguments of redirections. Note, however, that the results of any file name generation are only used if a single file is matched; if multiple files match, the word with the expanded file name generation characters is used. Note that in restricted shells, redirections which can create files cannot be used.</p>
<p>For simple-commands, redirections may appear anywhere in the command; for compound-commands (<code>if</code> statements, etc.), any redirections must appear at the end. Redirections are processed after pipelines are created and in the order they are given, so the following will print an error with a line number prepended to it:</p>

<p><code>$ cat /foo/bar 2&gt;&amp;1 &gt;/dev/null | pr -n -t</code></p>
<p>File descriptors created by I/O redirections are private to the shell.</p> <h3>Arithmetic expressions</h3>
<p>Integer arithmetic expressions can be used with the <code>let</code> command, inside $((...)) expressions, inside array references (e.g. <var>name</var>[<var>expr</var>]), as numeric arguments to the <code>test</code> command, and as the value of an assignment to an integer parameter. <i>Warning</i>: This also affects implicit conversion to integer, for example as done by the <code>let</code> command. <i>Never</i> use unchecked user input, e.g. from the environment (although the shell tracks import status and refuses to automatically coerce those), in arithmetic context!</p>
<p>Expressions are calculated using signed arithmetic and the <var>mksh_ari_t</var> type (a 32-bit signed integer), unless they begin with a sole ‘<code>#</code>’ character, in which case they use <var>mksh_uari_t</var> (a 32-bit unsigned integer).</p>
<p>Expressions may contain alpha-numeric parameter identifiers, array references and integer constants and may be combined with the following C operators (listed and grouped in increasing order of precedence):</p>
<p>Unary operators:</p> <pre>+ - ! ~ ++ --</pre> <p>Binary operators:</p> <pre>,
= += -= *= /= %= &lt;&lt;= &gt;&gt;= ^&lt;= ^&gt;= &amp;= ^= |=
||
&amp;&amp;
|
^
&amp;
== !=
&lt; &lt;= &gt; &gt;=
&lt;&lt; &gt;&gt; ^&lt; ^&gt;
+ -
* / %</pre> <p>Ternary operators:</p> <pre>?: (precedence is immediately higher than assignment)</pre> <p>Grouping operators:</p> <pre>( )</pre> <p>Integer constants and expressions are calculated using an exactly 32-bit wide, signed (two's complement) or unsigned, type with silent wraparound on integer overflow. Integer constants may be specified with arbitrary bases using the notation <var>base</var>#<var>number</var>, where <var>base</var> is a decimal integer specifying the base (up to 36), and <var>number</var> is a number in the specified base. Additionally, base-16 integers may be specified by prefixing with “<code>0x</code>” (case-insensitive) in all forms of arithmetic expressions, except as numeric arguments to the <code>test</code> built-in utility. Prefixing numbers with a sole digit zero (“<code>0</code>”) does not cause interpretation as octal (except in POSIX mode, as required by the standard), as that's unsafe. Prefixing with “<code>10#</code>” forces interpretation as decimal, even with leading zeros. An unset or empty parameter evaluates to 0 in integer context.</p>
<p>As a special <code>mksh</code> extension, numbers to the base of one are treated as either (8-bit transparent) ASCII or Universal Coded Character Set codepoints, depending on the shell's <code>utf8-mode</code> flag (current setting). The AT&amp;T UNIX <code>ksh93</code> syntax of “<code>'x'</code>” instead of “<code>1#x</code>” is also supported. Note that NUL bytes (integral value of zero) cannot be used. If ‘<code>x</code>’ isn't comprised of exactly one valid character, the behaviour is undefined (usually, the shell aborts with a parse error, but rarely, it succeeds, e.g. on the sequence C2 20); users of this feature (as opposed to <code>read</code> <code>-a</code>) must validate the input first. See CAVEATS for UTF-8 mode handling. Base-1 integers don't work well with a number of other shell features, such as reentry-safe output; use <code>print</code> <code>-A</code> or <code>read</code> <code>-a</code> if possible.</p>
<p>The operators are evaluated as follows:</p> <dl> 
<dt>unary +</dt> 
<dd>Result is the argument (included for completeness).</dd> 
<dt>unary -</dt> 
<dd>Negation.</dd> 
<dt>!</dt> 
<dd>Logical NOT; the result is 1 if argument is zero, 0 if not.</dd> 
<dt>~</dt> 
<dd>Arithmetic (bit-wise) NOT.</dd> 
<dt>++</dt> 
<dd>Increment; must be applied to a parameter (not a literal or other expression). The parameter is incremented by 1. When used as a prefix operator, the result is the incremented value of the parameter; when used as a postfix operator, the result is the original value of the parameter.</dd> 
<dt>--</dt> 
<dd>Similar to <code>++</code>, except the parameter is decremented by 1.</dd> 
<dt>,</dt> 
<dd>Separates two arithmetic expressions; the left-hand side is evaluated first, then the right. The result is the value of the expression on the right-hand side.</dd> 
<dt>=</dt> 
<dd>Assignment; the variable on the left is set to the value on the right.</dd> 
<dt>+= -= *= /= %= &lt;&lt;= &gt;&gt;= ^&lt;= ^&gt;= &amp;= ^= |=</dt> 
<dd>Assignment operators. ⟨<var>var</var>⟩⟨<var>op</var>⟩=⟨<var>expr</var>⟩ is the same as ⟨<var>var</var>⟩=⟨<var>var</var>⟩⟨<var>op</var>⟩⟨<var>expr</var>⟩, with any operator precedence in ⟨<var>expr</var>⟩ preserved. For example, “<code>var1 *= 5 + 3</code>” is the same as specifying “<code>var1 = var1 * (5 + 3)</code>”.</dd> 
<dt>||</dt> 
<dd>Logical OR; the result is 1 if either argument is non-zero, 0 if not. The right argument is evaluated only if the left argument is zero.</dd> 
<dt>&amp;&amp;</dt> 
<dd>Logical AND; the result is 1 if both arguments are non-zero, 0 if not. The right argument is evaluated only if the left argument is non-zero.</dd> 
<dt>|</dt> 
<dd>Arithmetic (bit-wise) OR.</dd> 
<dt>^</dt> 
<dd>Arithmetic (bit-wise) XOR (exclusive-OR).</dd> 
<dt>&amp;</dt> 
<dd>Arithmetic (bit-wise) AND.</dd> 
<dt>==</dt> 
<dd>Equal; the result is 1 if both arguments are equal, 0 if not.</dd> 
<dt>!=</dt> 
<dd>Not equal; the result is 0 if both arguments are equal, 1 if not.</dd> 
<dt>&lt;</dt> 
<dd>Less than; the result is 1 if the left argument is less than the right, 0 if not.</dd> 
<dt>&lt;= &gt; &gt;=</dt> 
<dd>Less than or equal, greater than, greater than or equal. See <code>&lt;</code>.</dd> 
<dt>&lt;&lt; &gt;&gt;</dt> 
<dd>Shift left (right); the result is the left argument with its bits arithmetically (signed operation) or logically (unsigned expression) shifted left (right) by the amount given in the right argument.</dd> 
<dt>^&lt; ^&gt;</dt> 
<dd>Rotate left (right); the result is similar to shift, except that the bits shifted out at one end are shifted in at the other end, instead of zero or sign bits.</dd> 
<dt>+ - * /</dt> 
<dd>Addition, subtraction, multiplication and division.</dd> 
<dt>%</dt> 
<dd>Remainder; the result is the symmetric remainder of the division of the left argument by the right. To get the mathematical modulus of “a <code>mod</code> b”, use the formula “(a % b + b) % b”.</dd> 
<dt>⟨<var>arg1</var>⟩?⟨<var>arg2</var>⟩:⟨<var>arg3</var>⟩</dt> 
<dd>If ⟨<var>arg1</var>⟩ is non-zero, the result is ⟨<var>arg2</var>⟩; otherwise the result is ⟨<var>arg3</var>⟩. The non-result argument is not evaluated.</dd>
</dl> <h3>Co-processes</h3>
<p>A co-process (which is a pipeline created with the “<code>|&amp;</code>” operator) is an asynchronous process that the shell can both write to (using <code>print</code> <code>-p</code>) and read from (using <code>read</code> <code>-p</code>). The input and output of the co-process can also be manipulated using <code>&gt;&amp;p</code> and <code>&lt;&amp;p</code> redirections, respectively. Once a co-process has been started, another can't be started until the co-process exits, or until the co-process's input has been redirected using an <code>exec</code> <var>n</var><code>&gt;&amp;p</code> redirection. If a co-process's input is redirected in this way, the next co-process to be started will share the output with the first co-process, unless the output of the initial co-process has been redirected using an <code>exec</code> <var>n</var><code>&lt;&amp;p</code> redirection.</p>
<p>Some notes concerning co-processes:</p>
<ul> <li>The only way to close the co-process's input (so the co-process reads an end-of-file) is to redirect the input to a numbered file descriptor and then close that file descriptor: <code>exec 3&gt;&amp;p; exec 3&gt;&amp;-</code></li> <li>In order for co-processes to share a common output, the shell must keep the write portion of the output pipe open. This means that end-of-file will not be detected until all co-processes sharing the co-process's output have exited (when they all exit, the shell closes its copy of the pipe). This can be avoided by redirecting the output to a numbered file descriptor (as this also causes the shell to close its copy). Note that this behaviour is slightly different from the original Korn shell which closes its copy of the write portion of the co-process output when the most recently started co-process (instead of when all sharing co-processes) exits.</li> <li><code>print</code> <code>-p</code> will ignore <code>SIGPIPE</code> signals during writes if the signal is not being trapped or ignored; the same is true if the co-process input has been duplicated to another file descriptor and <code>print</code> <code>-u</code><var>n</var> is used.</li>
</ul> <h3>Functions</h3>
<p>Functions are defined using either Korn shell <code>function</code> <var>function-name</var> syntax or the Bourne/POSIX shell <var>function-name</var>() syntax (see below for the difference between the two forms). Functions are like <code>.‐scripts</code> (i.e. scripts sourced using the “<code>.</code>” built-in) in that they are executed in the current environment. However, unlike <code>.‐scripts</code>, shell arguments (i.e. positional parameters $1, $2, etc.) are never visible inside them. When the shell is determining the location of a command, functions are searched after special built-in commands, before builtins and the <code>PATH</code> is searched.</p>
<p>An existing function may be deleted using <code>unset</code> <code>-f</code> <var>function-name</var>. A list of functions can be obtained using <code>typeset +f</code> and the function definitions can be listed using <code>typeset</code> <code>-f</code>. The <code>autoload</code> command (which is an alias for <code>typeset</code> <code>-fu</code>) may be used to create undefined functions: when an undefined function is executed, the shell searches the path specified in the <code>FPATH</code> parameter for a file with the same name as the function which, if found, is read and executed. If after executing the file the named function is found to be defined, the function is executed; otherwise, the normal command search is continued (i.e. the shell searches the regular built-in command table and <code>PATH</code>). Note that if a command is not found using <code>PATH</code>, an attempt is made to autoload a function using <code>FPATH</code> (this is an undocumented feature of the original Korn shell).</p>
<p>Functions can have two attributes, “trace” and “export”, which can be set with <code>typeset</code> <code>-ft</code> and <code>typeset</code> <code>-fx</code>, respectively. When a traced function is executed, the shell's <code>xtrace</code> option is turned on for the function's duration. The “export” attribute of functions is currently not used.</p>
<p>Since functions are executed in the current shell environment, parameter assignments made inside functions are visible after the function completes. If this is not the desired effect, the <code>typeset</code> command can be used inside a function to create a local parameter. Note that AT&amp;T UNIX <code>ksh93</code> uses static scoping (one global scope, one local scope per function) and allows local variables only on Korn style functions, whereas <code>mksh</code> uses dynamic scoping (nested scopes of varying locality). Note that special parameters (e.g. <code>$$</code>, <code>$!</code>) can't be scoped in this way.</p>
<p>The exit status of a function is that of the last command executed in the function. A function can be made to finish immediately using the <code>return</code> command; this may also be used to explicitly specify the exit status. Note that when called in a subshell, <code>return</code> will only exit that subshell and will not cause the original shell to exit a running function (see the <code>while</code><code>...</code><code>read</code> loop FAQ).</p>
<p>Functions defined with the <code>function</code> reserved word are treated differently in the following ways from functions defined with the <code>()</code> notation:</p>
<ul> <li>The $0 parameter is set to the name of the function (Bourne-style functions leave $0 untouched).</li> <li><code>OPTIND</code> is saved/reset and restored on entry and exit from the function so <code>getopts</code> can be used properly both inside and outside the function (Bourne-style functions leave <code>OPTIND</code> untouched, so using <code>getopts</code> inside a function interferes with using <code>getopts</code> outside the function).</li> <li>Shell options (<code>set</code> <code>-o</code>) except <code>-p</code> (<code>-o</code> <code>privileged</code>) have local scope, i.e. changes inside a function are reset upon its exit.</li>
</ul>
<p>In the future, the following differences may also be added:</p>
<ul> <li>A separate trap/signal environment will be used during the execution of functions. This will mean that traps set inside a function will not affect the shell's traps and signals that are not ignored in the shell (but may be trapped) will have their default effect in a function.</li> <li>The EXIT trap, if set in a function, will be executed after the function returns.</li>
</ul> <h3>Command execution</h3>
<p>After evaluation of command-line arguments, redirections and parameter assignments, the type of command is determined: a special built-in command, a function, a normal builtin or the name of a file to execute found using the <code>PATH</code> parameter. The checks are made in the above order. Special built-in commands differ from other commands in that the <code>PATH</code> parameter is not used to find them, an error during their execution can cause a non-interactive shell to exit, and parameter assignments that are specified before the command are kept after the command completes. Regular built-in commands are different only in that the <code>PATH</code> parameter is not used to find them.</p>
<p>POSIX special built-in utilities:</p>
<p><code>.</code>, <code>:</code>, <code>break</code>, <code>continue</code>, <code>eval</code>, <code>exec</code>, <code>exit</code>, <code>export</code>, <code>readonly</code>, <code>return</code>, <code>set</code>, <code>shift</code>, <code>times</code>, <code>trap</code>, <code>unset</code></p>
<p>Additional <code>mksh</code> commands keeping assignments:</p>
<p><code>source</code>, <code>typeset</code></p>
<p>All other builtins are not special; these are at least:</p>
<p><code>[</code>, <code>alias</code>, <code>bg</code>, <code>bind</code>, <code>builtin</code>, <code>cd</code>, <code>command</code>, <code>echo</code>, <code>false</code>, <code>fc</code>, <code>fg</code>, <code>getopts</code>, <code>jobs</code>, <code>kill</code>, <code>let</code>, <code>print</code>, <code>pwd</code>, <code>read</code>, <code>realpath</code>, <code>rename</code>, <code>suspend</code>, <code>test</code>, <code>true</code>, <code>ulimit</code>, <code>umask</code>, <code>unalias</code>, <code>wait</code>, <code>whence</code></p>
<p>Once the type of command has been determined, any command-line parameter assignments are performed and exported for the duration of the command.</p>
<p>The following describes the special and regular built-in commands and builtin-like reserved words, as well as some optional utilities:</p>

<dl> 
<dt><code>.</code> <var>file</var> [<var>arg ...</var>]</dt> 
<dd>(keeps assignments, special) This is called the “dot” command. Execute the commands in <var>file</var> in the current environment. The file is searched for in the directories of <code>PATH</code>. If arguments are given, the positional parameters may be used to access them while <var>file</var> is being executed. If no arguments are given, the positional parameters are those of the environment the command is used in.  </dd> 
<dt><code>:</code> [<var>...</var>]</dt> 
<dd>(keeps assignments, special) The null command. <br/> Exit status is set to zero.  </dd> 
<dt><code>Lb64decode</code> [<var>string</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Decode <var>string</var> or standard input to binary.  </dd> 
<dt><code>Lb64encode</code> [<var>string</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Encode <var>string</var> or standard input as base64.  </dd> 
<dt><code>Lbafh_init</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>Lbafh_add</code> [<var>string</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>Lbafh_finish</code></dt> 
<dd>(<code>dot.mkshrc</code> functions) Implement the Better Avalance for Jenkins Hash (IV=1). This is the same hash <code>mksh</code> currently uses internally. After calling <code>Lbafh_init</code>, call <code>Lbafh_add</code> multiple times until all input is read, then call <code>Lbafh_finish</code>, which writes the result to the unsigned integer <var>Lbafh_v</var> variable for your consumption.  </dd> 
<dt><code>Lstripcom</code> [<var>file ...</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Same as <a href="/docs/linux/man/1-cat/">cat</a>(1) but strips any empty lines and comments (from any ‘#’ character onwards, no escapes) and reduces any amount of whitespace to one space character.  </dd> 
<dt><code>[</code> <var>expression</var> <code>]</code></dt> 
<dd>(regular) See <code>test</code>.  </dd> 
<dt><code>alias</code> [<code>-d</code> | <code>-t</code> [<code>-r</code>] | <code>-+x</code>] [<code>-p</code>] [<code>+</code>] [<var>name</var>[=<var>value</var>] <var>...</var>]</dt> 
<dd>(regular) Without arguments, <code>alias</code> lists all aliases. For any name without a value, the existing alias is listed. Any name with a value defines an alias; see Aliases above. <code>[][A-Za-z0-9_!%+,.@:-]</code> are valid in names, except they may not begin with a plus or hyphen-minus, and <code>[[</code> is not a valid alias name. <p>When listing aliases, one of two formats is used. Normally, aliases are listed as <var>name</var>=<var>value</var>, where <var>value</var> is quoted as necessary. If options were preceded with ‘<code>+</code>’, or a lone ‘<code>+</code>’ is given on the command line, only <var>name</var> is printed.</p> <p>The <code>-d</code> option causes directory aliases which are used in tilde expansion to be listed or set (see Tilde expansion above).</p> <p>With <code>-p</code>, each alias is listed with the string “<code>alias </code>” prefixed.</p> <p>The <code>-t</code> option indicates that tracked aliases are to be listed/set (values given with the command are ignored for tracked aliases).</p> <p>The <code>-r</code> option indicates that all tracked aliases are to be reset.</p> <p>The <code>-x</code> option sets (<code>+x</code> clears) the export attribute of an alias, or, if no names are given, lists the aliases with the export attribute (exporting an alias has no effect).</p>  </dd> 
<dt><code>autoload</code></dt> 
<dd>(built-in alias) See Functions above.  </dd> 
<dt><code>bg</code> [<var>job ...</var>]</dt> 
<dd>(regular, needs job control) Resume the specified stopped job(s) in the background. If no jobs are specified, <code>%+</code> is assumed. See Job control below for more information.  </dd> 
<dt><code>bind</code> <code>-l</code></dt> 
<dd>(regular) The names of editing commands strings can be bound to are listed. See Emacs editing mode for more information.  </dd> 
<dt><code>bind</code> [<var>string ...</var>]</dt> 
<dd>The current bindings, for <var>string</var>, if given, else all, are listed. <i>Note:</i> Default prefix bindings (1=Esc, 2=^X, 3=NUL) assumed.  </dd> 
<dt><code>bind</code> <var>string</var>=[<var>editing-command</var>] [<var>...</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>bind</code> <code>-m</code> <var>string</var>=<var>substitute</var> [<var>...</var>]</dt> 
<dd>To <var>string</var>, which should consist of a control character optionally preceded by one of the three prefix characters and optionally succeeded by a tilde character, the <var>editing-command</var> is bound so that future input of the <var>string</var> will immediately invoke that editing command. If a tilde postfix is given, a tilde trailing the control character is ignored. If <code>-m</code> (macro) is given, future input of the <var>string</var> will be replaced by the given NUL-terminated <var>substitute</var> string, wherein prefix/control/tilde characters mapped to editing commands (but not those mapped to other macros) will be processed. <p>The entire argument may be written using extended caret notation: ^<code>Z</code> represents Ctrl-<code>Z</code>; ^<code>+Z</code> represents UTF-8 Meta-Ctrl-<code>Z</code>, and both ^<code>!Z</code> and \x<code>9A</code> represent ASCII Meta-Ctrl-<code>Z</code>. Otherwise, a backslash escapes the next character, removing the special meaning from backslashes, carets and (for the <var>string</var> part) equals signs. (<i>These</i> backslashes obviously must be quoted for the shell.) Note that, although only three prefix characters (usually Esc, ^X and NUL) are usable, some multi-character sequences can be supported.</p>  </dd> 
<dt><code>break</code> [<var>level</var>]</dt> 
<dd>(keeps assignments, special) Exit the <var>level</var>th inner-most <code>for</code>, <code>select</code>, <code>until</code> or <code>while</code> loop. <var>level</var> defaults to 1.  </dd> 
<dt><code>builtin</code> [<code>--</code>] <var>command</var> [<var>arg ...</var>]</dt> 
<dd>(regular) Execute the built-in command <var>command</var>.  </dd> 
<dt><code>\builtin</code> <var>command</var> [<var>arg ...</var>]</dt> 
<dd>(regular, decl-forwarder) Same as <code>builtin</code>. Additionally acts as declaration utility forwarder, i.e. this is a declaration utility (see Tilde expansion) iff <var>command</var> is a declaration utility.  </dd> 
<dt><code>cd</code> [<code>-L</code>] [<var>dir</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>cd</code> <code>-P</code> [<code>-e</code>] [<var>dir</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>chdir</code> [<code>-eLP</code>] [<var>dir</var>]</dt> 
<dd>(regular) Set the working directory to <var>dir</var>. If the parameter <code>CDPATH</code> is set, it lists the search path for the directory containing <var>dir</var>. An unset or empty path means the current directory. If <var>dir</var> is found in any component of the <code>CDPATH</code> search path other than an unset or empty path, the name of the new working directory will be written to standard output. If <var>dir</var> is missing, the home directory <code>HOME</code> is used. If <var>dir</var> is “<code>-</code>”, the previous working directory is used (see the <code>OLDPWD</code> parameter). <p>If the <code>-L</code> option (logical path) is used or if the <code>physical</code> option isn't set (see the <code>set</code> command below), references to “<code>..</code>” in <var>dir</var> are relative to the path used to get to the directory. If the <code>-P</code> option (physical path) is used or if the <code>physical</code> option is set, “<code>..</code>” is relative to the filesystem directory tree. The <code>PWD</code> and <code>OLDPWD</code> parameters are updated to reflect the current and old working directory, respectively. If the <code>-e</code> option is set for physical filesystem traversal and <code>PWD</code> could not be set, the exit code is 1; greater than 1 if an error occurred, 0 otherwise.</p>  </dd> 
<dt><code>cd</code> [<code>-eLP</code>] <var>old new</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>chdir</code> [<code>-eLP</code>] <var>old new</var></dt> 
<dd>(regular) The string <var>new</var> is substituted for <var>old</var> in the current directory, and the shell attempts to change to the new directory.  </dd> 
<dt><code>cls</code></dt> 
<dd>(<code>dot.mkshrc</code> alias) Reinitialise the display (hard reset).  </dd> 
<dt><code>command</code> [<code>-pVv</code>] <var>cmd</var> [<var>arg ...</var>]</dt> 
<dd>(regular, decl-forwarder) If neither the <code>-v</code> nor <code>-V</code> option is given, <var>cmd</var> is executed exactly as if <code>command</code> had not been specified, with two exceptions: firstly, <var>cmd</var> cannot be a shell function; and secondly, special built-in commands lose their specialness (i.e. redirection and utility errors do not cause the shell to exit, and command assignments are not permanent). <p>If the <code>-p</code> option is given, a default search path, whose actual value is system-dependent, is used instead of the current <code>PATH</code>.</p> <p>If the <code>-v</code> option is given, instead of executing <var>cmd</var>, information about what would be executed is given for each argument. For builtins, functions and keywords, their names are simply printed; for aliases, a command that defines them is printed; for utilities found by searching the <code>PATH</code> parameter, the full path of the command is printed. If no command is found (i.e. the path search fails), nothing is printed and <code>command</code> exits with a non-zero status. The <code>-V</code> option is like the <code>-v</code> option, but more verbose.</p>  </dd> 
<dt><code>continue</code> [<var>level</var>]</dt> 
<dd>(keeps assignments, special) Jumps to the beginning of the <var>level</var>th inner-most <code>for</code>, <code>select</code>, <code>until</code> or <code>while</code> loop. <var>level</var> defaults to 1.  </dd> 
<dt><code>dirs</code> [<code>-lnv</code>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Print the directory stack. <code>-l</code> causes tilde expansion to occur in the output. <code>-n</code> causes line wrapping before 80 columns, whereas <code>-v</code> causes numbered vertical output.  </dd> 
<dt><code>doch</code></dt> 
<dd>(<code>dot.mkshrc</code> alias) Execute the last command with <a href="/docs/linux/man/8-sudo/">sudo</a>(8).  </dd> 
<dt><code>echo</code> [<code>-Een</code>] [<var>arg ...</var>]</dt> 
<dd>(regular) <i>Warning:</i> this utility is not portable; use the standard Korn shell built-in utility <code>print</code> in new code instead. <p>Print arguments, separated by spaces, followed by a newline, to standard output. The newline is suppressed if any of the arguments contain the backslash sequence “<code>\c</code>”. See the <code>print</code> command below for a list of other backslash sequences that are recognised.</p> <p>The options are provided for compatibility with BSD shell scripts. The <code>-E</code> option suppresses backslash interpretation, <code>-e</code> enables it (normally default), <code>-n</code> suppresses the trailing newline, and anything else causes the word to be printed as argument instead.</p> <p>If the <code>posix</code> or <code>sh</code> option is set or this is a direct builtin call or <code>print</code> <code>-R</code>, only the first argument is treated as an option, and only if it is exactly “<code>-n</code>”. Backslash interpretation is disabled.</p>  </dd> 
<dt><code>enable</code> [<code>-anps</code>] [<var>name ...</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Hide and unhide built-in utilities, aliases and functions and those defined in <code>dot.mkshrc</code>. <p>If no <var>name</var> is given or the <code>-p</code> option is used, builtins are printed (behind the string “<code>enable </code>”, followed by “<code>-n </code>” if the builtin is currently disabled), otherwise, they are disabled (if <code>-n</code> is given) or re-enabled.</p> <p>When printing, only enabled builtins are printed by default; the <code>-a</code> options prints all builtins, while <code>-n</code> prints only disabled builtins instead; <code>-s</code> limits the list to POSIX special builtins.</p>  </dd> 
<dt><code>eval</code> <var>command ...</var></dt> 
<dd>(keeps assignments, special) The arguments are concatenated, with a space between each, to form a single string which the shell then parses and executes in the current execution environment.  </dd> 
<dt><code>exec</code> [<code>-a</code> <var>argv0</var>] [<code>-c</code>] [<var>command</var> [<var>arg ...</var>]]</dt> 
<dd>(keeps assignments, special) The command (with arguments) is executed without forking, fully replacing the shell process; this is absolute, i.e. <code>exec</code> never returns, even if the <var>command</var> is not found. The <code>-a</code> option permits setting a different <code>argv[0]</code> value, and <code>-c</code> clears the environment before executing the child process, except for the <code>_</code> parameter and direct assignments. <p>In POSIX mode, a failed <code>exec</code> <i>does</i> return to an interactive shell prompt. Note that the execution environment may still contain traces of the attempt to pass control and is not fully restored.</p> <p>If no command is given except for I/O redirection, the I/O redirection is permanent and the shell is not replaced. Any file descriptors greater than 2 which are opened or <a href="/docs/linux/man/2-dup/">dup</a>(2)'d in this way are not made available to other executed commands (i.e. commands that are not built-in to the shell). Note that the Bourne shell differs here; it does pass these file descriptors on.</p>  </dd> 
<dt><code>exit</code> [<var>status</var>]</dt> 
<dd>(keeps assignments, special) The shell or subshell exits with the specified errorlevel (or the current value of the <var>$?</var> parameter).  </dd> 
<dt><code>export</code> [<code>-p</code>] [<var>parameter</var>[=<var>value</var>]]</dt> 
<dd>(keeps assignments, special, decl-util) Sets the export attribute of the named parameters. Exported parameters are passed in the environment to executed commands. If values are specified, the named parameters are also assigned. This is a declaration utility. <p>If no parameters are specified, all parameters with the export attribute set are printed one per line: either their names, or, if a “<code>-</code>” with no option letter is specified, name=value pairs, or, with the <code>-p</code> option, <code>export</code> commands suitable for re-entry.</p>  </dd> 
<dt><code>extproc</code></dt> 
<dd>(OS/2) Null command required for shebang-like functionality.  </dd> 
<dt><code>false</code></dt> 
<dd>(regular) A command that exits with a non-zero status.  </dd> 
<dt><code>fc</code> [<code>-e</code> <var>editor</var> | <code>-l</code> [<code>-n</code>]] [<code>-r</code>] [<var>first</var> [<var>last</var>]]</dt> 
<dd>(regular) <var>first</var> and <var>last</var> select commands from the history. Commands can be selected by history number (negative numbers go backwards from the current, most recent, line) or a string specifying the most recent command starting with that string. The <code>-l</code> option lists the command on standard output, and <code>-n</code> inhibits the default command numbers. The <code>-r</code> option reverses the order of the list. Without <code>-l</code>, the selected commands are edited by the editor specified with the <code>-e</code> option or, if no <code>-e</code> is specified, the editor specified by the <code>FCEDIT</code> parameter (if this parameter is not set, /bin/ed is used), and the result is executed by the shell.  </dd> 
<dt><code>fc</code> <code>-e -</code> | <code>-s</code> [<code>-g</code>] [<var>old</var>=<var>new</var>] [<var>prefix</var>]</dt> 
<dd>(regular) Re-execute the selected command (the previous command by default) after performing the optional substitution of <var>old</var> with <var>new</var>. If <code>-g</code> is specified, all occurrences of <var>old</var> are replaced with <var>new</var>. The meaning of <code>-e -</code> and <code>-s</code> is identical: re-execute the selected command without invoking an editor. This command is usually accessed with the predefined: <code>alias r='fc -e -'</code>  </dd> 
<dt><code>fg</code> [<var>job ...</var>]</dt> 
<dd>(regular, needs job control) Resume the specified job(s) in the foreground. If no jobs are specified, <code>%+</code> is assumed. <br/> See Job control below for more information.  </dd> 
<dt><code>functions</code> [<var>name ...</var>]</dt> 
<dd>(built-in alias) Display the function definition commands corresponding to the listed, or all defined, functions.  </dd> 
<dt><code>getopts</code> <var>optstring name</var> [<var>arg ...</var>]</dt> 
<dd>(regular) Used by shell procedures to parse the specified arguments (or positional parameters, if no arguments are given) and to check for legal options. Options that do not take arguments may be grouped in a single argument. If an option takes an argument and the option character is not the last character of the word it is found in, the remainder of the word is taken to be the option's argument; otherwise, the next word is the option's argument. <p><var>optstring</var> contains the option letters to be recognised. If a letter is followed by a colon, the option takes an argument.</p> <p>Each time <code>getopts</code> is invoked, it places the next option in the shell parameter <var>name</var>. If the option was introduced with a ‘<code>+</code>’, the character placed in <var>name</var> is prefixed with a ‘<code>+</code>’. If the option takes an argument, it is placed in the shell parameter <code>OPTARG.</code></p> <p>When an illegal option or a missing option argument is encountered, a question mark or a colon is placed in <var>name</var> (indicating an illegal option or missing argument, respectively) and <code>OPTARG</code> is set to the option letter that caused the problem. Furthermore, unless <var>optstring</var> begins with a colon, a question mark is placed in <var>name</var>, <code>OPTARG</code> is unset and a diagnostic is shown on standard error.</p> <p><code>getopts</code> records the index of the argument to be processed by the next call in <code>OPTIND</code>. When the end of the options is encountered, <code>getopts</code> returns a non-zero exit status. Options end at the first argument that does not start with a ‘<code>-</code>’ (non-option argument) or when a “<code>--</code>” argument is encountered.</p> <p>Option parsing can be reset by setting <code>OPTIND</code> to 1 (this is done automatically whenever the shell or a shell procedure is invoked).</p> <p><i>Warning:</i> Changing the value of the shell parameter <code>OPTIND</code> to a value other than 1 or parsing different sets of arguments without resetting <code>OPTIND</code> may lead to unexpected results.</p>  </dd> 
<dt><code>hash</code> [<code>-r</code>] [<var>name ...</var>]</dt> 
<dd>(built-in alias) Without arguments, any hashed executable command paths are listed. The <code>-r</code> option causes all hashed commands to be removed from the cache. Each <var>name</var> is searched as if it were a command name and added to the cache if it is an executable command.  </dd> 
<dt><code>hd</code> [<var>file ...</var>]</dt> 
<dd>(<code>dot.mkshrc</code> alias or function) Hexdump stdin or arguments legibly.  </dd> 
<dt><code>history</code> [<code>-nr</code>] [<var>first</var> [<var>last</var>]]</dt> 
<dd>(built-in alias) Same as <code>fc</code> <code>-l</code> (see above).  </dd> 
<dt><code>integer</code> [flags] [<var>name</var>[=<var>value</var>] <var>...</var>]</dt> 
<dd>(built-in alias) Same as <code>typeset</code> <code>-i</code> (see below).  </dd> 
<dt><code>jobs</code> [<code>-lnp</code>] [<var>job ...</var>]</dt> 
<dd>(regular) Display information about the specified job(s); if no jobs are specified, all jobs are displayed. The <code>-n</code> option causes information to be displayed only for jobs that have changed state since the last notification. If the <code>-l</code> option is used, the process ID of each process in a job is also listed. The <code>-p</code> option causes only the process group of each job to be printed. See Job control below for the format of <var>job</var> and the displayed job.  </dd> 
<dt><code>kill</code> [<code>-s</code> <var>signame</var> | -<var>signum</var> | -<var>signame</var>] { <var>job</var> | <var>pid</var> | <var>pgrp</var> } <var>...</var></dt> 
<dd>(regular) Send the specified signal to the specified jobs, process IDs or process groups. If no signal is specified, the <code>TERM</code> signal is sent. If a job is specified, the signal is sent to the job's process group. See Job control below for the format of <var>job</var>.  </dd> 
<dt><code>kill</code> <code>-l</code> [<var>exit-status ...</var>]</dt> 
<dd>(regular) Print the signal name corresponding to <var>exit-status</var>. If no arguments are specified, a list of all the signals with their numbers and a short description of each are printed.  </dd> 
<dt><code>let</code> [<var>expression ...</var>]</dt> 
<dd>(regular) Each expression is evaluated (see Arithmetic expressions above). If all expressions evaluate successfully, the exit status is 0 (1) if the last expression evaluated to non-zero (zero). If an error occurs during the parsing or evaluation of an expression, the exit status is greater than 1. Since expressions may need to be quoted, <code>((</code> <var>expr</var> <code>))</code> is syntactic sugar for: <p><code>{ \\builtin let '<var>expr</var><code>'; }</code></code></p>  </dd> 
<dt><code>local</code> [flags] [<var>name</var>[=<var>value</var>] <var>...</var>]</dt> 
<dd>(built-in alias) Same as <code>typeset</code> (see below).  </dd> 
<dt><code>mknod</code> [<code>-m</code> <var>mode</var>] <var>name</var> <code>b|c</code> <var>major minor</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>mknod</code> [<code>-m</code> <var>mode</var>] <var>name</var> <code>p</code></dt> 
<dd>(optional) Create a device special file. The file type may be one of <code>b</code> (block type device), <code>c</code> (character type device) or <code>p</code> (named pipe, FIFO). The file created may be modified according to its <var>mode</var> (via the <code>-m</code> option), <var>major</var> (major device number), and <var>minor</var> (minor device number). This is not normally part of <code>mksh</code>; however, distributors may have added this as builtin as a speed hack.  </dd> 
<dt><code>nameref</code> [flags] [<var>name</var>[=<var>value</var>] <var>...</var>]</dt> 
<dd>(built-in alias) Same as <code>typeset</code> <code>-n</code> (see below).  </dd> 
<dt><code>popd</code> [<code>-lnv</code>] [<code>+</code><var>n</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Pops the directory stack and returns to the new top directory. The flags are as in <code>dirs</code> (see above). A numeric argument <code>+</code><var>n</var> selects the entry in the stack to discard.  </dd> 
<dt><code>print</code> [<code>-AcelNnprsu</code>[<var>n</var>] | <code>-R</code> [<code>-n</code>]] [<var>argument ...</var>]</dt> 
<dd>(regular) Print the specified argument(s) on the standard output, separated by spaces, terminated with a newline. The escapes mentioned in Backslash expansion above, as well as “<code>\c</code>”, which is equivalent to using the <code>-n</code> option, are interpreted. <p>The options are as follows:</p> <dl> 
<dt><code>-A</code></dt> 
<dd>Each <var>argument</var> is arithmetically evaluated; the character corresponding to the resulting value is printed. Empty <var>argument</var>s separate input words. No backslash expansion.</dd> 
<dt><code>-c</code></dt> 
<dd>The output is printed columnised, top to bottom then left to right, similar to how tab completion (control character escaping excepted), the <code>kill</code> <code>-l</code> built-in utility, the <code>select</code> statement and the rs(1) utility do.</dd> 
<dt><code>-e</code></dt> 
<dd>Restore backslash expansion after a previous <code>-r</code>.</dd> 
<dt><code>-l</code></dt> 
<dd>Change the output word separator to newline.</dd> 
<dt><code>-N</code></dt> 
<dd>Change the output word and line separator to ASCII NUL.</dd> 
<dt><code>-n</code></dt> 
<dd>Do not print the trailing line separator.</dd> 
<dt><code>-p</code></dt> 
<dd>Print to the co-process (see Co-processes above).</dd> 
<dt><code>-r</code></dt> 
<dd>Inhibit backslash expansion.</dd> 
<dt><code>-s</code></dt> 
<dd>Print to the history file instead of standard output.</dd> 
<dt><code>-u</code>[<var>n</var>]</dt> 
<dd>Print to the file descriptor <var>n</var> (defaults to 1 if omitted) instead of standard output.</dd> </dl> <p>The <code>-R</code> option mostly emulates the BSD <a href="/docs/linux/man/1-echo/">echo</a>(1) command which does not expand backslashes and interprets its first argument as option only if it is exactly “<code>-n</code>” (to suppress the trailing newline).</p>  </dd> 
<dt><code>printf</code> <var>format</var> [<var>arguments ...</var>]</dt> 
<dd>(optional, defer always) If compiled in, format and print the arguments, supporting the bare POSIX-mandated minimum. If an external utility of the same name is found, it is deferred to, unless run as direct builtin call or from the <code>builtin</code> utility.  </dd> 
<dt><code>pushd</code> [<code>-lnv</code>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Rotate the top two elements of the directory stack. The options are the same as for <code>dirs</code> (see above), and <code>pushd</code> changes to the topmost directory stack entry after acting.  </dd> 
<dt><code>pushd</code> [<code>-lnv</code>] <code>+</code><var>n</var></dt> 
<dd>(<code>dot.mkshrc</code> function) Rotate the element number <var>n</var> to the top.  </dd> 
<dt><code>pushd</code> [<code>-lnv</code>] <var>name</var></dt> 
<dd>(<code>dot.mkshrc</code> function) Push <var>name</var> on top of the stack.  </dd> 
<dt><code>pwd</code> [<code>-LP</code>]</dt> 
<dd>(regular) Print the present working directory. If no options are given, <code>pwd</code> behaves as if the <code>-P</code> option (print physical path) was used if the <code>physical</code> shell option is set, the <code>-L</code> option (print logical path) otherwise. The logical path is the path used to <code>cd</code> to the current directory; the physical path is determined from the filesystem (by following “<code>..</code>” directories to the root directory).  </dd> 
<dt><code>r</code> [<code>-g</code>] [<var>old</var>=<var>new</var>] [<var>prefix</var>]</dt> 
<dd>(built-in alias) Same as <code>fc</code> <code>-e</code> <code>-</code> (see above).  </dd> 
<dt><code>read</code> [<code>-A</code> | <code>-a</code>] [<code>-d</code> <var>x</var>] [<code>-N</code> <var>z</var> | <code>-n</code> <var>z</var>] [<code>-p</code> | <code>-u</code>[<var>n</var>]] [<code>-t</code> <var>n</var>] [<code>-rs</code>] [<var>p ...</var>]</dt> 
<dd>(regular) Reads a line of input, separates the input into fields using the <code>IFS</code> parameter (see Substitution above) or other specified means, and assigns each field to the specified parameters <var>p</var>. If no parameters are specified, the <code>REPLY</code> parameter is used to store the result. If there are more parameters than fields, the extra parameters are set to the empty string or 0; if there are more fields than parameters, the last parameter is assigned the remaining fields (including the word separators). <p>The options are as follows:</p> <dl> 
<dt><code>-A</code></dt> 
<dd>Store the result into the parameter <var>p</var> (or <code>REPLY</code>) as array of words. Only no or one parameter is accepted.</dd> 
<dt><code>-a</code></dt> 
<dd>Store the result, without applying IFS word splitting, into the parameter <var>p</var> (or <code>REPLY</code>) as array of characters (wide characters if the <code>utf8-mode</code> option is enacted, octets otherwise); the codepoints are encoded as decimal numbers by default. Only no or one parameter is accepted.</dd> 
<dt><code>-d</code> <var>x</var></dt> 
<dd>Use the first byte of <var>x</var>, <code>NUL</code> if empty, instead of the ASCII newline character to delimit input lines.</dd> 
<dt><code>-N</code> <var>z</var></dt> 
<dd>Instead of reading till end-of-line, read exactly <var>z</var> bytes. Upon EOF, a partial read is returned with exit status 1. After timeout, a partial read is returned with an exit status as if <code>SIGALRM</code> were caught.</dd> 
<dt><code>-n</code> <var>z</var></dt> 
<dd>Instead of reading till end-of-line, read up to <var>z</var> bytes but return as soon as any bytes are read, e.g. from a slow terminal device, or if EOF or a timeout occurs.</dd> 
<dt><code>-p</code></dt> 
<dd>Read from the currently active co-process (see Co-processes above for details) instead of from a file descriptor.</dd> 
<dt><code>-u</code>[<var>n</var>]</dt> 
<dd>Read from the file descriptor number <var>n</var> (defaults to 0, i.e. standard input). <br/> The argument must immediately follow the option character.</dd> 
<dt><code>-t</code> <var>n</var></dt> 
<dd>Interrupt reading after <var>n</var> seconds (specified as positive decimal value with an optional fractional part). The exit status of <code>read</code> is the same as if <code>SIGALRM</code> were caught if the timeout occurred, but partial reads may still be returned.</dd> 
<dt><code>-r</code></dt> 
<dd>Normally, <code>read</code> strips backslash-newline sequences and any remaining backslashes from input. This option enables raw mode, in which backslashes are retained and ignored.</dd> 
<dt><code>-s</code></dt> 
<dd>The input line is saved to the history.</dd> </dl> <p>If the input is a terminal, both the <code>-N</code> and <code>-n</code> options set it into raw mode; they read an entire file if -1 is passed as <var>z</var> argument.</p> <p>The first parameter may have a question mark and a string appended to it, in which case the string is used as a prompt (printed to standard error before any input is read) if the input is a <a href="/docs/linux/man/4-tty/">tty</a>(4) (e.g. <code>read nfoo?'number of foos: '</code>).</p> <p>If no input is read or a timeout occurred, <code>read</code> exits with a non-zero status.</p>  </dd> 
<dt><code>readonly</code> [<code>-p</code>] [<var>parameter</var>[=<var>value</var>] <var>...</var>]</dt> 
<dd>(keeps assignments, special, decl-util) Sets the read-only attribute of the named parameters. If values are given, parameters are assigned these before disallowing writes. Once a parameter is made read-only, it cannot be unset and its value cannot be changed. <p>If no parameters are specified, the names of all parameters with the read-only attribute are printed one per line, unless the <code>-p</code> option is used, in which case <code>readonly</code> commands defining all read-only parameters, including their values, are printed.</p>  </dd> 
<dt><code>realpath</code> [<code>--</code>] <var>name</var></dt> 
<dd>(defer with flags) Resolves an absolute pathname corresponding to <var>name</var>. If the resolved pathname either exists or can be created immediately, <code>realpath</code> returns 0 and prints the resolved pathname, otherwise or if an error occurs, it issues a diagnostic and returns nonzero. If <var>name</var> ends with a slash (‘<code>/</code>’), resolving to an extant non-directory is also treated as error.  </dd> 
<dt><code>rename</code> [<code>--</code>] <var>from to</var></dt> 
<dd>(defer always, needs <a href="/docs/linux/man/2-rename/">rename</a>(2)) Renames the file <var>from</var> to <var>to</var>. Both pathnames must be on the same device. Intended for emergency situations (where /bin/mv becomes unusable); thin syscall wrapper.  </dd> 
<dt><code>return</code> [<var>status</var>]</dt> 
<dd>(keeps assignments, special) Returns from a function or <code>.</code> script with errorlevel <var>status</var>. If no <var>status</var> is given, the exit status of the last executed command is used. If used outside of a function or <code>.</code> script, it has the same effect as <code>exit</code>. Note that <code>mksh</code> treats both profile and <code>ENV</code> files as <code>.</code> scripts, while the original Korn shell only treated profiles as <code>.</code> scripts.  </dd> 
<dt><code>rot13</code></dt> 
<dd>(<code>dot.mkshrc</code> alias) ROT13-encrypts/-decrypts stdin to stdout.  </dd> 
<dt><code>set</code> [<code>-+abCefhkmnpsUuvXx</code>] [<code>-+o</code> <var>option</var>] [<code>-+A</code> <var>name</var>] [<code>--</code>] [<var>argument ...</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <code>--</code> [<var>argument ...</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <code>-+o</code></dt> 
<dd>(keeps assignments, special) The <code>set</code> command can be used to show all shell parameters (like <code>typeset -</code>), set (<code>-</code>) or clear (<code>+</code>) shell options, set an array parameter or the positional parameters. <p>Options can be changed using the <code>-+o</code> <var>option</var> syntax, where <var>option</var> is the long name of an option, or using the <code>-+</code><var>letter</var> syntax, where <var>letter</var> is the option's single letter name (not all options have both names). The following table lists short and long names (if extant) along with a description of what each option does:</p> <dl> 
<dt><code>-A</code> <var>name</var></dt> 
<dd>Sets the elements of the array parameter <var>name</var> to <var>argument ...</var> <p>If <code>-A</code> is used, the array is reset (i.e. emptied) first; if <code>+A</code> is used, the first N elements are set (where N is the number of arguments); the rest are left untouched. If <var>name</var> ends with a ‘+’, the array is appended to instead.</p> <p>An alternative syntax for the command <code>set -A foo -- a b c;</code> <code>set -A foo+ -- d e</code> which is compatible to GNU <code>bash</code> and also supported by AT&amp;T UNIX <code>ksh93</code> is: <code>foo=(a b c); foo+=(d e)</code></p> </dd> 
<dt><code>-a</code> | <code>-o</code> <code>allexport</code></dt> 
<dd>Make all variables assigned to while enabled as exported.</dd> 
<dt><code>-b</code> | <code>-o</code> <code>notify</code></dt> 
<dd>Print job notification messages asynchronously instead of just before the prompt. Only used with job control (<code>-m</code>).</dd> 
<dt><code>-C</code> | <code>-o</code> <code>noclobber</code></dt> 
<dd>Prevent &gt; redirection from overwriting existing files; ‘<code>&gt;|</code>’ must be used to force overwriting instead. <i>Note:</i> This is not safe to use for creation of temporary files or lockfiles due to a TOCTOU in a check allowing one to redirect output to /dev/null or other device files even in <code>noclobber</code> mode.</dd> 
<dt><code>-c</code></dt> 
<dd>Commands are read from an argument string. Can only be used when the shell is invoked.</dd> 
<dt><code>-e</code> | <code>-o</code> <code>errexit</code></dt> 
<dd>Exit (after executing the <code>ERR</code> trap) as soon as an error occurs or a command fails (i.e. exits with a non-zero status). This does not apply to commands whose exit status is explicitly tested by a shell construct such as <code>!</code>, <code>if</code>, <code>until</code> or <code>while</code> statements. For <code>&amp;&amp;</code>, <code>||</code> and pipelines (but mind <code>-o</code> <code>pipefail</code>), only the status of the last command is tested.</dd> 
<dt><code>-f</code> | <code>-o</code> <code>noglob</code></dt> 
<dd>Do not expand file name patterns.</dd> 
<dt><code>-h</code> | <code>-o</code> <code>trackall</code></dt> 
<dd>Create tracked aliases for all executed commands (see Aliases above). Enabled by default for non-interactive shells.</dd> 
<dt><code>-i</code> | <code>-o</code> <code>interactive</code></dt> 
<dd>The shell is an interactive shell. This option can only be used when the shell is invoked. See above for details.</dd> 
<dt><code>-k</code> | <code>-o</code> <code>keyword</code></dt> 
<dd>Parameter assignments are recognised anywhere in a command.</dd> 
<dt><code>-l</code> | <code>-o</code> <code>login</code></dt> 
<dd>The shell is a login shell. This option can only be used when the shell is invoked. See above for what this means.</dd> 
<dt><code>-m</code> | <code>-o</code> <code>monitor</code></dt> 
<dd>Enable job control (default for interactive shells).</dd> 
<dt><code>-n</code> | <code>-o</code> <code>noexec</code></dt> 
<dd>Do not execute any commands. Useful for checking the syntax of scripts. Ignored if reading commands from a tty.</dd> 
<dt><code>-p</code> | <code>-o</code> <code>privileged</code></dt> 
<dd>The shell is a privileged shell. It is set automatically if, when the shell starts, the real UID or GID does not match the effective UID (EUID) or GID (EGID), respectively. See above for a description of what this means. <p>If the shell is privileged, setting this flag after startup file processing let it go full setuid and/or setgid. Clearing the flag makes the shell drop privileges. Changing this flag resets the supplementary groups vector.</p> </dd> 
<dt><code>-r</code> | <code>-o</code> <code>restricted</code></dt> 
<dd>The shell is a restricted shell. This option can only be used when the shell is invoked. See above for what this means.</dd> 
<dt><code>-s</code> | <code>-o</code> <code>stdin</code></dt> 
<dd>If used when the shell is invoked, commands are read from standard input. Set automatically if the shell is invoked with no arguments. <p>When <code>-s</code> is used with the <code>set</code> command it causes the specified arguments to be sorted ASCIIbetically before assigning them to the positional parameters (or to array <var>name</var>, with <code>-A</code>).</p> </dd> 
<dt><code>-U</code> | <code>-o</code> <code>utf8-mode</code></dt> 
<dd>Enable UTF-8 support in the Emacs editing mode and internal string handling functions. This flag is disabled by default, but can be enabled by setting it on the shell command line; is enabled automatically for interactive shells if the POSIX locale uses the UTF-8 codeset or, lacking POSIX locales, the <code>LC_ALL</code>, <code>LC_CTYPE</code> or <code>LANG</code> environment variables either case-insensitively equal “<code>UTF-8</code>” or “<code>utf8</code>” or have that as codeset modifier. <p>This build of the shell implements baroque locale tracking, that is, <code>set</code> <code>-+U</code> is changed whenever one of the POSIX locale-related environment variables changes.</p> </dd> 
<dt><code>-u</code> | <code>-o</code> <code>nounset</code></dt> 
<dd>Referencing of an unset parameter, other than “<code>$@</code>” or “<code>$*</code>”, is treated as an error, unless one of the ‘<code>-</code>’, ‘<code>+</code>’ or ‘<code>=</code>’ modifiers is used.</dd> 
<dt><code>-v</code> | <code>-o</code> <code>verbose</code></dt> 
<dd>Write shell input to standard error as it is read.</dd> 
<dt><code>-X</code> | <code>-o</code> <code>markdirs</code></dt> 
<dd>Mark directories with a trailing ‘<code>/</code>’ during globbing.</dd> 
<dt><code>-x</code> | <code>-o</code> <code>xtrace</code></dt> 
<dd>Print commands when they are executed, preceded by <code>PS4</code>.</dd> 
<dt><code>-o</code> <code>asis</code></dt> 
<dd>When quoting output, if not in EBCDIC mode and <code>utf8-mode</code> is disabled, show C1 control characters “as is”, that is, do not escape them. Use with codepages where the range 0x80..0x9F contains printable characters (such as 437, 850, 1252, etc. but not the ISO 8859 series, for example).</dd> 
<dt><code>-o</code> <code>bgnice</code></dt> 
<dd>Background jobs are run with lower priority.</dd> 
<dt><code>-o</code> <code>braceexpand</code></dt> 
<dd>Enable brace expansion. This is enabled by default.</dd> 
<dt><code>-o</code> <code>emacs</code></dt> 
<dd>Enable BRL emacs-like command-line editing (interactive shells only); see Emacs editing mode. Enabled by default.</dd> 
<dt><code>-o</code> <code>gmacs</code></dt> 
<dd>Enable gmacs-like command-line editing (interactive shells only). Currently identical to emacs editing except that <code>transpose-chars</code> (^T) acts slightly differently.</dd> 
<dt><code>-o</code> <code>ignoreeof</code></dt> 
<dd>The shell will not (easily) exit when end-of-file is read; <code>exit</code> must be used. To avoid infinite loops, the shell will exit if <code>EOF</code> is read 13 times in a row.</dd> 
<dt><code>-o</code> <code>inherit-xtrace</code></dt> 
<dd>Do not reset <code>-o</code> <code>xtrace</code> upon entering functions (default).</dd> 
<dt><code>-o</code> <code>nohup</code></dt> 
<dd>Do not kill running jobs with a <code>SIGHUP</code> signal when a login shell exits. Currently enabled by default.</dd> 
<dt><code>-o</code> <code>nolog</code></dt> 
<dd>No effect. In the original Korn shell, this prevented function definitions from being stored in the history file.</dd> 
<dt><code>-o</code> <code>physical</code></dt> 
<dd>Causes the <code>cd</code> and <code>pwd</code> commands to use “physical” (i.e. the filesystem's) “<code>..</code>” directories instead of “logical” directories (i.e. the shell handles “<code>..</code>”, which allows the user to be oblivious of symbolic links to directories). Clear by default. Note that setting this option does not affect the current value of the <code>PWD</code> parameter; only the <code>cd</code> command changes <code>PWD</code>. See <code>cd</code> and <code>pwd</code> above for more details.</dd> 
<dt><code>-o</code> <code>pipefail</code></dt> 
<dd>Make the exit status of a pipeline the rightmost non-zero errorlevel, or zero if all commands exited with zero.</dd> 
<dt><code>-o</code> <code>posix</code></dt> 
<dd>Behave closer to the standards (see POSIX mode for details). Automatically enabled if the shell invocation basename, after ‘-’ and ‘r’ processing, begins with “sh” and (often used for the <code>lksh</code> binary) this autodetection feature is compiled in. As a side effect, setting this flag turns off the <code>braceexpand</code> flag, which can be turned back on manually, and (unless both are set in the same command) <code>sh</code> mode.</dd> 
<dt><code>-o</code> <code>sh</code></dt> 
<dd>Enable kludge /bin/sh compatibility mode (see SH mode below for details). Automatically enabled if the basename of the shell invocation, after ‘-’ and ‘r’ processing, begins with “sh” and this autodetection feature is compiled in (rather uncommon). As a side effect, setting this flag turns off the <code>braceexpand</code> flag, which can be turned back on manually, and <code>posix</code> mode (unless both are set in the same command).</dd> 
<dt><code>-o</code> <code>vi</code></dt> 
<dd>Enable <a href="/docs/linux/man/1-vi/">vi</a>(1)-like command-line editing (interactive shells only). See Vi editing mode for documentation and limitations.</dd> 
<dt><code>-o</code> <code>vi-esccomplete</code></dt> 
<dd>In vi command-line editing, do command and file name completion when Esc (^[) is entered in command mode.</dd> 
<dt><code>-o</code> <code>vi-tabcomplete</code></dt> 
<dd>In vi command-line editing, do command and file name completion when Tab (^I) is entered in insert mode (default).</dd> 
<dt><code>-o</code> <code>viraw</code></dt> 
<dd>No effect. In the original Korn shell, unless <code>viraw</code> was set, the vi command-line mode would let the <a href="/docs/linux/man/4-tty/">tty</a>(4) driver do the work until Esc was entered. <code>mksh</code> is always in viraw mode.</dd> </dl> <p>These options can also be used upon invocation of the shell. The current set of options with single letter names can be found in the parameter “<code>$-</code>”. <code>set</code> <code>-o</code> with no option name will list all the options and whether each is on or off; <code>set +o</code> prints a command to restore the current option set, using the internal <code>set</code> <code>-o</code> <code>.reset</code> construct, which is an implementation detail; these commands are transient (only valid within the current shell session).</p> <p>A lone “<code>-</code>” clears both the <code>-v</code> and <code>-x</code> options (obsolete); it (or a lone “<code>+</code>”) terminates option processing and is otherwise ignored.</p> <p>Remaining <var>argument</var>s, if any, are assigned (in order, unless <code>-s</code> is given) to <var>name</var> (with <code>-A</code>) or the positional parameters (i.e., $1, $2, etc). Use <code>--</code> if the first argument begins with plus or dash. If options end with “<code>--</code>” and there are no remaining arguments, all positional parameters are cleared. If no options or arguments are given, the values of all parameters are printed (suitably quoted).</p>  </dd> 
<dt><code>setenv</code> [<var>name</var> [<var>value</var>]]</dt> 
<dd>(<code>dot.mkshrc</code> function) Without arguments, display the names and values of all exported parameters. Otherwise, set <var>name</var>'s export attribute, and its value to <var>value</var> (empty string if none given).  </dd> 
<dt><code>shift</code> [<var>number</var>]</dt> 
<dd>(keeps assignments, special) The positional parameters <var>number</var>+1, <var>number</var>+2, etc. (<var>number</var> defaults to 1) are renamed to 1, 2, etc.  </dd> 
<dt><code>smores</code> [<var>file ...</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Simple pager: ⟨Enter⟩ next; ‘q’+⟨Enter⟩ quit  </dd> 
<dt><code>source</code> <var>file</var> [<var>arg ...</var>]</dt> 
<dd>(keeps assignments) Like <code>.</code> (“dot”), except that the current working directory is appended to the search path. (GNU <code>bash</code> extension)  </dd> 
<dt><code>suspend</code></dt> 
<dd>(needs job control and <a href="/docs/linux/man/2-getsid/">getsid</a>(2)) Stops the shell as if it had received the suspend character from the terminal. <p>It is not possible to suspend a login shell unless the parent process is a member of the same terminal session but is a member of a different process group. As a general rule, if the shell was started by another shell or via <a href="/docs/linux/man/1-su/">su</a>(1), it can be suspended.</p>  </dd> 
<dt><code>test</code> <var>expression</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>[</code> <var>expression</var> <code>]</code></dt> 
<dd>(regular) <code>test</code> evaluates the <var>expression</var> and exits with status code 0 if true, 1 if false, or greater than 1 if there was an error. It is often used as the condition command of <code>if</code> and <code>while</code> statements. All <var>file</var> expressions, except <code>-h</code> and <code>-L</code>, follow symbolic links. <p>The following basic expressions are available:</p> <dl> 
<dt><code>-a</code> <var>file</var></dt> 
<dd><var>file</var> exists.</dd> 
<dt><code>-b</code> <var>file</var></dt> 
<dd><var>file</var> is a block special device.</dd> 
<dt><code>-c</code> <var>file</var></dt> 
<dd><var>file</var> is a character special device.</dd> 
<dt><code>-d</code> <var>file</var></dt> 
<dd><var>file</var> is a directory.</dd> 
<dt><code>-e</code> <var>file</var></dt> 
<dd><var>file</var> exists.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd><var>file</var> is a regular file.</dd> 
<dt><code>-G</code> <var>file</var></dt> 
<dd><var>file</var>'s group is the shell's effective group ID.</dd> 
<dt><code>-g</code> <var>file</var></dt> 
<dd><var>file</var>'s mode has the setgid bit set.</dd> 
<dt><code>-H</code> <var>file</var></dt> 
<dd><var>file</var> is a context dependent directory (only useful on HP-UX).</dd> 
<dt><code>-h</code> <var>file</var></dt> 
<dd><var>file</var> is a symbolic link.</dd> 
<dt><code>-k</code> <var>file</var></dt> 
<dd><var>file</var>'s mode has the sticky(7) bit set.</dd> 
<dt><code>-L</code> <var>file</var></dt> 
<dd><var>file</var> is a symbolic link.</dd> 
<dt><code>-O</code> <var>file</var></dt> 
<dd><var>file</var>'s owner is the shell's effective user ID.</dd> 
<dt><code>-p</code> <var>file</var></dt> 
<dd><var>file</var> is a named pipe (FIFO).</dd> 
<dt><code>-r</code> <var>file</var></dt> 
<dd><var>file</var> exists and is readable.</dd> 
<dt><code>-S</code> <var>file</var></dt> 
<dd><var>file</var> is a unix(4)-domain socket.</dd> 
<dt><code>-s</code> <var>file</var></dt> 
<dd><var>file</var> is not empty.</dd> 
<dt><code>-t</code> <var>fd</var></dt> 
<dd>File descriptor <var>fd</var> is a <a href="/docs/linux/man/4-tty/">tty</a>(4) device.</dd> 
<dt><code>-u</code> <var>file</var></dt> 
<dd><var>file</var>'s mode has the setuid bit set.</dd> 
<dt><code>-w</code> <var>file</var></dt> 
<dd><var>file</var> exists and is writable.</dd> 
<dt><code>-x</code> <var>file</var></dt> 
<dd><var>file</var> exists and is executable.</dd> 
<dt><var>file1</var> <code>-nt</code> <var>file2</var></dt> 
<dd><var>file1</var> is newer than <var>file2</var> or <var>file1</var> exists and <var>file2</var> does not.</dd> 
<dt><var>file1</var> <code>-ot</code> <var>file2</var></dt> 
<dd><var>file1</var> is older than <var>file2</var> or <var>file2</var> exists and <var>file1</var> does not.</dd> 
<dt><var>file1</var> <code>-ef</code> <var>file2</var></dt> 
<dd><var>file1</var> is the same file as <var>file2</var>.</dd> 
<dt><var>string</var></dt> 
<dd><var>string</var> has non-zero length.</dd> 
<dt><code>-n</code> <var>string</var></dt> 
<dd><var>string</var> is not empty.</dd> 
<dt><code>-z</code> <var>string</var></dt> 
<dd><var>string</var> is empty.</dd> 
<dt><code>-v</code> <var>name</var></dt> 
<dd>The shell parameter <var>name</var> is set.</dd> 
<dt><code>-o</code> <var>option</var></dt> 
<dd>Shell <var>option</var> is set (see the <code>set</code> command above for a list of options). As a non-standard extension, if the option starts with a ‘<code>!</code>’, the test is negated; the test always fails if <var>option</var> doesn't exist (so [ -o foo -o -o !foo ] returns true if and only if option <var>foo</var> exists). The same can be achieved with [ -o ?foo ] like in AT&amp;T UNIX <code>ksh93</code>. <var>option</var> can also be the short flag prefixed with either ‘<code>-</code>’ or ‘<code>+</code>’ (no logical negation), for example “<code>-x</code>” or “<code>+x</code>” instead of “<code>xtrace</code>”.</dd> 
<dt><var>string</var> = <var>string</var></dt> 
<dd>Strings are equal. In double brackets, pattern matching (R59+ using extglobs) occurs if the right-hand string isn't quoted.</dd> 
<dt><var>string</var> == <var>string</var></dt> 
<dd>Same as ‘=’ (deprecated).</dd> 
<dt><var>string</var> != <var>string</var></dt> 
<dd>Strings are not equal. See ‘=’ regarding pattern matching.</dd> 
<dt><var>string</var> &gt; <var>string</var></dt> 
<dd>First string operand is greater than second string operand.</dd> 
<dt><var>string</var> &lt; <var>string</var></dt> 
<dd>First string operand is less than second string operand.</dd> 
<dt><var>number</var> <code>-eq</code> <var>number</var></dt> 
<dd>Numbers compare equal.</dd> 
<dt><var>number</var> <code>-ne</code> <var>number</var></dt> 
<dd>Numbers compare not equal.</dd> 
<dt><var>number</var> <code>-ge</code> <var>number</var></dt> 
<dd>Numbers compare greater than or equal.</dd> 
<dt><var>number</var> <code>-gt</code> <var>number</var></dt> 
<dd>Numbers compare greater than.</dd> 
<dt><var>number</var> <code>-le</code> <var>number</var></dt> 
<dd>Numbers compare less than or equal.</dd> 
<dt><var>number</var> <code>-lt</code> <var>number</var></dt> 
<dd>Numbers compare less than.</dd> </dl> <p>The above basic expressions, in which unary operators have precedence over binary operators, may be combined with the following operators (listed in increasing order of precedence):</p> <pre>expr -o expr		Logical OR.
expr -a expr		Logical AND.
! expr			Logical NOT.
( expr )		Grouping.</pre> <p>Note that a number actually may be an arithmetic expression, such as a mathematical term or the name of an integer variable:</p> <pre>x=1; [ &quot;x&quot; -eq 1 ]	evaluates to true</pre> <p>Note that some special rules are applied (courtesy of ) if the number of arguments to <code>test</code> or inside the brackets <code>[ ... ]</code> is less than five: if leading “<code>!</code>” arguments can be stripped such that only one to three arguments remain, then the lowered comparison is executed; (thanks to XSI) parentheses <code>\( ... \)</code> lower four- and three-argument forms to two- and one-argument forms, respectively; three-argument forms ultimately prefer binary operations, followed by negation and parenthesis lowering; two- and four-argument forms prefer negation followed by parenthesis; the one-argument form always implies <code>-n</code>. To assume this is not necessarily portable.</p> <p><b>Note</b>: A common mistake is to use “<code>if [ $foo = bar ]</code>” which fails if parameter “foo” is empty or unset, if it has embedded spaces (i.e. <code>IFS</code> octets) or if it is a unary operator like “<code>!</code>” or “<code>-n</code>”. Use tests like “<code>if [ x&quot;$foo&quot; = x&quot;bar&quot; ]</code>” instead, or the double-bracket construct (see <code>[[</code> above): “<code>if [[ $foo = bar ]]</code>” or, to avoid pattern matching, “<code>if [[ $foo = &quot;$bar&quot; ]]</code>”; the <code>[[ ... ]]</code> construct is not only more secure to use but also often faster. Similarly, operators need to be quoted as usual for <code>test</code> / <code>[</code>.</p>  </dd> 
<dt><code>time</code> [<code>-p</code>] [<var>pipeline</var>]</dt> 
<dd>(reserved word) If a <var>pipeline</var> is given, the times used to execute the pipeline are reported. If no pipeline is given, then the user and system time used by the shell itself, and all the commands it has run since it was started, are reported. <p>The times reported are the real time (elapsed time from start to finish), the user CPU time (time spent running in user mode), and the system CPU time (time spent running in kernel mode).</p> <p>Times are reported to standard error; the format of the output is:</p>  <p><code>0m0.03s real 0m0.02s user 0m0.01s system</code></p> <p>If the <code>-p</code> option is given (which is only permitted if <var>pipeline</var> is a simple command), the output is slightly longer:</p> <pre>real     0.03
user     0.02
sys      0.01</pre> <p>Simple redirections of standard error do not affect <code>time</code>'s output:</p>  <p><code>$ time sleep 1 2&gt;afile</code></p> <p><code>$ { time sleep 1; } 2&gt;afile</code></p> <p>Times for the first command do not go to “afile”, but those of the second command do.</p>  </dd> 
<dt><code>times</code></dt> 
<dd>(keeps assignments, special) Print the accumulated user and system times (see above) used both by the shell and by processes that the shell started which have exited. The format of the output is: <pre>0m0.01s 0m0.00s
0m0.04s 0m0.02s</pre>  </dd> 
<dt><code>trap</code> <var>n</var> [<var>signal ...</var>]</dt> 
<dd>(keeps assignments, special) If the first operand is a decimal unsigned integer, this resets all specified signals to the default action, i.e. is the same as calling <code>trap</code> with a dash (“<code>-</code>”) as <var>handler</var>, followed by the arguments (interpreted as signals).  </dd> 
<dt><code>trap</code> <var>handler signal ...</var></dt> 
<dd>(keeps assignments, special) Sets a trap handler that is to be executed when any of the specified <var>signal</var>s are received. <var>handler</var> is either an empty string, indicating the signals are to be ignored, a dash (“<code>-</code>”), indicating that the default action is to be taken for the signals (see <a href="/docs/linux/man/3-signal/">signal</a>(3)), or a string comprised of shell commands to be executed at the first opportunity (i.e. when the current command completes or before printing the next <code>PS1</code> prompt) after receipt of one of the signals. <var>signal</var> is the name, possibly prefixed with “<code>SIG</code>”, of a signal (e.g. <code>PIPE</code>, <code>ALRM</code> or <code>SIGINT</code>) or the number of the signal (see the <code>kill</code> <code>-l</code> command above). <p>There are two special signals: <code>EXIT</code> (also known as 0), which is executed when the shell is about to exit, and <code>ERR</code>, which is executed after an error occurs; an error is something that would cause the shell to exit if the <code>set</code> <code>-e</code> or <code>set</code> <code>-o</code> <code>errexit</code> option were set. <code>EXIT</code> handlers are executed in the environment of the last executed command. The original Korn shell's <code>DEBUG</code> trap and handling of <code>ERR</code> and <code>EXIT</code> in functions are not yet implemented.</p> <p>Note that, for non-interactive shells, the trap handler cannot be changed for signals that were ignored when the shell started.</p>  </dd> 
<dt><code>trap</code> [<code>-p</code> [<var>signal ...</var>]]</dt> 
<dd>With no arguments, the current state of the traps that have been set since the shell started is shown as a series of <code>trap</code> commands. With <code>-p</code>, the state of all traps (or all listed traps) is shown, not just modified traps; this is useful to save and later restore the current state of traps. <p>Note that the output of <code>trap</code> cannot be easily captured or piped to another process (an artifact of the fact that traps are cleared when subprocesses are created). Using <code>ksh93</code>-style funsubs works:</p> <pre>save_traps=${ trap -p;}
# ...
eval &quot;$save_traps&quot;</pre> <p><code>SIGKILL</code>, <code>SIGSTOP</code> and some OS-specific signals (such as 32 and 33 on GNU/Linux) cannot be trapped. Attempts are normally silently ignored; the output of <code>trap</code> <code>-p</code> does not necessarily reflect this.</p>  </dd> 
<dt><code>true</code></dt> 
<dd>(regular) A command that exits with a zero status.  </dd> 
<dt><code>type</code> <var>name ...</var></dt> 
<dd>(built-in alias) Reveal how <var>name</var> would be interpreted as command.  </dd> 
<dt><code>typeset</code> [<code>-+aglpnrtUux</code>] [<code>-L</code>[<var>n</var>] | <code>-R</code>[<var>n</var>] | <code>-Z</code>[<var>n</var>]] [<code>-i</code>[<var>n</var>]] [<var>name</var>[=<var>value</var>] <var>...</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>typeset</code> <code>-f</code> [<code>-tux</code>] [<var>name ...</var>]</dt> 
<dd>(keeps assignments, decl-util) Display or set attributes of shell parameters or functions. With no <var>name</var> arguments, parameter attributes are shown; if no options are used, the current attributes of all parameters are printed as <code>typeset</code> commands; if an option is given (or “<code>-</code>” with no option letter), all parameters and their values with the specified attributes are printed; if options are introduced with ‘<code>+</code>’ (or “<code>+</code>” alone), only names are printed. <p>If any <var>name</var> arguments are given, the attributes of the so named parameters are set (<code>-</code>) or cleared (<code>+</code>); inside a function, this will cause the parameters to be created (and set to “” if no value is given) in the local scope (except if <code>-g</code> is used). Values for parameters may optionally be specified. For <var>name</var>[*], the change affects all elements of the array, and no value may be specified.</p> <p>When <code>-f</code> is used, <code>typeset</code> operates on the attributes of functions. As with parameters, if no <var>name</var> arguments are given, functions are listed with their values (i.e. definitions) unless options are introduced with ‘<code>+</code>’, in which case only the names are displayed.</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Indexed array attribute.</dd> 
<dt><code>-f</code></dt> 
<dd>Function mode. Display or set shell functions and their attributes, instead of shell parameters.</dd> 
<dt><code>-g</code></dt> 
<dd>“global” mode. Do not cause named parameters to be created in the local scope when called inside a function.</dd> 
<dt><code>-i</code>[<var>n</var>]</dt> 
<dd>Integer attribute. <var>n</var> specifies the base to use when stringifying the integer (if not specified, the base given in the first assignment is used). Parameters with this attribute may be assigned arithmetic expressions for values.</dd> 
<dt><code>-L</code>[<var>n</var>]</dt> 
<dd>Left justify attribute. <var>n</var> specifies the field width. If <var>n</var> is not specified, the current width of the parameter (or the width of its first assigned value) is used. Leading whitespace (and digit zeros, if used with the <code>-Z</code> option) is stripped. If necessary, values are either truncated or padded with space to fit the field width.</dd> 
<dt><code>-l</code></dt> 
<dd>Lower case attribute. All upper case ASCII characters in values are converted to lower case. (In the original Korn shell, this parameter meant “long integer” when used with the <code>-i</code> option.)</dd> 
<dt><code>-n</code></dt> 
<dd>Create a bound variable (name reference): any access to the variable <var>name</var> will access the variable <var>value</var> in the current scope (this is different from AT&amp;T UNIX <code>ksh93</code>!) instead. Also different from AT&amp;T UNIX <code>ksh93</code> is that <var>value</var> is lazily evaluated at the time <var>name</var> is accessed. This can be used by functions to access variables whose names are passed as parameters, instead of resorting to <code>eval</code>.</dd> 
<dt><code>-p</code></dt> 
<dd>Print complete <code>typeset</code> commands that can be used to re-create the attributes and values of parameters.</dd> 
<dt><code>-R</code>[<var>n</var>]</dt> 
<dd>Right justify attribute. <var>n</var> specifies the field width. If <var>n</var> is not specified, the current width of the parameter (or the width of its first assigned value) is used. Trailing whitespace is stripped. If necessary, values are either stripped of leading characters or padded with space to fit the field width.</dd> 
<dt><code>-r</code></dt> 
<dd>Read-only attribute. Parameters with this attribute may not be assigned to or unset. Once this attribute is set, it cannot be turned off.</dd> 
<dt><code>-t</code></dt> 
<dd>Tag attribute. This attribute has no meaning to the shell for parameters and is provided for application use. <p>For functions, <code>-t</code> is the trace attribute. When functions with the trace attribute are executed, the <code>-o</code> <code>xtrace</code> (<code>-x</code>) shell option is temporarily turned on.</p> </dd> 
<dt><code>-U</code></dt> 
<dd>Unsigned integer attribute. Integers are printed as unsigned values (combined with the <code>-i</code> option).</dd> 
<dt><code>-u</code></dt> 
<dd>Upper case attribute. All lower case ASCII characters in values are converted to upper case. (In the original Korn shell, this parameter meant “unsigned integer” when used with the <code>-i</code> option which meant upper case letters would never be used for bases greater than 10. See <code>-U</code> above.) <p>For functions, <code>-u</code> is the undefined attribute, used with <code>FPATH</code>. See Functions above for the implications of this.</p> </dd> 
<dt><code>-x</code></dt> 
<dd>Export attribute. Parameters are placed in the environment of any executed commands. Functions cannot be exported for security reasons (“shellshock”).</dd> 
<dt><code>-Z</code>[<var>n</var>]</dt> 
<dd>Zero fill attribute. If not combined with <code>-L</code>, this is the same as <code>-R</code>, except zero padding is used instead of space padding. For integers, the number is padded, not the base.</dd> </dl> <p>If any of the <code>-i</code>, <code>-L</code>, <code>-l</code>, <code>-R</code>, <code>-U</code>, <code>-u</code> or <code>-Z</code> options are changed, all others from this set are cleared, unless they are also given on the same command line.</p>  </dd> 
<dt><code>ulimit</code> [<code>-aBCcdefHilMmnOPpqrSsTtVvwx</code>] [<var>value</var>]</dt> 
<dd>(regular) Display or set process limits. If no options are used, the file size limit (<code>-f</code>) is assumed. <var>value</var>, if specified, may be either an arithmetic expression or the word “<code>unlimited</code>”. The limits affect the shell and any processes created by the shell after a limit is imposed. Note that systems may not allow some limits to be increased once they are set. Also note that the types of limits available are system dependent — some systems have only the <code>-f</code> limit, or not even that, or can set only the soft limits, etc. <dl> 
<dt><code>-a</code></dt> 
<dd>Display all limits (soft limits unless <code>-H</code> is used).</dd> 
<dt><code>-B</code> <var>n</var></dt> 
<dd>Set the socket buffer size to <var>n</var> kibibytes.</dd> 
<dt><code>-C</code> <var>n</var></dt> 
<dd>Set the number of cached threads to <var>n</var>.</dd> 
<dt><code>-c</code> <var>n</var></dt> 
<dd>Impose a size limit of <var>n</var> blocks on the size of core dumps. Silently ignored if the system does not support this limit.</dd> 
<dt><code>-d</code> <var>n</var></dt> 
<dd>Limit the size of the data area to <var>n</var> kibibytes. <br/> On some systems, read-only maximum <a href="/docs/linux/man/2-brk/">brk</a>(2) size minus <code>etext</code>.</dd> 
<dt><code>-e</code> <var>n</var></dt> 
<dd>Set the maximum niceness to <var>n</var>.</dd> 
<dt><code>-f</code> <var>n</var></dt> 
<dd>Impose a size limit of <var>n</var> blocks on files written by the shell and its child processes (any size may be read).</dd> 
<dt><code>-H</code></dt> 
<dd>Set the hard limit only (the default is to set both hard and soft limits). With <code>-a</code>, display all hard limits.</dd> 
<dt><code>-i</code> <var>n</var></dt> 
<dd>Set the number of pending signals to <var>n</var>.</dd> 
<dt><code>-l</code> <var>n</var></dt> 
<dd>Impose a limit of <var>n</var> kibibytes on the amount of locked (wired) physical memory.</dd> 
<dt><code>-M</code> <var>n</var></dt> 
<dd>Set the AIO locked memory to <var>n</var> kibibytes.</dd> 
<dt><code>-m</code> <var>n</var></dt> 
<dd>Impose a limit of <var>n</var> kibibytes on the amount of physical memory used.</dd> 
<dt><code>-n</code> <var>n</var></dt> 
<dd>Impose a limit of <var>n</var> file descriptors that can be open at once. On some systems attempts to set are silently ignored.</dd> 
<dt><code>-O</code> <var>n</var></dt> 
<dd>Set the number of AIO operations to <var>n</var>.</dd> 
<dt><code>-P</code> <var>n</var></dt> 
<dd>Limit the number of threads per process to <var>n</var>. <p>This option mostly matches AT&amp;T UNIX <code>ksh93</code>'s <code>-T</code>; <br/> on AIX, see <code>-r</code> as used by its <code>ksh</code> though.</p> </dd> 
<dt><code>-p</code> <var>n</var></dt> 
<dd>Impose a limit of <var>n</var> processes that can be run by the user (uid) at any one time.</dd> 
<dt><code>-q</code> <var>n</var></dt> 
<dd>Limit the size of POSIX message queues to <var>n</var> bytes.</dd> 
<dt><code>-R</code> <var>n</var></dt> 
<dd>(<code>Linux</code>) Limit the CPU time slice a real-time process can use before performing a blocking syscall to <var>n</var> milliseconds.</dd> 
<dt><code>-r</code> <var>n</var></dt> 
<dd>(<code>AIX</code>) Limit the number of threads per process to <var>n</var>. <br/> (<code>Linux</code>) Set the maximum real-time priority to <var>n</var>.</dd> 
<dt><code>-S</code></dt> 
<dd>Set the soft limit only (the default is to set both hard and soft limits). With <code>-a</code>, display soft limits (default).</dd> 
<dt><code>-s</code> <var>n</var></dt> 
<dd>Limit the size of the stack area to <var>n</var> kibibytes.</dd> 
<dt><code>-T</code> <var>n</var></dt> 
<dd>Impose a time limit of <var>n</var> real seconds (“humantime”) to be used by each process.</dd> 
<dt><code>-t</code> <var>n</var></dt> 
<dd>Impose a time limit of <var>n</var> CPU seconds spent in user mode to be used by each process.</dd> 
<dt><code>-V</code> <var>n</var></dt> 
<dd>Set the number of vnode monitors on Haiku to <var>n</var>.</dd> 
<dt><code>-v</code> <var>n</var></dt> 
<dd>Impose a limit of <var>n</var> kibibytes on the amount of virtual memory (address space) used.</dd> 
<dt><code>-w</code> <var>n</var></dt> 
<dd>Limit the amount of swap space used to at most <var>n</var> kibibytes.</dd> 
<dt><code>-x</code> <var>n</var></dt> 
<dd>Set the maximum number of file locks to <var>n</var>.</dd> </dl> <p>As far as <code>ulimit</code> is concerned, a block is 512 bytes.</p>  </dd> 
<dt><code>umask</code> [<code>-S</code>] [<var>mask</var>]</dt> 
<dd>(regular) Display or set the file permission creation mask or umask (see <a href="/docs/linux/man/2-umask/">umask</a>(2)). If the <code>-S</code> option is used, the mask displayed or set is symbolic; otherwise, it is an octal number. <p>Symbolic masks are like those used by <a href="/docs/linux/man/1-chmod/">chmod</a>(1). When used, they describe what permissions may be made available (as opposed to octal masks in which a set bit means the corresponding bit is to be cleared). For example, “<code>ug=rwx,o=</code>” sets the mask so files will not be readable, writable or executable by “others”, and is equivalent (on most systems) to the octal mask “<code>007</code>”.</p>  </dd> 
<dt><code>unalias</code> [<code>-adt</code>] [<var>name ...</var>]</dt> 
<dd>(regular) The aliases for the given names are removed. If the <code>-a</code> option is used, all aliases are removed. If the <code>-t</code> or <code>-d</code> options are used, the indicated operations are carried out on tracked or directory aliases, respectively.  </dd> 
<dt><code>unset</code> [<code>-fv</code>] <var>parameter ...</var></dt> 
<dd>(keeps assignments, special) Unset the named parameters (<code>-v</code>, the default) or functions (<code>-f</code>). With <var>parameter</var>[*], attributes are retained, only values are unset. The exit status is non-zero if any of the parameters are read-only, zero otherwise (not portable).  </dd> 
<dt><code>wait</code> [<var>job ...</var>]</dt> 
<dd>(regular) Wait for the specified job(s) to finish. The exit status of <code>wait</code> is that of the last specified job; if the last job is killed by a signal, the exit status is 128 + the signal number (see <code>kill</code> <code>-l</code> <var>exit-status</var> above); if the last specified job cannot be found (because it never existed or had already finished), the exit status is 127. See Job control below for the format of <var>job</var>. <code>wait</code> will return if a signal for which a trap has been set is received or if a <code>SIGHUP</code>, <code>SIGINT</code> or <code>SIGQUIT</code> signal is received. <p>If no jobs are specified, <code>wait</code> waits for all currently running jobs (if any) to finish and exits with a zero status. If job monitoring is enabled, the completion status of jobs is printed (this is not the case when jobs are explicitly specified).</p>  </dd> 
<dt><code>whence</code> [<code>-pv</code>] [<var>name ...</var>]</dt> 
<dd>(regular) Without the <code>-v</code> option, it is the same as <code>command</code> <code>-v</code>, except aliases are printed as their definition only. With the <code>-v</code> option, it is exactly identical to <code>command</code> <code>-V</code>. In either case, with the <code>-p</code> option the search is restricted to the (current) <code>PATH</code>.  </dd> 
<dt><code>which</code> [<code>-a</code>] [<var>name ...</var>]</dt> 
<dd>(<code>dot.mkshrc</code> function) Without <code>-a</code>, behaves like <code>whence</code> <code>-p</code> (does a <code>PATH</code> search for each <var>name</var> printing the resulting pathname if found); with <code>-a</code>, matches in all <code>PATH</code> components are printed, i.e. the search is not stopped after a match. If no <var>name</var> was matched, the exit status is 2; if every name was matched, it is zero, otherwise it is 1. No diagnostics are produced on failure to match.</dd>
</dl> <h3>Job control</h3>
<p>Job control refers to the shell's ability to monitor and control jobs which are processes or groups of processes created for commands or pipelines. At a minimum, the shell keeps track of the status of the background (i.e. asynchronous) jobs that currently exist; this information can be displayed using the <code>jobs</code> commands. If job control is fully enabled (using <code>set</code> <code>-m</code> or <code>set</code> <code>-o</code> <code>monitor</code>), as it is for interactive shells, the processes of a job are placed in their own process group. Foreground jobs can be stopped by typing the suspend character from the terminal (normally ^Z); jobs can be restarted in either the foreground or background using the commands <code>fg</code> and <code>bg</code>.</p>
<p>Note that only commands that create processes (e.g. asynchronous commands, subshell commands and non-built-in, non-function commands) can be stopped; commands like <code>read</code> cannot be.</p>
<p>When a job is created, it is assigned a job number. For interactive shells, this number is printed inside “<code>[...]</code>”, followed by the process IDs of the processes in the job when an asynchronous command is run. A job may be referred to in the <code>bg</code>, <code>fg</code>, <code>jobs</code>, <code>kill</code> and <code>wait</code> commands either by the process ID of the last process in the command pipeline (as stored in the <code>$!</code> parameter) or by prefixing the job number with a percent sign (‘<code>%</code>’). Other percent sequences can also be used to refer to jobs:</p>
<dl> 
<dt>%+ | %% | %</dt> 
<dd>The most recently stopped job or, if there are no stopped jobs, the oldest running job.</dd> 
<dt>%-</dt> 
<dd>The job that would be the <code>%+</code> job if the latter did not exist.</dd> 
<dt>%<var>n</var></dt> 
<dd>The job with job number <var>n</var>.</dd> 
<dt>%?<var>string</var></dt> 
<dd>The job with its command containing the string <var>string</var> (an error occurs if multiple jobs are matched).</dd> 
<dt>%<var>string</var></dt> 
<dd>The job with its command starting with the string <var>string</var> (an error occurs if multiple jobs are matched).</dd>
</dl>
<p>When a job changes state (e.g. a background job finishes or foreground job is stopped), the shell prints the following status information:</p>
<p>[</p><p><var>number</var>] <var>flag status command</var></p>
<p>where...</p>
<dl> 
<dt><var>number</var></dt> 
<dd>is the job number of the job;</dd> 
<dt><var>flag</var></dt> 
<dd>is the ‘<code>+</code>’ or ‘<code>-</code>’ character if the job is the <code>%+</code> or <code>%-</code> job, respectively, or space if it is neither;</dd> 
<dt><var>status</var></dt> 
<dd>indicates the current state of the job and can be: <dl> 
<dt>Done [<var>number</var>]</dt> 
<dd>The job exited. <var>number</var> is the exit status of the job which is omitted if the status is zero.</dd> 
<dt>Running</dt> 
<dd>The job has neither stopped nor exited (note that running does not necessarily mean consuming CPU time — the process could be blocked waiting for some event).</dd> 
<dt>Stopped [<var>signal</var>]</dt> 
<dd>The job was stopped by the indicated <var>signal</var> (if no signal is given, the job was stopped by <code>SIGTSTP</code>).</dd> 
<dt><var>signal-description</var> [“core dumped”]</dt> 
<dd>The job was killed by a signal (e.g. memory fault, hangup); use <code>kill</code> <code>-l</code> for a list of signal descriptions. The “<code>core dumped</code>” message indicates the process created a core file.</dd> </dl> </dd> 
<dt><var>command</var></dt> 
<dd>is the command that created the process. If there are multiple processes in the job, each process will have a line showing its <var>command</var> and possibly its <var>status</var>, if it is different from the status of the previous process.</dd>
</dl>
<p>When an attempt is made to exit the shell while there are jobs in the stopped state, the shell warns the user that there are stopped jobs and does not exit. If another attempt is immediately made to exit the shell, the stopped jobs are sent a <code>SIGHUP</code> signal and the shell exits. Similarly, if the <code>nohup</code> option is not set and there are running jobs when an attempt is made to exit a login shell, the shell warns the user and does not exit. If another attempt is immediately made to exit the shell, the running jobs are sent a <code>SIGHUP</code> signal and the shell exits.</p> <h3>Terminal state</h3>
<p>The state of the controlling terminal can be modified by a command executed in the foreground, whether or not job control is enabled, but the modified terminal state is only kept past the job's lifetime and used for later command invocations if the command exits successfully (i.e. with an exit status of 0). When such a job is momentarily stopped or restarted, the terminal state is saved and restored, respectively, but it will not be kept afterwards. In interactive mode, when line editing is enabled, the terminal state is saved before being reconfigured by the shell for the line editor, then restored before running a command.</p> <h3>POSIX mode</h3>
<p>Entering <code>set</code> <code>-o</code> <code>posix</code> mode will cause <code>mksh</code> to behave even more POSIX compliant in places where the defaults or opinions differ. Note that <code>mksh</code> will still operate with unsigned 32-bit arithmetic; use <code>lksh</code> if arithmetic on the host <var>long</var> data type, complete with ISO C Undefined Behaviour, is required; refer to the <a href="/docs/linux/man/1-lksh/">lksh</a>(1) manual page for details. Most other historic, AT&amp;T UNIX <code>ksh</code>-compatible or opinionated differences can be disabled by using this mode; these are:</p>
<ul> <li>The incompatible GNU <code>bash</code> I/O redirection <code>&amp;&gt;</code><var>file</var> is not supported.</li> <li>File descriptors created by I/O redirections are inherited by child processes.</li> <li>Numbers with a leading digit zero are interpreted as octal.</li> <li>The <code>echo</code> builtin does not interpret backslashes and only supports the exact option <code>-n</code>.</li> <li>Alias expansion with a trailing space only reruns on command words.</li> <li>Tilde expansion follows POSIX instead of Korn shell rules.</li> <li>The exit status of <code>fg</code> is always 0.</li> <li><code>kill</code> <code>-l</code> only lists signal names, all in one line.</li> <li><code>getopts</code> does not accept options with a leading ‘<code>+</code>’.</li> <li><code>exec</code> skips builtins, functions and other commands and uses a <code>PATH</code> search to determine the utility to execute. Interactive shells do not exit on failure (note: the execution environment may be tainted).</li>
</ul> <h3>SH mode</h3>
<p>Compatibility mode; intended for use with legacy scripts that cannot easily be fixed; the changes are as follows:</p>
<ul> <li>The incompatible GNU <code>bash</code> I/O redirection <code>&amp;&gt;</code><var>file</var> is not supported.</li> <li>File descriptors created by I/O redirections are inherited by child processes.</li> <li>The <code>echo</code> builtin does not interpret backslashes and only supports the exact option <code>-n</code>, unless built with <code>-DMKSH_MIDNIGHTBSD01ASH_COMPAT</code>.</li> <li>The substitution operations ${<var>x</var>#<var>pat</var>}, ${<var>x</var>##<var>pat</var>}, ${<var>x</var>%<var>pat</var>}, and ${<var>x</var>%%<var>pat</var>} wrongly do not require a parenthesis to be escaped and do not parse extglobs.</li> <li>The getopt construct from <a href="/docs/linux/man/1-lksh/">lksh</a>(1) passes through the errorlevel.</li> <li><code>sh</code> <code>-c</code> eats a leading <code>--</code> if built with <code>-DMKSH_MIDNIGHTBSD01ASH_COMPAT</code>.</li>
</ul> <h3>Interactive input line editing</h3>
<p>The shell supports three modes of reading command lines from a <a href="/docs/linux/man/4-tty/">tty</a>(4) in an interactive session, controlled by the <code>emacs</code>, <code>gmacs</code> and <code>vi</code> options (at most one of these can be set at once). The default is <code>emacs</code>. Editing modes can be set explicitly using the <code>set</code> built-in. If none of these options are enabled, the shell simply reads lines using the normal <a href="/docs/linux/man/4-tty/">tty</a>(4) driver. If the <code>emacs</code> or <code>gmacs</code> option is set, the shell allows emacs-like editing of the command; similarly, if the <code>vi</code> option is set, the shell allows vi-like editing of the command. These modes are described in detail in the following sections.</p>
<p>In these editing modes, if a line is longer than the screen width (see the <code>COLUMNS</code> parameter), a ‘<code>&gt;</code>’, ‘<code>+</code>’ or ‘<code>&lt;</code>’ character is displayed in the last column indicating that there are more characters after, before and after, or before the current position, respectively. The line is scrolled horizontally as necessary.</p>
<p>Completed lines are pushed into the history, unless they begin with an IFS octet or IFS white space or are the same as the previous line.</p> <h3>Emacs editing mode</h3>
<p>When the <code>emacs</code> option is set, interactive input line editing is enabled. Warning: This mode is slightly different from the emacs mode in the original Korn shell. In this mode, various editing commands (typically bound to one or more control characters) cause immediate actions without waiting for a newline. Several editing commands are bound to particular control characters when the shell is invoked; these bindings can be changed using the <code>bind</code> command.</p>
<p>The following is a list of available editing commands. Each description starts with the name of the command, suffixed with a colon; a [<var>n</var>] (if the command can be prefixed with a count); and any keys the command is bound to by default, written using caret notation (e.g. the ASCII Esc character is written as <code>^[</code>) or terminal-specific indications. A count prefix for a command is entered using the sequence ^[<var>n</var>, where <var>n</var> is one or more digits. Unless otherwise specified, if a count is omitted, it defaults to 1.</p>
<p>Bigwords, as used below, are separated by spaces or tabs; words consist of alphanumerics, underscore (‘<code>_</code>’) or dollar sign (‘<code>$</code>’) characters.</p>
<p>Note that editing command names are used only with the <code>bind</code> command. Furthermore, many editing commands are useful only on terminals with a visible cursor. The user's <a href="/docs/linux/man/4-tty/">tty</a>(4) characters (e.g. <code>ERASE</code>) are bound to reasonable substitutes and override the default bindings; their customary values are shown in parentheses below. The default bindings were chosen to resemble corresponding Emacs key bindings:</p>
<dl> 
<dt>abort: INTR (^C), ^G</dt> 
<dd>Abort the current command, save it to the history, empty the line buffer and set the exit state to interrupted.</dd> 
<dt>auto-insert: [<var>n</var>]</dt> 
<dd>(Most ordinary characters are bound to this command.) Simply causes the character to appear as literal input.</dd> 
<dt>backward-bigword: [<var>n</var>] ^[B</dt> 
<dd>Moves the cursor backward to the beginning of the bigword.</dd> 
<dt>backward-char: [<var>n</var>] ^B, ^XD, ANSI-CurLeft, PC-CurLeft</dt> 
<dd>Moves the cursor backward <var>n</var> characters.</dd> 
<dt>backward-word: [<var>n</var>] ^[b, ANSI-Ctrl-CurLeft, ANSI-Alt-CurLeft</dt> 
<dd>Moves the cursor backward to the beginning of the word.</dd> 
<dt>beginning-of-history: ^[&lt;</dt> 
<dd>Moves to the beginning of the history.</dd> 
<dt>beginning-of-line: ^A, ANSI-Home, PC-Home</dt> 
<dd>Moves the cursor to the beginning of the edited input line.</dd> 
<dt>capitalise-bigword: [<var>n</var>] ^[C</dt> 
<dd>Uppercase the first character in the next <var>n</var> bigwords as below.</dd> 
<dt>capitalise-word: [<var>n</var>] ^[c</dt> 
<dd>Uppercase the first ASCII character in the next <var>n</var> words, leaving the cursor past the end of the last word.</dd> 
<dt>clear-screen: ^[^L</dt> 
<dd>Prints a compile-time configurable sequence to clear the screen and home the cursor, redraws the last line of the prompt string and the currently edited input line. The default sequence works for almost all standard terminals.</dd> 
<dt>comment: ^[#</dt> 
<dd>If the current line does not begin with a comment character, one is added at the beginning of the line and the line is entered (as if return had been pressed); otherwise, the existing comment characters are removed and the cursor is placed at the beginning of the line. Does not update the mark.</dd> 
<dt>complete: ^[^[</dt> 
<dd>Automatically completes as much as is unique of the command name or the file name containing the cursor. If the entire remaining command or file name is unique, a space is printed after its completion, unless it is a directory name in which case ‘<code>/</code>’ is appended. If there is no command or file name with the current partial word as its prefix, a bell character is output (usually causing a beep to be sounded).</dd> 
<dt>complete-command: ^X^[</dt> 
<dd>Automatically completes as much as is unique of the command name having the partial word up to the cursor as its prefix, as in the <code>complete</code> command above.</dd> 
<dt>complete-file: ^[^X</dt> 
<dd>Automatically completes as much as is unique of the file name having the partial word up to the cursor as its prefix, as in the <code>complete</code> command described above.</dd> 
<dt>complete-list: ^I, ^[=</dt> 
<dd>Complete as much as is possible of the current word and list the possible completions for it. If only one completion is possible, match as in the <code>complete</code> command above. Note that ^I is usually generated by the Tab (tabulator) key.</dd> 
<dt>delete-bigword-backward: [<var>n</var>] ^[H</dt> 
<dd>Deletes <var>n</var> bigwords before the cursor.</dd> 
<dt>delete-bigword-forward: [<var>n</var>] ^[D</dt> 
<dd>Deletes characters after the cursor up to the end of <var>n</var> bigwords.</dd> 
<dt>delete-char-backward: [<var>n</var>] ERASE (^H), ^?, ^H</dt> 
<dd>Deletes <var>n</var> characters before the cursor.</dd> 
<dt>delete-char-forward: [<var>n</var>] ANSI-Del, PC-Del</dt> 
<dd>Deletes <var>n</var> characters after the cursor.</dd> 
<dt>delete-word-backward: [<var>n</var>] Pfx1+ERASE (^[^H), WERASE (^W), ^[^?, ^[^H, ^[h</dt> 
<dd>Deletes <var>n</var> words before the cursor.</dd> 
<dt>delete-word-forward: [<var>n</var>] ^[d</dt> 
<dd>Deletes characters after the cursor up to the end of <var>n</var> words.</dd> 
<dt>down-history: [<var>n</var>] ^N, ^XB, ANSI-CurDown, PC-CurDown</dt> 
<dd>Scrolls the history buffer forward <var>n</var> lines (later). Each input line originally starts just after the last entry in the history buffer, so <code>down-history</code> is not useful until either <code>search-history</code>, <code>search-history-up</code> or <code>up-history</code> has been performed.</dd> 
<dt>downcase-bigword: [<var>n</var>] ^[L</dt> 
<dd>Lowercases the next <var>n</var> bigwords.</dd> 
<dt>downcase-word: [<var>n</var>] ^[l</dt> 
<dd>Lowercases the next <var>n</var> words.</dd> 
<dt>edit-line: [<var>n</var>] ^Xe</dt> 
<dd>Internally run the command <code>fc -e &quot;${VISUAL:-${EDITOR:-vi}}&quot;</code> <code>--</code> <var>n</var> <br/> on a temporary script file to interactively edit line <var>n</var> (if <var>n</var> is not specified, the current line); then, unless the editor invoked exits nonzero but even if the script was not changed, execute the resulting script as if typed on the command line; both the edited (resulting) and original lines are added onto history.</dd> 
<dt>end-of-history: ^[&gt;</dt> 
<dd>Moves to the end of the history.</dd> 
<dt>end-of-line: ^E, ANSI-End, PC-End</dt> 
<dd>Moves the cursor to the end of the input line.</dd> 
<dt>eot: ^_</dt> 
<dd>Acts as an end-of-file; this is useful because edit-mode input disables normal terminal input canonicalisation.</dd> 
<dt>eot-or-delete: [<var>n</var>] EOF (^D)</dt> 
<dd>If alone on a line, same as <code>eot</code>, otherwise, <code>delete-char-forward</code>.</dd> 
<dt>error: (not bound)</dt> 
<dd>Error (ring the bell).</dd> 
<dt>evaluate-region: ^[^E</dt> 
<dd>Evaluates the text between the mark and the cursor position (the entire line if no mark is set) as function substitution (if it cannot be parsed, the editing state is unchanged and the bell is rung to signal an error); $? is updated accordingly.</dd> 
<dt>exchange-point-and-mark: ^X^X</dt> 
<dd>Places the cursor where the mark is and sets the mark to where the cursor was.</dd> 
<dt>expand-file: ^[*</dt> 
<dd>Appends a ‘<code>*</code>’ to the current word and replaces the word with the result of performing file globbing on the word. If no files match the pattern, the bell is rung.</dd> 
<dt>forward-bigword: [<var>n</var>] ^[F</dt> 
<dd>Moves the cursor forward to the end of the <var>n</var>th bigword.</dd> 
<dt>forward-char: [<var>n</var>] ^F, ^XC, ANSI-CurRight, PC-CurRight</dt> 
<dd>Moves the cursor forward <var>n</var> characters.</dd> 
<dt>forward-word: [<var>n</var>] ^[f, ANSI-Ctrl-CurRight, ANSI-Alt-CurRight</dt> 
<dd>Moves the cursor forward to the end of the <var>n</var>th word.</dd> 
<dt>goto-history: [<var>n</var>] ^[g</dt> 
<dd>Goes to history number <var>n</var>.</dd> 
<dt>kill-line: KILL (^U)</dt> 
<dd>Deletes the entire input line and unsets the mark.</dd> 
<dt>kill-region: ^[^W</dt> 
<dd>Deletes the input between the cursor and the mark. Note: this used to be bound to ^W like in Emacs, which is usually taken by <code>WERASE</code> though, so it was moved.</dd> 
<dt>kill-to-eol: [<var>n</var>] ^K</dt> 
<dd>Deletes the input from the cursor to the end of the line if <var>n</var> is not specified; otherwise deletes characters between the cursor and column <var>n</var>.</dd> 
<dt>list: ^[?</dt> 
<dd>Prints a sorted, columnated list of command names or file names (if any) that can complete the partial word containing the cursor. Directory names have ‘<code>/</code>’ appended to them.</dd> 
<dt>list-command: ^X?</dt> 
<dd>Prints a sorted, columnated list of command names (if any) that can complete the partial word containing the cursor.</dd> 
<dt>list-file: ^X^Y</dt> 
<dd>Prints a sorted, columnated list of file names (if any) that can complete the partial word containing the cursor. File type indicators are appended as described under <code>list</code> above.</dd> 
<dt>newline: ^J, ^M</dt> 
<dd>Causes the current input line to be processed by the shell. The current cursor position may be anywhere on the line.</dd> 
<dt>newline-and-next: ^O</dt> 
<dd>Causes the current input line to be processed by the shell, and the next line from history becomes the current line. This is only useful after an <code>up-history</code>, <code>search-history</code> or <code>search-history-up</code>.</dd> 
<dt>no-op: QUIT (^\)</dt> 
<dd>This does nothing.</dd> 
<dt>prefix-1: ^[</dt> 
<dd>Introduces a 2-character command sequence.</dd> 
<dt>prefix-2: ^X, ^[[, ^[O</dt> 
<dd>Introduces a multi-character command sequence.</dd> 
<dt>prefix-3: ^@</dt> 
<dd>Introduces a PC keyboard scancode.</dd> 
<dt>prev-hist-bigword: [<var>n</var>] ^[., ^[_</dt> 
<dd>If no count is given, the last bigword, otherwise the (<var>n</var>+1)th bigword of the previous line is inserted at the cursor, and the mark is set to the beginning of the inserted word. When invoked repeatedly, the inserted text is replaced by the corresponding bigword from the second-last, third-last, etc. line.</dd> 
<dt>quote: ^^, ^V</dt> 
<dd>The following character is taken literally rather than as an editing command.</dd> 
<dt>quote-region: ^[Q</dt> 
<dd>Escapes the text between the mark and the cursor position (the entire line if no mark is set) into a shell command argument.</dd> 
<dt>redraw: ^L</dt> 
<dd>Reprints the last line of the prompt string and the current input line on a new line.</dd> 
<dt>search-character-backward: [<var>n</var>] ^[^]</dt> 
<dd>Search backward in the current line for the <var>n</var>th occurrence of the next character typed.</dd> 
<dt>search-character-forward: [<var>n</var>] ^]</dt> 
<dd>Search forward in the current line for the <var>n</var>th occurrence of the next character typed.</dd> 
<dt>search-history: ^R</dt> 
<dd>Enter incremental search mode. The internal history list is searched backwards for commands matching the input. An initial ‘<code>^</code>’ in the search string anchors the search at the beginning of the line. The escape key will leave search mode. Other commands, including sequences of escape as <code>prefix-1</code> followed by a <code>prefix-1</code> or <code>prefix-2</code> key, will be executed after leaving search mode. The <code>abort</code> (^G) command will restore the input line from before search started. Successive <code>search-history</code> commands continue searching backward to the following previous occurrence of the pattern. The history buffer retains only a finite number of lines; the oldest are discarded as necessary.</dd> 
<dt>search-history-down: ANSI-PgDn, PC-PgDn</dt> 
<dd>Search forwards (this command is only useful after an <code>up-history</code>, <code>search-history-up</code> or <code>search-history</code>) through the history buffer for commands whose beginning matches the portion of the input line before the cursor. When used on an empty line, this has the same effect as <code>down-history</code>.</dd> 
<dt>search-history-up: ANSI-PgUp, PC-PgUp</dt> 
<dd>Search backwards through the history buffer for commands whose beginning matches the portion of the input line before the cursor. When used on an empty line, this has the same effect as <code>up-history</code>.</dd> 
<dt>set-arg: ^[0 .. ^[9</dt> 
<dd>Mapped to begin prefixing a count to a command.</dd> 
<dt>set-mark-command: ^[⟨space⟩</dt> 
<dd>Set the mark at the cursor position.</dd> 
<dt>transpose-chars: ^T</dt> 
<dd>If at the end of line or, if the <code>gmacs</code> option is set, this exchanges the two previous characters; otherwise, it exchanges the previous and current characters and moves the cursor one character to the right.</dd> 
<dt>up-history: [<var>n</var>] ^P, ^XA, ANSI-CurUp, PC-CurUp</dt> 
<dd>Scrolls the history buffer backward <var>n</var> lines (earlier).</dd> 
<dt>upcase-bigword: [<var>n</var>] ^[U</dt> 
<dd>Uppercase the next <var>n</var> bigwords.</dd> 
<dt>upcase-word: [<var>n</var>] ^[u</dt> 
<dd>Uppercase the next <var>n</var> words.</dd> 
<dt>version: ^[^V</dt> 
<dd>Display the version of <code>mksh</code>. The current edit buffer is restored as soon as a key is pressed. The restoring keypress is processed, unless it is a space.</dd> 
<dt>vt100-hack: ^[[1</dt> 
<dd>Mapped to internally represent some longer key sequences.</dd> 
<dt>yank: ^Y</dt> 
<dd>Inserts the most recently killed text string at the current cursor position.</dd> 
<dt>yank-pop: ^[y</dt> 
<dd>Immediately after a <code>yank</code>, replaces the inserted text string with the next previously killed text string.</dd>
</dl>
<p>The tab completion escapes characters the same way as the following code:</p> <pre>print -nr -- &quot;${x@/[\&quot;-\$\&amp;-*:-?[\\\`\{-\~${IFS-$' \t\n'}]/\\$KSH_MATCH}&quot;</pre> <h3>Vi editing mode</h3>
<p><i>Note:</i> The vi command-line editing mode has not yet been brought up to the same quality and feature set as the emacs mode. It is 8-bit clean but specifically does not support UTF-8 or MBCS.</p>
<p>The vi command-line editor in <code>mksh</code> has basically the same commands as the <a href="/docs/linux/man/1-vi/">vi</a>(1) editor with the following exceptions:</p>
<ul> <li>You start out in insert mode.</li> <li>There are file name and command completion commands: =, \, *, ^X, ^E, ^F and, optionally, ⟨Tab⟩ and ⟨Esc⟩.</li> <li>The <code>_</code> command is different (in <code>mksh</code>, it is the last argument command; in <a href="/docs/linux/man/1-vi/">vi</a>(1) it goes to the start of the current line).</li> <li>The <code>/</code> and <code>G</code> commands move in the opposite direction to the <code>j</code> command.</li> <li>Commands which don't make sense in a single line editor are not available (e.g. screen movement commands and <a href="/docs/linux/man/1-ex/">ex</a>(1)-style colon (<code>:</code>) commands).</li>
</ul>
<p>Like <a href="/docs/linux/man/1-vi/">vi</a>(1), there are two modes: “insert” mode and “command” mode. In insert mode, most characters are simply put in the buffer at the current cursor position as they are typed; however, some characters are treated specially. In particular, the following characters are taken from current <a href="/docs/linux/man/4-tty/">tty</a>(4) settings (see <a href="/docs/linux/man/1-stty/">stty</a>(1)) and have their usual meaning (normal values are in parentheses): kill (^U), erase (^?), werase (^W), eof (^D), intr (^C) and quit (^\). In addition to the above, the following characters are also treated specially in insert mode:</p>
<dl> 
<dt>^E</dt> 
<dd>Command and file name enumeration (see below).</dd> 
<dt>^F</dt> 
<dd>Command and file name completion (see below). If used twice in a row, the list of possible completions is displayed; if used a third time, the completion is undone.</dd> 
<dt>^H</dt> 
<dd>Erases previous character.</dd> 
<dt>^J | ^M</dt> 
<dd>End of line. The current line is read, parsed and executed by the shell.</dd> 
<dt>^V</dt> 
<dd>Literal next. The next character typed is not treated specially (can be used to insert the characters being described here).</dd> 
<dt>^X</dt> 
<dd>Command and file name expansion (see below).</dd> 
<dt>⟨Esc⟩</dt> 
<dd>Puts the editor in command mode (see below).</dd> 
<dt>⟨Tab⟩</dt> 
<dd>Optional file name and command completion (see <code>^F</code> above), enabled with <code>set</code> <code>-o</code> <code>vi-tabcomplete</code>.</dd>
</dl>
<p>In command mode, each character is interpreted as a command. Characters that don't correspond to commands, are illegal combinations of commands, or are commands that can't be carried out, all cause beeps. In the following command descriptions, an [<var>n</var>] indicates the command may be prefixed by a number (e.g. <code>10l</code> moves right 10 characters); if no number prefix is used, <var>n</var> is assumed to be 1 unless otherwise specified. The term “current position” refers to the position between the cursor and the character preceding the cursor. A “word” is a sequence of letters, digits and underscore characters or a sequence of non-letter, non-digit, non-underscore and non-whitespace characters (e.g. “<code>ab2*&amp;^</code>” contains two words) and a “big-word” is a sequence of non-whitespace characters.</p>
<p>Special <code>mksh</code> vi commands:</p>
<p>The following commands are not in, or are different from, the normal vi file editor:</p>
<dl> 
<dt>[<var>n</var>]_</dt> 
<dd>Insert a space followed by the <var>n</var>th big-word from the last command in the history at the current position and enter insert mode; if <var>n</var> is not specified, the last word is inserted.</dd> 
<dt>#</dt> 
<dd>Insert the comment character (‘<code>#</code>’) at the start of the current line and return the line to the shell (equivalent to <code>I#^J</code>).</dd> 
<dt>[<var>n</var>]g</dt> 
<dd>Like <code>G</code>, except if <var>n</var> is not specified, it goes to the most recent remembered line.</dd> 
<dt>[<var>n</var>]v</dt> 
<dd>Internally run the command <code>fc -e &quot;${VISUAL:-${EDITOR:-vi}}&quot;</code> <code>--</code> <var>n</var> <br/> on a temporary script file to interactively edit line <var>n</var> (if <var>n</var> is not specified, the current line); then, unless the editor invoked exits nonzero but even if the script was not changed, execute the resulting script as if typed on the command line; both the edited (resulting) and original lines are added onto history.</dd> 
<dt>* and ^X</dt> 
<dd>Command or file name expansion is applied to the current big-word (with an appended ‘<code>*</code>’ if the word contains no file globbing characters) — the big-word is replaced with the resulting words. If the current big-word is the first on the line or follows one of the characters ‘<code>;</code>’, ‘<code>|</code>’, ‘<code>&amp;</code>’, ‘<code>(</code>’ or ‘<code>)</code>’ and does not contain a slash (‘<code>/</code>’), then command expansion is done; otherwise file name expansion is done. Command expansion will match the big-word against all aliases, functions and built-in commands as well as any executable files found by searching the directories in the <code>PATH</code> parameter. File name expansion matches the big-word against the files in the current directory. After expansion, the cursor is placed just past the last word and the editor is in insert mode.</dd> 
<dt>[<var>n</var>]\, [<var>n</var>]^F, [<var>n</var>]⟨Tab⟩, and [<var>n</var>]⟨Esc⟩</dt> 
<dd>Command/file name completion. Replace the current big-word with the longest unique match obtained after performing command and file name expansion. ⟨Tab⟩ is only recognised if the <code>vi-tabcomplete</code> option is set, while ⟨Esc⟩ is only recognised if the <code>vi-esccomplete</code> option is set (see <code>set</code> <code>-o</code>). If <var>n</var> is specified, the <var>n</var>th possible completion is selected (as reported by the command/file name enumeration command).</dd> 
<dt>= and ^E</dt> 
<dd>Command/file name enumeration. List all the commands or files that match the current big-word.</dd> 
<dt>^V</dt> 
<dd>Display the version of <code>mksh</code>. The current edit buffer is restored as soon as a key is pressed. The restoring keypress is ignored.</dd> 
<dt>@<var>c</var></dt> 
<dd>Macro expansion. Execute the commands found in the alias <code>_</code><var>c</var>.</dd>
</dl>
<p>Intra-line movement commands:</p>
<dl> 
<dt>[<var>n</var>]h and [<var>n</var>]^H</dt> 
<dd>Move left <var>n</var> characters.</dd> 
<dt>[<var>n</var>]l and [<var>n</var>]⟨space⟩</dt> 
<dd>Move right <var>n</var> characters.</dd> 
<dt>0</dt> 
<dd>Move to column 0.</dd> 
<dt>^</dt> 
<dd>Move to the first non-whitespace character.</dd> 
<dt>[<var>n</var>]|</dt> 
<dd>Move to column <var>n</var>.</dd> 
<dt>$</dt> 
<dd>Move to the last character.</dd> 
<dt>[<var>n</var>]b</dt> 
<dd>Move back <var>n</var> words.</dd> 
<dt>[<var>n</var>]B</dt> 
<dd>Move back <var>n</var> big-words.</dd> 
<dt>[<var>n</var>]e</dt> 
<dd>Move forward to the end of the word, <var>n</var> times.</dd> 
<dt>[<var>n</var>]E</dt> 
<dd>Move forward to the end of the big-word, <var>n</var> times.</dd> 
<dt>[<var>n</var>]w</dt> 
<dd>Move forward <var>n</var> words.</dd> 
<dt>[<var>n</var>]W</dt> 
<dd>Move forward <var>n</var> big-words.</dd> 
<dt>%</dt> 
<dd>Find match. The editor looks forward for the nearest parenthesis, bracket or brace and then moves the cursor to the matching parenthesis, bracket or brace.</dd> 
<dt>[<var>n</var>]f<var>c</var></dt> 
<dd>Move forward to the <var>n</var>th occurrence of the character <var>c</var>.</dd> 
<dt>[<var>n</var>]F<var>c</var></dt> 
<dd>Move backward to the <var>n</var>th occurrence of the character <var>c</var>.</dd> 
<dt>[<var>n</var>]t<var>c</var></dt> 
<dd>Move forward to just before the <var>n</var>th occurrence of the character <var>c</var>.</dd> 
<dt>[<var>n</var>]T<var>c</var></dt> 
<dd>Move backward to just before the <var>n</var>th occurrence of the character <var>c</var>.</dd> 
<dt>[<var>n</var>];</dt> 
<dd>Repeats the last <code>f</code>, <code>F</code>, <code>t</code> or <code>T</code> command.</dd> 
<dt>[<var>n</var>],</dt> 
<dd>Repeats the last <code>f</code>, <code>F</code>, <code>t</code> or <code>T</code> command, but moves in the opposite direction.</dd>
</dl>
<p>Inter-line movement commands:</p>
<dl> 
<dt>[<var>n</var>]j, [<var>n</var>]+, and [<var>n</var>]^N</dt> 
<dd>Move to the <var>n</var>th next line in the history.</dd> 
<dt>[<var>n</var>]k, [<var>n</var>]-, and [<var>n</var>]^P</dt> 
<dd>Move to the <var>n</var>th previous line in the history.</dd> 
<dt>[<var>n</var>]G</dt> 
<dd>Move to line <var>n</var> in the history; if <var>n</var> is not specified, the number of the first remembered line is used.</dd> 
<dt>[<var>n</var>]g</dt> 
<dd>Like <code>G</code>, except if <var>n</var> is not specified, it goes to the most recent remembered line.</dd> 
<dt>[<var>n</var>]/<var>string</var></dt> 
<dd>Search backward through the history for the <var>n</var>th line containing <var>string</var>; if <var>string</var> starts with ‘<code>^</code>’, the remainder of the string must appear at the start of the history line for it to match.</dd> 
<dt>[<var>n</var>]?<var>string</var></dt> 
<dd>Same as <code>/</code>, except it searches forward through the history.</dd> 
<dt>[<var>n</var>]n</dt> 
<dd>Search for the <var>n</var>th occurrence of the last search string; the direction of the search is the same as the last search.</dd> 
<dt>[<var>n</var>]N</dt> 
<dd>Search for the <var>n</var>th occurrence of the last search string; the direction of the search is the opposite of the last search.</dd> 
<dt><var>ANSI-CurUp</var>, <var>PC-PgUp</var></dt> 
<dd>Take the characters from the beginning of the line to the current cursor position as search string and do a history search, backwards, for lines beginning with this string; keep the cursor position. This works only in insert mode and keeps it enabled.</dd> 
<dt><var>ANSI-CurDown</var>, <var>PC-PgDn</var></dt> 
<dd>Take the characters from the beginning of the line to the current cursor position as search string and do a history search, forwards, for lines beginning with this string; keep the cursor position. This works only in insert mode and keeps it enabled.</dd>
</dl>
<p>Edit commands</p>
<dl> 
<dt>[<var>n</var>]a</dt> 
<dd>Append text <var>n</var> times; goes into insert mode just after the current position. The append is only replicated if command mode is re-entered i.e. ⟨Esc⟩ is used.</dd> 
<dt>[<var>n</var>]A</dt> 
<dd>Same as <code>a</code>, except it appends at the end of the line.</dd> 
<dt>[<var>n</var>]i</dt> 
<dd>Insert text <var>n</var> times; goes into insert mode at the current position. The insertion is only replicated if command mode is re-entered i.e. ⟨Esc⟩ is used.</dd> 
<dt>[<var>n</var>]I</dt> 
<dd>Same as <code>i</code>, except the insertion is done just before the first non-blank character.</dd> 
<dt>[<var>n</var>]s</dt> 
<dd>Substitute the next <var>n</var> characters (i.e. delete the characters and go into insert mode).</dd> 
<dt>S</dt> 
<dd>Substitute whole line. All characters from the first non-blank character to the end of the line are deleted and insert mode is entered.</dd> 
<dt>[<var>n</var>]c<var>move-cmd</var></dt> 
<dd>Change from the current position to the position resulting from <var>n move-cmd</var>s (i.e. delete the indicated region and go into insert mode); if <var>move-cmd</var> is <code>c</code>, the line starting from the first non-blank character is changed.</dd> 
<dt>C</dt> 
<dd>Change from the current position to the end of the line (i.e. delete to the end of the line and go into insert mode).</dd> 
<dt>[<var>n</var>]x</dt> 
<dd>Delete the next <var>n</var> characters.</dd> 
<dt>[<var>n</var>]X</dt> 
<dd>Delete the previous <var>n</var> characters.</dd> 
<dt>D</dt> 
<dd>Delete to the end of the line.</dd> 
<dt>[<var>n</var>]d<var>move-cmd</var></dt> 
<dd>Delete from the current position to the position resulting from <var>n move-cmd</var>s; <var>move-cmd</var> is a movement command (see above) or <code>d</code>, in which case the current line is deleted.</dd> 
<dt>[<var>n</var>]r<var>c</var></dt> 
<dd>Replace the next <var>n</var> characters with the character <var>c</var>.</dd> 
<dt>[<var>n</var>]R</dt> 
<dd>Replace. Enter insert mode but overwrite existing characters instead of inserting before existing characters. The replacement is repeated <var>n</var> times.</dd> 
<dt>[<var>n</var>]~</dt> 
<dd>Change the case of the next <var>n</var> characters.</dd> 
<dt>[<var>n</var>]y<var>move-cmd</var></dt> 
<dd>Yank from the current position to the position resulting from <var>n move-cmd</var>s into the yank buffer; if <var>move-cmd</var> is <code>y</code>, the whole line is yanked.</dd> 
<dt>Y</dt> 
<dd>Yank from the current position to the end of the line.</dd> 
<dt>[<var>n</var>]p</dt> 
<dd>Paste the contents of the yank buffer just after the current position, <var>n</var> times.</dd> 
<dt>[<var>n</var>]P</dt> 
<dd>Same as <code>p</code>, except the buffer is pasted at the current position.</dd>
</dl>
<p>Miscellaneous vi commands</p>
<dl> 
<dt>^J and ^M</dt> 
<dd>The current line is read, parsed and executed by the shell.</dd> 
<dt>^L and ^R</dt> 
<dd>Redraw the current line.</dd> 
<dt>[<var>n</var>].</dt> 
<dd>Redo the last edit command <var>n</var> times.</dd> 
<dt>u</dt> 
<dd>Undo the last edit command.</dd> 
<dt>U</dt> 
<dd>Undo all changes that have been made to the current line.</dd> 
<dt>PC Home, End, Del and cursor keys</dt> 
<dd>They move as expected, both in insert and command mode.</dd> 
<dt><var>intr</var> and <var>quit</var></dt> 
<dd>The interrupt and quit terminal characters cause the current line to be removed to the history and a new prompt to be printed.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.mkshrc</dt> 
<dd>User mkshrc profile (non-privileged interactive shells); see Startup files. The location can be changed at compile time (e.g. for embedded systems); AOSP Android builds use /system/etc/mkshrc.</dd> 
<dt>~/.profile</dt> 
<dd>User profile (non-privileged login shells); see Startup files near the top of this manual.</dd> 
<dt>/etc/profile</dt> 
<dd>System profile (login shells); see Startup files.</dd> 
<dt>/etc/shells</dt> 
<dd>Shell database.</dd> 
<dt>/etc/suid_profile</dt> 
<dd>Privileged shells' profile (sugid); see Startup files.</dd>
</dl>
<p>Note: On Android, /system/etc/ contains the system and suid profile.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-awk/">awk</a>(1), <a href="/docs/linux/man/1-cat/">cat</a>(1), <a href="/docs/linux/man/1-ed/">ed</a>(1), <a href="/docs/linux/man/1-getopt/">getopt</a>(1), <a href="/docs/linux/man/1-lksh/">lksh</a>(1), <a href="/docs/linux/man/1-sed/">sed</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-stty/">stty</a>(1), <a href="/docs/linux/man/2-dup/">dup</a>(2), <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/2-getgid/">getgid</a>(2), <a href="/docs/linux/man/2-getuid/">getuid</a>(2), <a href="/docs/linux/man/2-mknod/">mknod</a>(2), mkfifo(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-rename/">rename</a>(2), <a href="/docs/linux/man/2-wait/">wait</a>(2), <a href="/docs/linux/man/3-getopt/">getopt</a>(3), <a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a>(3), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3), <a href="/docs/linux/man/3-signal/">signal</a>(3), <a href="/docs/linux/man/3-system/">system</a>(3), <a href="/docs/linux/man/4-tty/">tty</a>(4), <a href="/docs/linux/man/5-shells/">shells</a>(5), <a href="/docs/linux/man/7-environ/">environ</a>(7), script(7), <a href="/docs/linux/man/7-utf-8/">utf-8</a>(7), mknod(8)</p>
<p>The FAQ at http://www.mirbsd.org/mksh-faq.htm or in the /usr/share/doc/mksh/FAQ.htm file.</p>
<p>http://www.mirbsd.org/ksh-chan.htm</p>
<p><cite>Morris Bolsky, <i>The KornShell Command and Programming Language</i>, <i>Prentice Hall PTR</i>, xvi + 356 pages, 1989, ISBN 978-0-13-516972-8 (0-13-516972-0).</cite></p>
<p><cite>Morris I. Bolsky and David G. Korn, <i>The New KornShell Command and Programming Language (2nd Edition)</i>, <i>Prentice Hall PTR</i>, xvi + 400 pages, 1995, ISBN 978-0-13-182700-4 (0-13-182700-6).</cite></p>
<p><cite>Stephen G. Kochan and Patrick H. Wood, <i>UNIX Shell Programming</i>, <i>Sams</i>, 3rd Edition, xiii + 437 pages, 2003, ISBN 978-0-672-32490-1 (0-672-32490-3).</cite></p>
<p><cite>IEEE Inc., IEEE Standard for Information Technology — Portable Operating System Interface (POSIX), <i>IEEE Press</i>, Part 2: Shell and Utilities, xvii + 1195 pages, 1993, ISBN 978-1-55937-255-8 (1-55937-255-9).</cite></p>
<p><cite>Bill Rosenblatt, <i>Learning the Korn Shell</i>, <i>O'Reilly</i>, 360 pages, 1993, ISBN 978-1-56592-054-5 (1-56592-054-6).</cite></p>
<p><cite>Bill Rosenblatt and Arnold Robbins, <i>Learning the Korn Shell, Second Edition</i>, <i>O'Reilly</i>, 432 pages, 2002, ISBN 978-0-596-00195-7 (0-596-00195-9).</cite></p>
<p><cite>Barry Rosenberg, <i>KornShell Programming Tutorial</i>, <i>Addison-Wesley Professional</i>, xxi + 324 pages, 1991, ISBN 978-0-201-56324-5 (0-201-56324-X).</cite></p> <h2>AUTHORS</h2>
<p><code>The MirBSD Korn Shell</code> is developed by mirabilos (formerly The MirOS Project.) This shell is based on the public domain 7th edition Bourne shell clone by Charles Forsyth, who kindly agreed to, in countries where the Public Domain status of the work may not be valid, grant a copyright licence to the general public to deal in the work without restriction and permission to sublicence derivatives under the terms of any OSI-approved Open Source licence, and parts of the BRL shell by Doug A. Gwyn, Doug Kingston, Ron Natalie, Arnold Robbins, Lou Salkind and others. The first release of <code>pdksh</code> was created by Eric Gisin, and it was subsequently maintained by John R. MacMillan, Simon J. Gerraty and Michael Rendell. The effort by Debian, OpenBSD, and other contributors including our users, to improve the shell is appreciated. See the documentation, website and the CVS repository (source code) for details.</p>
<p><code>mksh-os2</code> is developed by KO Myung-Hun &lt;<a href="mailto:komh@chollian.net">komh@chollian.net</a>&gt;.</p>
<p><code>mksh-w32</code> is developed by Michael Langguth &lt;<a href="mailto:mail@michael-langguth.de">mail@michael-langguth.de</a>&gt;.</p>
<p><code>mksh</code>/z/OS is contributed by Daniel Richard G. &lt;<a href="mailto:skunk@iSKUNK.ORG">skunk@iSKUNK.ORG</a>&gt;.</p>
<p>The BSD daemon is Copyright © Marshall Kirk McKusick. The complete legalese is at: http://www.mirbsd.org/TaC-mksh.txt</p> <h2>CAVEATS</h2>
<p><code>mksh</code> provides a consistent, clear interface normally. This may deviate from POSIX in historic or opinionated places. <code>set</code> <code>-o</code> <code>posix</code> (see POSIX mode for details) will make the shell more conformant, but mind the FAQ (see SEE ALSO), especially regarding locales. <code>mksh</code> (but not <code>lksh</code>) provides a consistent 32-bit integer arithmetic implementation, both signed and unsigned, with sign of the result of a remainder operation and wraparound defined, even (defying POSIX) on 36-bit and 64-bit systems.</p>
<p><code>mksh</code> currently uses OPTU-16 internally, which is the same as UTF-8 and CESU-8 with 0000..FFFD being valid codepoints; raw octets map to U+EF80..U+EFFF. <i>Future compatibility note</i>: mksh R60 will use full 21-bit UTF-8 and map raw octets to U-001BBB80..U-001BBBFF instead.</p> <h2>BUGS</h2>
<p>Suspending (using ^Z) pipelines like the one below will only suspend the currently running part of the pipeline; in this example, “<code>fubar</code>” is immediately printed on suspension (but not later after an <code>fg</code>).</p> <pre>$ /bin/sleep 666 &amp;&amp; echo fubar</pre> <p>The truncation process involved when changing <code>HISTFILE</code> does not free old history entries (leaks memory) and leaks old entries into the new history if their line numbers are not overwritten by same-number entries from the persistent history file; truncating the on-disc file to <code>HISTSIZE</code> lines has always been broken and prone to history file corruption when multiple shells are accessing the file; the rollover process for the in-memory portion of the history is slow, should use <a href="/docs/linux/man/3-memmove/">memmove</a>(3).</p>
<p>This document attempts to describe <code>mksh R59-CURRENT</code> and up, with vendor patches from Debian, compiled without any options impacting functionality, such as <code>MKSH_SMALL</code>, when not called as /bin/sh which, on some systems only, enables <code>set</code> <code>-o</code> <code>posix</code> or <code>set</code> <code>-o</code> <code>sh</code> automatically (whose behaviour differs across targets), for an operating environment supporting all of its advanced needs.</p>
<p>Please report bugs in <code>mksh</code> in the <code>#!/bin/mksh</code> channel, on IRC; note the information at: http://www.mirbsd.org/mksh-faq.htm#contact</p>
