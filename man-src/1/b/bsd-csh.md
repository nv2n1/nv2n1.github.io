---

title: "bsd-csh(1)"
name: "bsd-csh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsd-csh/"
description: "csh – a shell (command interpreter) with C-like syntax"
---

<p><code>csh</code> – a shell (command interpreter) with C-like syntax</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>csh</code></td> <td>[<code>-bcefimnstVvXx</code>] [<var>argument ...</var>]</td> </tr>
</table><table> <tr> <td><code>csh</code></td> <td>[<code>-l</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>csh</code> is a command language interpreter incorporating a history mechanism (see History substitutions), job control facilities (see Jobs), interactive file name and user name completion (see File name completion), and a C-like syntax. It is used both as an interactive login shell and a shell script command processor.</p> <h3>Argument list processing</h3>
<p>If the first argument (argument 0) to the shell is a dash (‘-’), then this is a login shell. A login shell also can be specified by invoking the shell with the <code>-l</code> flag as the only argument.</p>
<p>The rest of the flag arguments are interpreted as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>This flag forces a “break” from option processing, causing any further shell arguments to be treated as non-option arguments. The remaining arguments will not be interpreted as shell options. This may be used to pass options to a shell script without confusion or possible subterfuge. The shell will not run a set-user-ID script without this option.</dd> 
<dt><code>-c</code></dt> 
<dd>Commands are read from the (single) following argument which must be present. Any remaining arguments are placed in <var>argv</var>.</dd> 
<dt><code>-e</code></dt> 
<dd>The shell exits if any invoked command terminates abnormally or yields a non-zero exit status.</dd> 
<dt><code>-f</code></dt> 
<dd>The shell will start faster, because it will not execute user or system startup files, load saved history or perform command hashing. Note: if the environment variable <code>HOME</code> is not set, fast startup is the default.</dd> 
<dt><code>-i</code></dt> 
<dd>The shell is interactive and prompts for its top-level input, even if it appears not to be a terminal. Shells are interactive without this option if their inputs and outputs are terminals.</dd> 
<dt><code>-l</code></dt> 
<dd>The shell is a login shell (only applicable if <code>-l</code> is the only flag specified).</dd> 
<dt><code>-m</code></dt> 
<dd>Read .cshrc, regardless of its owner and group. This option is dangerous and should only be used by <a href="/docs/linux/man/1-su/">su</a>(1).</dd> 
<dt><code>-n</code></dt> 
<dd>Commands are parsed, but not executed. This aids in syntactic checking of shell scripts. When used interactively, the shell can be terminated by pressing control-D (end-of-file character), since <code>exit</code> will not work.</dd> 
<dt><code>-s</code></dt> 
<dd>Command input is taken from the standard input.</dd> 
<dt><code>-t</code></dt> 
<dd>A single line of input is read and executed. A backslash (‘<code>\</code>’) may be used to escape the newline at the end of this line and continue onto another line.</dd> 
<dt><code>-V</code></dt> 
<dd>Causes the <var>verbose</var> variable to be set even before .cshrc is executed.</dd> 
<dt><code>-v</code></dt> 
<dd>Causes the <var>verbose</var> variable to be set, with the effect that command input is echoed after history substitution.</dd> 
<dt><code>-X</code></dt> 
<dd>Causes the <var>echo</var> variable to be set even before .cshrc is executed.</dd> 
<dt><code>-x</code></dt> 
<dd>Causes the <var>echo</var> variable to be set, so that commands are echoed immediately before execution.</dd>
</dl>
<p>After processing of flag arguments, if arguments remain but none of the <code>-c</code>, <code>-i</code>, <code>-s</code>, or <code>-t</code> options were given, the first argument is taken as the name of a file of commands to be executed. The shell opens this file, and saves its name for possible resubstitution by ‘$0’. Since many systems use either the standard version 6 or version 7 shells whose shell scripts are not compatible with this shell, the shell will execute such a “standard” shell if the first character of a script is not a hash mark (‘<code>#</code>’); i.e., if the script does not start with a comment. Remaining arguments initialize the variable <var>argv</var>.</p>
<p>An instance of <code>csh</code> begins by executing commands from the file /etc/csh.cshrc and, if this is a login shell, /etc/csh.login. It then executes commands from .cshrc in the home directory of the invoker, and, if this is a login shell, the file .login in the same location. It is typical for users on CRTs to put the command <code>stty crt</code> in their .login file, and to also invoke <a href="/docs/linux/man/1-tset/">tset</a>(1) there.</p>
<p>In the normal case, the shell will begin reading commands from the terminal, prompting with ‘% ’. Processing of arguments and the use of the shell to process files containing command scripts will be described later.</p>
<p>The shell repeatedly performs the following actions: a line of command input is read and broken into “words”. This sequence of words is placed on the command history list and parsed. Finally each command in the current line is executed.</p>
<p>When a login shell terminates, it executes commands from the files .logout in the user's home directory and /etc/csh.logout.</p> <h3>Lexical structure</h3>
<p>The shell splits input lines into words at blanks and tabs with the following exceptions. The characters ‘<code>&amp;</code>’, ‘<code>|</code>’, ‘<code>;</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>(</code>’, and ‘<code>)</code>’ form separate words. If doubled in ‘<code>&amp;&amp;</code>’, ‘<code>||</code>’, ‘<code>&lt;&lt;</code>’, or ‘<code>&gt;&gt;</code>’, these pairs form single words. These parser metacharacters may be made part of other words, or have their special meaning prevented, by preceding them with a backslash (‘<code>\</code>’). A newline preceded by a ‘<code>\</code>’ is equivalent to a blank.</p>
<p>Strings enclosed in matched pairs of quotations, ‘<code>'</code>’, ‘<code>`</code>’, or ‘<code>&quot;</code>’, form parts of a word; metacharacters in these strings, including blanks and tabs, do not form separate words. These quotations have semantics to be described later. Within pairs of ‘<code>'</code>’ or ‘<code>&quot;</code>’ characters, a newline preceded by a ‘<code>\</code>’ gives a true newline character.</p>
<p>When the shell's input is not a terminal, the character ‘<code>#</code>’ introduces a comment that continues to the end of the input line. This special meaning is prevented when preceded by ‘<code>\</code>’ and in quotations using ‘<code>`</code>’, ‘<code>'</code>’, and ‘<code>&quot;</code>’.</p> <h3>Commands</h3>
<p>A simple command is a sequence of words, the first of which specifies the command to be executed. A simple command or a sequence of simple commands separated by ‘<code>|</code>’ characters forms a pipeline. The output of each command in a pipeline is connected to the input of the next. Sequences of pipelines may be separated by ‘<code>;</code>’, and are then executed sequentially. A sequence of pipelines may be executed without immediately waiting for it to terminate by following it with a ‘<code>&amp;</code>’.</p>
<p>Any of the above may be placed in ‘<code>(</code>’ ‘<code>)</code>’ to form a simple command (that may be a component of a pipeline, for example). It is also possible to separate pipelines with ‘<code>||</code>’ or ‘<code>&amp;&amp;</code>’ showing, as in the C language, that the second is to be executed only if the first fails or succeeds, respectively. (See <i>Expressions</i>.)</p> <h3>Jobs</h3>
<p>The shell associates a <i>job</i> with each pipeline. It keeps a table of current jobs, printed by the <code>jobs</code> command, and assigns them small integer numbers. When a job is started asynchronously with ‘<code>&amp;</code>’, the shell prints a line that looks like:</p>
<p>[1] 1234</p>
<p>showing that the job which was started asynchronously was job number 1 and had one (top-level) process, whose process ID was 1234.</p>
<p>If you are running a job and wish to do something else you may hit <code>^Z</code> (control-Z), which sends a <code>SIGSTOP</code> signal to the current job. The shell will then normally show that the job has been “Stopped”, and print another prompt. You can then manipulate the state of this job, putting it in the <i>background</i> with the <code>bg</code> command, or run some other commands and eventually bring the job back into the <i>foreground</i> with the <code>fg</code> command. A <code>^Z</code> takes effect immediately and is like an interrupt in that pending output and unread input are discarded when it is typed. There is another special key <code>^Y</code> that does not generate a <code>SIGSTOP</code> signal until a program attempts to <a href="/docs/linux/man/2-read/">read</a>(2) it. This request can usefully be typed ahead when you have prepared some commands for a job that you wish to stop after it has read them.</p>
<p>A job being run in the background will stop if it tries to read from the terminal. Background jobs are normally allowed to produce output, but this can be disabled by giving the command <code>stty tostop</code>. If you set this tty option, then background jobs will stop when they try to produce output like they do when they try to read input.</p>
<p>There are several ways to refer to jobs in the shell. The character ‘<code>%</code>’ introduces a job name. If you wish to refer to job number 1, you can name it as ‘<code>%1</code>’. Just naming a job brings it to the foreground; thus <code>%1</code> is a synonym for <code>fg %1</code>, bringing job number 1 back into the foreground. Similarly, saying <code>%1 &amp;</code> resumes job number 1 in the background. Jobs can also be named by prefixes of the string typed in to start them, if these prefixes are unambiguous; thus <code>%ex</code> would normally restart a suspended <a href="/docs/linux/man/1-ex/">ex</a>(1) job, if there were only one suspended job whose name began with the string &quot;ex&quot;. It is also possible to say <code>%?string</code>, which specifies a job whose text contains <var>string</var>, if there is only one such job.</p>
<p>The shell maintains a notion of the current and previous jobs. In output about jobs, the current job is marked with a ‘<code>+</code>’ and the previous job with a ‘<code>-</code>’. The abbreviation ‘<code>%+</code>’ refers to the current job and ‘<code>%-</code>’ refers to the previous job. For close analogy with the syntax of the <code>history</code> mechanism (described below), ‘<code>%%</code>’ is also a synonym for the current job.</p>
<p>The job control mechanism requires that the <a href="/docs/linux/man/1-stty/">stty</a>(1) option <code>new</code> be set. It is an artifact from a <i>new</i> implementation of the tty driver that allows generation of interrupt characters from the keyboard to tell jobs to stop. See <a href="/docs/linux/man/1-stty/">stty</a>(1) for details on setting options in the new tty driver.</p> <h3>Status reporting</h3>
<p>The shell learns immediately whenever a process changes state. It normally informs you whenever a job becomes blocked so that no further progress is possible, but only just before it prints a prompt. This is done so that it does not otherwise disturb your work. If, however, you set the shell variable <var>notify</var>, the shell will notify you immediately of changes of status in background jobs. There is also a shell command <code>notify</code> that marks a single process so that its status changes will be immediately reported. By default <code>notify</code> marks the current process; simply say <code>notify</code> after starting a background job to mark it.</p>
<p>When you try to leave the shell while jobs are stopped, you will be warned that “You have stopped jobs”. You may use the <code>jobs</code> command to see what they are. If you try to exit again immediately, the shell will not warn you a second time, and the suspended jobs will be terminated.</p> <h3>File name completion</h3>
<p>When the file name completion feature is enabled by setting the shell variable <var>filec</var> (see <code>set</code>), <code>csh</code> will interactively complete file names and user names from unique prefixes when they are input from the terminal followed by the escape character (the escape key, or control-[). For example, if the current directory looks like</p> <pre>DSC.OLD  bin      cmd      lib      xmpl.c
DSC.NEW  chaosnet cmtest   mail     xmpl.o
bench    class    dev      mbox     xmpl.out</pre> <p>and the input is</p>

<p><code>% vi ch&lt;escape&gt;</code></p>
<p><code>csh</code> will complete the prefix “ch” to the only matching file name “chaosnet”, changing the input line to</p>

<p><code>% vi chaosnet</code></p>
<p>However, given</p>

<p><code>% vi D&lt;escape&gt;</code></p>
<p><code>csh</code> will only expand the input to</p>

<p><code>% vi DSC.</code></p>
<p>and will sound the terminal bell to indicate that the expansion is incomplete, since there are two file names matching the prefix ‘<code>D</code>’.</p>
<p>If a partial file name is followed by the end-of-file character (usually control-D), then, instead of completing the name, <code>csh</code> will list all file names matching the prefix. For example, the input</p>

<p><code>% vi D&lt;control-D&gt;</code></p>
<p>causes all files beginning with ‘<code>D</code>’ to be listed:</p>

<p><code>DSC.NEW	DSC.OLD</code></p>
<p>while the input line remains unchanged.</p>
<p>The same system of escape and end-of-file can also be used to expand partial user names, if the word to be completed (or listed) begins with the tilde character (‘<code>~</code>’). For example, typing</p>

<p><code>cd ~ro&lt;escape&gt;</code></p>
<p>may produce the expansion</p>

<p><code>cd ~root</code></p>
<p>The use of the terminal bell to signal errors or multiple matches can be inhibited by setting the variable <var>nobeep</var>.</p>
<p>Normally, all files in the particular directory are candidates for name completion. Files with certain suffixes can be excluded from consideration by setting the variable <var>fignore</var> to the list of suffixes to be ignored. Thus, if <var>fignore</var> is set by the command</p>

<p><code>% set fignore = (.o .out)</code></p>
<p>then typing</p>

<p><code>% vi x&lt;escape&gt;</code></p>
<p>would result in the completion to</p>

<p><code>% vi xmpl.c</code></p>
<p>ignoring the files &quot;xmpl.o&quot; and &quot;xmpl.out&quot;. However, if the only completion possible requires not ignoring these suffixes, then they are not ignored. In addition, <var>fignore</var> does not affect the listing of file names by control-D. All files are listed regardless of their suffixes.</p> <h3>Substitutions</h3>
<p>We now describe the various transformations the shell performs on the input in the order in which they occur.</p> <h3>History substitutions</h3>
<p>History substitutions place words from previous command input as portions of new commands, making it easy to repeat commands, repeat arguments of a previous command in the current command, or fix spelling mistakes in the previous command with little typing and a high degree of confidence. History substitutions begin with the character ‘<code>!</code>’ and may begin <i>anywhere</i> in the input stream (with the proviso that they do <i>not</i> nest). This ‘<code>!</code>’ may be preceded by a ‘<code>\</code>’ to prevent its special meaning; for convenience, a ‘<code>!</code>’ character is passed unchanged when it is followed by a blank, tab, newline, ‘<code>=</code>’ or ‘<code>(</code>’. (History substitutions also occur when an input line begins with ‘<code>^</code>’. This special abbreviation will be described later.) Any input line that contains history substitution is echoed on the terminal before it is executed as it would have been typed without history substitution.</p>
<p>Commands input from the terminal that consist of one or more words are saved on the history list. The history substitutions reintroduce sequences of words from these saved commands into the input stream. The size of the history list is controlled by the <var>history</var> variable; the previous command is always retained, regardless of the value of the history variable. Commands are numbered sequentially from 1.</p>
<p>For definiteness, consider the following output from the <code>history</code> command:</p> <pre>09  write michael
10  ex write.c
11  cat oldwrite.c
12  diff *write.c</pre> <p>The commands are shown with their event numbers. It is not usually necessary to use event numbers, but the current event number can be made part of the prompt by placing a ‘<code>!</code>’ in the prompt string.</p>
<p>With the current event 13 we can refer to previous events by event number ‘<code>!11</code>’, relatively as in ‘<code>!-2</code>’ (referring to the same event), by a prefix of a command word as in ‘<code>!d</code>’ for event 12 or ‘<code>!wri</code>’ for event 9, or by a string contained in a word in the command as in ‘<code>!?mic?</code>’ also referring to event 9. These forms, without further change, simply reintroduce the words of the specified events, each separated by a single blank. As a special case, ‘<code>!!</code>’ refers to the previous command; thus ‘<code>!!</code>’ alone is a <i>redo</i>.</p>
<p>To select words from an event we can follow the event specification by a ‘<code>:</code>’ and a designator for the desired words. The words of an input line are numbered from 0, the first (usually command) word being 0, the second word (first argument) being 1, etc. The basic word designators are:</p>
 <dl> 
<dt>0</dt> 
<dd>first (command) word</dd> 
<dt><var>n</var></dt> 
<dd><var>n</var>'th argument</dd> 
<dt>^</dt> 
<dd>first argument; i.e., ‘<code>1</code>’</dd> 
<dt>$</dt> 
<dd>last argument</dd> 
<dt>%</dt> 
<dd>word matched by (immediately preceding) ?<var>s</var>? search</dd> 
<dt><var>x-y</var></dt> 
<dd>range of words</dd> 
<dt><var>-y</var></dt> 
<dd>abbreviates ‘<code>0-y</code>’</dd> 
<dt>*</dt> 
<dd>abbreviates ‘<code>^-$</code>’, or nothing if only 1 word in event</dd> 
<dt><var>x*</var></dt> 
<dd>abbreviates ‘<code>x-$</code>’</dd> 
<dt><var>x-</var></dt> 
<dd>like ‘<code>x*</code>’ but omitting word ‘<code>$</code>’</dd>
</dl> <p>The ‘<code>:</code>’ separating the event specification from the word designator can be omitted if the argument selector begins with a ‘<code>^</code>’, ‘<code>$</code>’, ‘<code>*</code>’, ‘<code>-</code>’, or ‘<code>%</code>’. After the optional word designator, a sequence of modifiers can be placed, each preceded by a ‘<code>:</code>’. The following modifiers are defined:</p>
 <dl> 
<dt>h</dt> 
<dd>Remove a trailing pathname component, leaving the head.</dd> 
<dt>r</dt> 
<dd>Remove a trailing ‘<code>.xxx</code>’ component, leaving the root name.</dd> 
<dt>e</dt> 
<dd>Remove all but the extension ‘<code>.xxx</code>’ part.</dd> 
<dt>s<var>/l/r/</var></dt> 
<dd>Substitute <var>l</var> for <var>r</var>.</dd> 
<dt>t</dt> 
<dd>Remove all leading pathname components, leaving the tail.</dd> 
<dt>&amp;</dt> 
<dd>Repeat the previous substitution.</dd> 
<dt>g</dt> 
<dd>Apply the change once on each word, prefixing the above; e.g., ‘<code>g&amp;</code>’.</dd> 
<dt>a</dt> 
<dd>Apply the change as many times as possible on a single word, prefixing the above. It can be used together with ‘<code>g</code>’ to apply a substitution globally.</dd> 
<dt>p</dt> 
<dd>Print the new command line but do not execute it.</dd> 
<dt>q</dt> 
<dd>Quote the substituted words, preventing further substitutions.</dd> 
<dt>x</dt> 
<dd>Like ‘<code>q</code>’, but break into words at blanks, tabs, and newlines.</dd>
</dl> <p>Unless preceded by a ‘<code>g</code>’, the change is applied only to the first modifiable word. With substitutions, it is an error for no word to be applicable.</p>
<p>The left-hand side of substitutions are not regular expressions in the sense of the editors, but instead strings. Any character may be used as the delimiter in place of ‘<code>/</code>’; a ‘<code>\</code>’ quotes the delimiter into the <var>l</var> and <var>r</var> strings. The character ‘<code>&amp;</code>’ in the right-hand side is replaced by the text from the left. A ‘<code>\</code>’ also quotes ‘<code>&amp;</code>’. A <code>NULL</code> <var>l</var> (‘<code>//</code>’) uses the previous string either from an <var>l</var> or from a contextual scan string <var>s</var> in ‘<code>!?<var>s</var>\?</code>’. The trailing delimiter in the substitution may be omitted if a newline follows immediately as may the trailing ‘<code>?</code>’ in a contextual scan.</p>
<p>A history reference may be given without an event specification; e.g., ‘<code>!$</code>’. Here, the reference is to the previous command unless a previous history reference occurred on the same line in which case this form repeats the previous reference. Thus “!?foo?^ !$” gives the first and last arguments from the command matching “?foo?”.</p>
<p>A special abbreviation of a history reference occurs when the first non-blank character of an input line is a ‘<code>^</code>’. This is equivalent to “!:s^” providing a convenient shorthand for substitutions on the text of the previous line. Thus <code>^lb^lib</code> fixes the spelling of “lib” in the previous command. Finally, a history substitution may be surrounded with ‘<code>{</code>’ and ‘<code>}</code>’ if necessary to insulate it from the characters that follow. Thus, after <code>ls -ld ~paul</code> we might do <code>!{l}a</code> to do <code>ls -ld ~paula</code>, while <code>!la</code> would look for a command starting with “la”.</p> <h3>Quotations with ' and &quot;</h3>
<p>The quotation of strings by ‘<code>'</code>’ and ‘<code>&quot;</code>’ can be used to prevent all or some of the remaining substitutions. Strings enclosed in ‘<code>'</code>’ are prevented from any further interpretation. Strings enclosed in ‘<code>&quot;</code>’ may be expanded as described below.</p>
<p>In both cases the resulting text becomes (all or part of) a single word; only in one special case (see <i>Command Substitution</i> below) does a ‘<code>&quot;</code>’ quoted string yield parts of more than one word; ‘<code>'</code>’ quoted strings never do.</p> <h3>Alias substitution</h3>
<p>The shell maintains a list of aliases that can be established, displayed and modified by the <code>alias</code> and <code>unalias</code> commands. After a command line is scanned, it is parsed into distinct commands and the first word of each command, left-to-right, is checked to see if it has an alias. If it does, then the text that is the alias for that command is reread with the history mechanism available as though that command were the previous input line. The resulting words replace the command and argument list. If no reference is made to the history list, then the argument list is left unchanged.</p>
<p>Thus if the alias for “ls” is “ls -l”, the command <code>ls /usr</code> would map to <code>ls -l /usr</code>, the argument list here being undisturbed. Similarly, if the alias for “lookup” was “grep !^ /etc/passwd” then <code>lookup bill</code> would map to <code>grep bill /etc/passwd</code>.</p>
<p>If an alias is found, the word transformation of the input text is performed and the aliasing process begins again on the reformed input line. Looping is prevented if the first word of the new text is the same as the old by flagging it to prevent further aliasing. Other loops are detected and cause an error.</p>
<p>Note that the mechanism allows aliases to introduce parser metasyntax. Thus, we can <code>alias print 'pr \!* | lpr'</code> to make a command that <code>pr</code>'s its arguments to the line printer.</p> <h3>Variable substitution</h3>
<p>The shell maintains a set of variables, each of which has as value a list of zero or more words. Some of these variables are set by the shell or referred to by it. For instance, the <var>argv</var> variable is an image of the shell's argument list, and words of this variable's value are referred to in special ways.</p>
<p>The values of variables may be displayed and changed by using the <code>set</code> and <code>unset</code> commands. Of the variables referred to by the shell a number are toggles; the shell does not care what their value is, only whether they are set or not. For instance, the <var>verbose</var> variable is a toggle that causes command input to be echoed. The setting of this variable results from the <code>-v</code> command-line option.</p>
<p>Other operations treat variables numerically. The <code>@</code> command permits numeric calculations to be performed and the result assigned to a variable. Variable values are, however, always represented as (zero or more) strings. For the purposes of numeric operations, the null string is considered to be zero, and the second and additional words of multiword values are ignored.</p>
<p>After the input line is aliased and parsed, and before each command is executed, variable substitution is performed, keyed by ‘<code>$</code>’ characters. This expansion can be prevented by preceding the ‘<code>$</code>’ with a ‘<code>\</code>’ except within double quotes (‘<code>&quot;</code>’), where it <i>always</i> occurs, and within single quotes (‘<code>'</code>’), where it <i>never</i> occurs. Strings quoted by backticks (` `) are interpreted later (see Command substitution below), so ‘<code>$</code>’ substitution does not occur there until later, if at all. A ‘<code>$</code>’ is passed unchanged if followed by a blank, tab, or end-of-line.</p>
<p>Input/output redirections are recognized before variable expansion, and are variable expanded separately. Otherwise, the command name and entire argument list are expanded together. It is thus possible for the first (command) word (to this point) to generate more than one word, the first of which becomes the command name, and the rest of which become arguments.</p>
<p>Unless enclosed in ‘<code>&quot;</code>’ or given the ‘<code>:q</code>’ modifier, the results of variable substitution may eventually be command and filename substituted. Within ‘<code>&quot;</code>’, a variable whose value consists of multiple words expands to (a portion of) a single word, with the words of the variable's value separated by blanks. When the ‘<code>:q</code>’ modifier is applied to a substitution, the variable will expand to multiple words with each word separated by a blank and quoted to prevent later command or filename substitution.</p>
<p>The following metasequences are provided for introducing variable values into the shell input. Except as noted, it is an error to reference a variable that is not set.</p>
 <dl> 
<dt>$name</dt> <dd style="width: auto;"> </dd> 
<dt>${name}</dt> 
<dd>Are replaced by the words of the value of variable <var>name</var>, each separated by a blank. Braces insulate <var>name</var> from following characters that would otherwise be part of it. Shell variables have names consisting of up to 20 letters and digits starting with a letter. The underscore character is considered a letter. If <var>name</var> is not a shell variable, but is set in the environment, then that value is returned (but ‘<code>:</code>’ modifiers and the other forms given below are not available here).</dd> 
<dt>$name[selector]</dt> <dd style="width: auto;"> </dd> 
<dt>${name[selector]}</dt> 
<dd>May be used to select only some of the words from the value of <var>name</var>. The selector is subjected to ‘<code>$</code>’ substitution and may consist of a single number or two numbers separated by a ‘<code>-</code>’. The first word of a variable's value is numbered ‘<code>1</code>’. If the first number of a range is omitted, it defaults to ‘<code>1</code>’. If the last number of a range is omitted, it defaults to ‘<code>$#name</code>’. The selector ‘<code>*</code>’ selects all words. It is not an error for a range to be empty if the second argument is omitted or in range.</dd> 
<dt>$#name</dt> <dd style="width: auto;"> </dd> 
<dt>${#name}</dt> 
<dd>Gives the number of words in the variable. This is useful for later use in a “$argv[selector]”.</dd> 
<dt>$0</dt> 
<dd>Substitutes the name of the file from which command input is being read. An error occurs if the name is not known.</dd> 
<dt>$number</dt> <dd style="width: auto;"> </dd> 
<dt>${number}</dt> 
<dd>Equivalent to “$argv[number]”.</dd> 
<dt>$*</dt> 
<dd>Equivalent to “$argv[*]”.</dd>
</dl> <p>The modifiers ‘<code>:e</code>’, ‘<code>:h</code>’, ‘<code>:t</code>’, ‘<code>:r</code>’, ‘<code>:q</code>’, and ‘<code>:x</code>’ may be applied to the substitutions above as may ‘<code>:gh</code>’, ‘<code>:gt</code>’, and ‘<code>:gr</code>’. If braces ‘<code>{</code>’ ‘<code>}</code>’ appear in the command form then the modifiers must appear within the braces. The current implementation allows only one ‘<code>:</code>’ modifier on each ‘<code>$</code>’ expansion.</p>
<p>The following substitutions may not be modified with ‘<code>:</code>’ modifiers.</p> <dl> 
<dt>$?name</dt> <dd style="width: auto;"> </dd> 
<dt>${?name}</dt> 
<dd>Substitutes the string “1” if name is set, “0” if it is not.</dd> 
<dt>$?0</dt> 
<dd>Substitutes ‘<code>1</code>’ if the current input filename is known, ‘<code>0</code>’ if it is not.</dd> 
<dt>$$</dt> 
<dd>Substitute the (decimal) process number of the (parent) shell. Do <i>NOT</i> use this mechanism for generating temporary file names; see <a href="/docs/linux/man/1-mktemp/">mktemp</a>(1) instead.</dd> 
<dt>$!</dt> 
<dd>Substitute the (decimal) process number of the last background process started by this shell.</dd> 
<dt>$&lt;</dt> 
<dd>Substitutes a line from the standard input, with no further interpretation. It can be used to read from the keyboard in a shell script.</dd>
</dl> <h3>Command and filename substitution</h3>
<p>The remaining substitutions, command and filename substitution, are applied selectively to the arguments of built-in commands. By selectively, we mean that portions of expressions which are not evaluated are not subjected to these expansions. For commands that are not internal to the shell, the command name is substituted separately from the argument list. This occurs very late, after input-output redirection is performed, and in a child of the main shell.</p> <h3>Command substitution</h3>
<p>Command substitution is shown by a command enclosed in ‘<code>`</code>’. The output from such a command is normally broken into separate words at blanks, tabs, and newlines, with null words being discarded; this text then replaces the original string. Within double quotes (‘<code>&quot;</code>’), only newlines force new words; blanks and tabs are preserved.</p>
<p>In any case, the single final newline does not force a new word. Note that it is thus possible for a command substitution to yield only part of a word, even if the command outputs a complete line.</p> <h3>Filename substitution</h3>
<p>If a word contains any of the characters ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’, or ‘<code>{</code>’, or begins with the character ‘<code>~</code>’, then that word is a candidate for filename substitution, also known as “globbing”. This word is then regarded as a pattern, and replaced with an alphabetically sorted list of file names that match the pattern. In a list of words specifying filename substitution it is an error for no pattern to match an existing file name, but it is not required for each pattern to match. Only the metacharacters ‘<code>*</code>’, ‘<code>?</code>’, and ‘<code>[</code>’ imply pattern matching, the characters ‘<code>~</code>’ and ‘<code>{</code>’ being more akin to abbreviations.</p>
<p>In matching filenames, the character ‘<code>.</code>’ at the beginning of a filename or immediately following a ‘<code>/</code>’, as well as the character ‘<code>/</code>’ must be matched explicitly. The character ‘<code>*</code>’ matches any string of characters, including the null string. The character ‘<code>?</code>’ matches any single character.</p>
<p>The sequence “[...]” matches any one of the characters enclosed. Within “[...]”, a pair of characters separated by ‘<code>-</code>’ matches any character lexically between the two (inclusive). Within “[...]”, the name of a <i>character class</i> enclosed in ‘[:’ and ‘:]’ stands for the list of all characters belonging to that class. Supported character classes:</p> <pre>alnum	cntrl	lower	space
alpha	digit	print	upper
blank	graph	punct	xdigit</pre> <p>These match characters using the macros specified in <a href="/docs/linux/man/3-isalnum/">isalnum</a>(3), <a href="/docs/linux/man/3-isalpha/">isalpha</a>(3), and so on. A character class may not be used as an endpoint of a range.</p>
<p>The character ‘<code>~</code>’ at the beginning of a filename refers to home directories. Standing alone, i.e., ‘<code>~</code>’, it expands to the invoker's home directory as reflected in the value of the variable <var>home</var>. When followed by a name consisting of letters, digits, and ‘<code>-</code>’ characters, the shell searches for a user with that name and substitutes their home directory; thus “~ken” might expand to “/usr/ken” and “~ken/chmach” to “/usr/ken/chmach”. If the character ‘<code>~</code>’ is followed by a character other than a letter or ‘<code>/</code>’, or does not appear at the beginning of a word, it is left undisturbed.</p>
<p>The metanotation “a{b,c,d}e” is a shorthand for “abe ace ade”. Left to right order is preserved, with results of matches being sorted separately at a low level to preserve this order. This construct may be nested. Thus, “~source/s1/{oldls,ls}.c” expands to “/usr/source/s1/oldls.c /usr/source/s1/ls.c” without chance of error if the home directory for “source” is “/usr/source”. Similarly “../{memo,*box}” might expand to “../memo ../box ../mbox”. (Note that “memo” was not sorted with the results of the match to “*box”.) As a special case ‘<code>{</code>’, ‘<code>}</code>’, and ‘<code>{}</code>’ are passed undisturbed.</p> <h3>Input/output</h3>
<p>The standard input and the standard output of a command may be redirected with the following syntax:</p>
 <dl> 
<dt>&lt; name</dt> 
<dd>Open file <var>name</var> (which is first variable, command, and filename expanded) as the standard input.</dd> 
<dt>&lt;&lt; word</dt> 
<dd>Read the shell input up to a line that is identical to <var>word</var>. <var>word</var> is not subjected to variable, command, or filename substitution, and each input line is compared to <var>word</var> before any substitutions are done on the input line. Unless a quoting ‘<code>\</code>’, ‘<code>&quot;</code>’, ‘<code>'</code>’ or ‘<code>`</code>’ appears in <var>word</var>, variable and command substitution is performed on the intervening lines, allowing ‘<code>\</code>’ to quote ‘<code>$</code>’, ‘<code>\</code>’ and ‘<code>`</code>’. Commands that are substituted have all blanks, tabs, and newlines preserved, except for the final newline which is dropped. The resultant text is placed in an anonymous temporary file that is given to the command as its standard input.</dd> 
<dt>&gt; name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;! name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;&amp; name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;&amp;! name</dt> 
<dd>The file <var>name</var> is used as the standard output. If the file does not exist then it is created; if the file exists, it is truncated; its previous contents are lost. <p>If the variable <var>noclobber</var> is set, then the file must not exist or be a character special file (e.g., a terminal or /dev/null) or an error results. This helps prevent accidental destruction of files. Here, the ‘<code>!</code>’ forms can be used to suppress this check.</p> <p>The forms involving ‘<code>&amp;</code>’ route the standard error output into the specified file as well as the standard output. <var>name</var> is expanded in the same way as ‘<code>&lt;</code>’ input filenames are.</p> </dd> 
<dt>&gt;&gt; name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;&gt;&amp; name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;&gt;! name</dt> <dd style="width: auto;"> </dd> 
<dt>&gt;&gt;&amp;! name</dt> 
<dd>Uses file <var>name</var> as the standard output; like ‘<code>&gt;</code>’ but places output at the end of the file. If the variable <var>noclobber</var> is set, then it is an error for the file not to exist unless one of the ‘<code>!</code>’ forms is given. Otherwise similar to ‘<code>&gt;</code>’.</dd>
</dl> <p>A command receives the environment in which the shell was invoked as modified by the input-output parameters and the presence of the command in a pipeline. Thus, unlike some previous shells, commands run from a file of shell commands have no access to the text of the commands by default; instead they receive the original standard input of the shell. The ‘<code>&lt;&lt;</code>’ mechanism should be used to present inline data. This permits shell command scripts to function as components of pipelines and allows the shell to block read its input. Note that the default standard input for a command run detached is <var>not</var> modified to be the empty file /dev/null; instead the standard input remains as the original standard input of the shell. If this is a terminal and if the process attempts to read from the terminal, then the process will block and the user will be notified (see Jobs above).</p>
<p>The standard error output may be directed through a pipe with the standard output. Simply use the form ‘<code>|&amp;</code>’ instead of just ‘<code>|</code>’.</p> <h3>Expressions</h3>
<p>Several of the built-in commands (to be described later) take expressions, in which the operators are similar to those of C, with the same precedence, but with the <i>opposite grouping</i>: right to left. These expressions appear in the <code>@</code>, <code>exit</code>, <code>if</code>, and <code>while</code> commands. The following operators are available:</p>
<p>|| &amp;&amp; | ^ &amp; == != =~ !~ &lt;= &gt;= &lt; &gt; &lt;&lt; &gt;&gt; + - * / % ! ~ ( )</p>
<p>Here the precedence increases to the right, ‘<code>==</code>’ ‘<code>!=</code>’ ‘<code>=~</code>’ and ‘<code>!~</code>’, ‘<code>&lt;=</code>’ ‘<code>&gt;=</code>’ ‘<code>&lt;</code>’ and ‘<code>&gt;</code>’, ‘<code>&lt;&lt;</code>’ and ‘<code>&gt;&gt;</code>’, ‘<code>+</code>’ and ‘<code>-</code>’, ‘<code>*</code>’ ‘<code>/</code>’ and ‘<code>%</code>’ being, in groups, at the same level. The ‘<code>==</code>’ ‘<code>!=</code>’ ‘<code>=~</code>’ and ‘<code>!~</code>’ operators compare their arguments as strings; all others operate on numbers. The operators ‘<code>=~</code>’ and ‘<code>!~</code>’ are like ‘<code>!=</code>’ and ‘<code>==</code>’ except that the right hand side is a <var>pattern</var> (containing, e.g., *'s, ?'s, and instances of “[...]”) against which the left-hand operand is matched. This reduces the need for use of the <var>switch</var> statement in shell scripts when all that is really needed is pattern matching.</p>
<p>Strings that begin with ‘<code>0</code>’ are considered octal numbers. Null or missing arguments are considered ‘<code>0</code>’. The results of all expressions are strings, which represent decimal numbers. It is important to note that no two components of an expression can appear in the same word; except when adjacent to components of expressions that are syntactically significant to the parser (‘<code>&amp;</code>’, ‘<code>|</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>(</code>’, and ‘<code>)</code>’), they should be surrounded by spaces.</p>
<p>Also available in expressions as primitive operands are command executions enclosed in ‘<code>{</code>’ and ‘<code>}</code>’ and file enquiries of the form <code>-l</code> <var>name</var> where <code>l</code> is one of:</p> <pre>r	read access
w	write access
x	execute access
e	existence
o	ownership
z	zero size
f	plain file
d	directory
p	named pipe (FIFO)
l	symbolic link</pre> <p>The specified name is command and filename expanded and then tested to see if it has the specified relationship to the real user. If the file does not exist or is inaccessible then all enquiries return false, i.e., ‘<code>0</code>’. Command executions succeed, returning true, i.e., ‘<code>1</code>’, if the command exits with status 0, otherwise they fail, returning false, i.e., ‘<code>0</code>’. If more detailed status information is required then the command should be executed outside an expression and the variable <var>status</var> examined.</p> <h3>Control flow</h3>
<p>The shell contains several commands that can be used to regulate the flow of control in command files (shell scripts) and (in limited but useful ways) from terminal input. These commands all operate by forcing the shell to reread or skip in its input and, because of the implementation, restrict the placement of some of the commands.</p>
<p>The <code>foreach</code>, <code>switch</code>, and <code>while</code> statements, as well as the <code>if-then-else</code> form of the <code>if</code> statement require that the major keywords appear in a single simple command on an input line as shown below.</p>
<p>If the shell's input is not seekable, the shell buffers up input whenever a loop is being read and performs seeks in this internal buffer to accomplish the rereading implied by the loop. (To the extent that this allows, backward goto's will succeed on non-seekable inputs.)</p> <h3>Built-in commands</h3>
<p>Built-in commands are executed within the shell. If a built-in command occurs as any component of a pipeline except the last then it is executed in a sub-shell.</p>
 <dl> 
<dt><code>alias</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>alias</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>alias</code> <var>name wordlist</var></dt> 
<dd>The first form prints all aliases. The second form prints the alias for name. The final form assigns the specified <var>wordlist</var> as the alias of <var>name</var>; <var>wordlist</var> is command and filename substituted. <var>name</var> is not allowed to be “alias” or “unalias”.  </dd> 
<dt><code>bg</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>bg %</code><var>job ...</var></dt> 
<dd>Puts the current or specified jobs into the background, continuing them if they were stopped.  </dd> 
<dt><code>break</code></dt> 
<dd>Causes execution to resume after the <code>end</code> of the nearest enclosing <code>foreach</code> or <code>while</code>. The remaining commands on the current line are executed. Multi-level breaks are thus possible by writing them all on one line.  </dd> 
<dt><code>breaksw</code></dt> 
<dd>Causes a break from a <code>switch</code>, resuming after the <code>endsw</code>.  </dd> 
<dt><code>case</code> <var>label</var>:</dt> 
<dd>A label in a <code>switch</code> statement as discussed below.  </dd> 
<dt><code>cd</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>cd</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>chdir</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>chdir</code> <var>name</var></dt> 
<dd>Change the shell's working directory to directory <var>name</var>. If no argument is given then change to the home directory of the user. If <var>name</var> is not found as a subdirectory of the current directory (and does not begin with ‘<code>/</code>’, ‘<code>./</code>’ or ‘<code>../</code>’), then each component of the variable <var>cdpath</var> is checked to see if it has a subdirectory <var>name</var>. Finally, if all else fails but <var>name</var> is a shell variable whose value begins with ‘<code>/</code>’, then this is tried to see if it is a directory.  </dd> 
<dt><code>continue</code></dt> 
<dd>Continue execution of the nearest enclosing <code>while</code> or <code>foreach</code>. The rest of the commands on the current line are executed.  </dd> 
<dt><code>default</code>:</dt> 
<dd>Labels the default case in a <code>switch</code> statement. The default should come after all <code>case</code> labels.  </dd> 
<dt><code>dirs</code></dt> 
<dd>Prints the directory stack; the top of the stack is at the left, the first directory in the stack being the current directory.  </dd> 
<dt><code>echo</code> <var>wordlist</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>echo</code> <code>-n</code> <var>wordlist</var></dt> 
<dd>The specified words are written to the shell's standard output, separated by spaces, and terminated with a newline unless the <code>-n</code> option is specified.  </dd> 
<dt><code>else</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endif</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endsw</code></dt> 
<dd>See the description of the <code>foreach</code>, <code>if</code>, <code>switch</code>, and <code>while</code> statements below.  </dd> 
<dt><code>eval</code> <var>arg ...</var></dt> 
<dd>(As in <a href="/docs/linux/man/1-sh/">sh</a>(1).) The arguments are read as input to the shell and the resulting command(s) executed in the context of the current shell. This is usually used to execute commands generated as the result of command or variable substitution, since parsing occurs before these substitutions. See <a href="/docs/linux/man/1-tset/">tset</a>(1) for an example of using <code>eval</code>.  </dd> 
<dt><code>exec</code> <var>command</var></dt> 
<dd>The specified command is executed in place of the current shell.  </dd> 
<dt><code>exit</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>exit</code> (<var>expr</var>)</dt> 
<dd>The shell exits either with the value of the <code>status</code> variable (first form) or with the value of the specified <code>expr</code> (second form).  </dd> 
<dt><code>fg</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>fg %</code><var>job ...</var></dt> 
<dd>Brings the current or specified jobs into the foreground, continuing them if they were stopped.  </dd> 
<dt><code>foreach</code> <var>name</var> (<var>wordlist</var>)</dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> 
<dd>The variable <var>name</var> is successively set to each member of <var>wordlist</var> and the sequence of commands between this command and the matching <code>end</code> are executed. (Both <code>foreach</code> and <code>end</code> must appear alone on separate lines.) The built-in command <code>continue</code> may be used to continue the loop prematurely and the built-in command <code>break</code> to terminate it prematurely. When this command is read from the terminal, the loop is read once prompting with ‘<code>?</code>’ before any statements in the loop are executed. If you make a mistake typing in a loop at the terminal, you can rub it out.  </dd> 
<dt><code>glob</code> <var>wordlist</var></dt> 
<dd>Like <code>echo</code> but no ‘<code>\</code>’ escapes are recognized and words are delimited by NUL characters in the output. Useful for programs that wish to use the shell to filename expand a list of words.  </dd> 
<dt><code>goto</code> <var>word</var></dt> 
<dd>The specified <var>word</var> is filename and command expanded to yield a string of the form ‘<code>label</code>’. The shell rewinds its input as much as possible and searches for a line of the form “label:”, possibly preceded by blanks or tabs. Execution continues after the specified line.  </dd> 
<dt><code>hashstat</code></dt> 
<dd>Print a statistics line showing how effective the internal hash table has been at locating commands (and avoiding <code>exec</code>'s). An <code>exec</code> is attempted for each component of the <i>path</i> where the hash function indicates a possible hit, and in each component that does not begin with a ‘<code>/</code>’.  </dd> 
<dt><code>history</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>history</code> <var>n</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>history</code> <code>-h</code> <var>n</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>history</code> <code>-r</code> <var>n</var></dt> 
<dd>Displays the history event list; if <var>n</var> is given, only the <var>n</var> most recent events are printed. The <code>-h</code> option causes the history list to be printed without leading numbers. This format produces files suitable for sourcing using the <code>-h</code> option to <code>source</code>. The <code>-r</code> option reverses the order of printout to be most recent first instead of oldest first.  </dd> 
<dt><code>if</code> (<var>expr</var>) command</dt> 
<dd>If the specified expression evaluates to true, then the single <var>command</var> with arguments is executed. Variable substitution on <var>command</var> happens early, at the same time it does for the rest of the <code>if</code> command. <var>command</var> must be a simple command, not a pipeline, a command list, or a parenthesized command list. Input/output redirection occurs even if <var>expr</var> is false, i.e., when command is <i>not</i> executed (this is a bug).  </dd> 
<dt><code>if</code> (<var>expr</var>) <code>then</code></dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>else if</code> (<var>expr2</var>) <code>then</code></dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>else</code></dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>endif</code></dt> 
<dd>If the specified <var>expr</var> is true then the commands up to the first <code>else</code> are executed; otherwise if <var>expr2</var> is true then the commands up to the second <code>else</code> are executed, etc. Any number of <code>else-if</code> pairs are possible; only one <code>endif</code> is needed. The <code>else</code> part is likewise optional. (The words <code>else</code> and <code>endif</code> must appear at the beginning of input lines; the <code>if</code> must appear alone on its input line or after an <code>else</code>.)  </dd> 
<dt><code>jobs</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>jobs</code> <code>-l</code></dt> 
<dd>Lists the active jobs; the <code>-l</code> option lists process IDs in addition to the normal information.  </dd> 
<dt><code>kill %</code><var>job</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>kill</code> [<code>-s</code> <var>signal_name</var>] <var>pid</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>kill</code> <code>-sig</code> <var>pid ...</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>kill</code> <code>-l</code> [exit_status]</dt> 
<dd>Sends either the <code>SIGTERM</code> (terminate) signal or the specified signal to the specified jobs or processes. Signals are either given by number or by names (as given in <code>&lt;signal.h&gt;</code>, stripped of the prefix “SIG”). The signal names are listed by “kill -l”; if an <var>exit_status</var> is specified, only the corresponding signal name will be written. There is no default; just saying “kill” does not send a signal to the current job. If the signal being sent is <code>SIGTERM</code> (terminate) or <code>SIGHUP</code> (hangup), then the job or process will be sent a <code>SIGCONT</code> (continue) signal as well.  </dd> 
<dt><code>limit</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>limit</code> <var>resource</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>limit</code> <var>resource maximum-use</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>limit</code> <code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>limit</code> <code>-h</code> <var>resource</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>limit</code> <code>-h</code> <var>resource maximum-use</var></dt> 
<dd>Limits the consumption by the current process and each process it creates to not individually exceed <var>maximum-use</var> on the specified <var>resource</var>. If no <var>maximum-use</var> is given, then the current limit is printed; if no <var>resource</var> is given, then all limitations are given. If the <code>-h</code> flag is given, the hard limits are used instead of the current limits. The hard limits impose a ceiling on the values of the current limits. Only the superuser may raise the hard limits, but a user may lower or raise the current limits within the legal range. <p>Resources controllable currently include:</p> <dl> 
<dt><var>cputime</var></dt> 
<dd>the maximum number of CPU-seconds to be used by each process.</dd> 
<dt><var>filesize</var></dt> 
<dd>the largest single file (in bytes) that can be created.</dd> 
<dt><var>datasize</var></dt> 
<dd>the maximum growth (in bytes) of the data segment.</dd> 
<dt><var>stacksize</var></dt> 
<dd>the maximum size of the automatically-extended stack region.</dd> 
<dt><var>coredumpsize</var></dt> 
<dd>the size of the largest core dump (in bytes) that will be created.</dd> 
<dt><var>memoryuse</var></dt> 
<dd>the maximum size (in bytes) to which a process's resident set size (RSS) may grow. Not enforced.</dd> 
<dt><var>memorylocked</var></dt> 
<dd>The maximum size (in bytes) which a process may lock into memory using the <a href="/docs/linux/man/2-mlock/">mlock</a>(2) function.</dd> 
<dt><var>maxproc</var></dt> 
<dd>The maximum number of simultaneous processes for this user ID.</dd> 
<dt><var>openfiles</var></dt> 
<dd>The maximum number of simultaneous open files for this user ID.</dd> 
<dt><var>vmemoryuse</var></dt> 
<dd>the maximum size (in bytes) to which a process's total size may grow.</dd> </dl> <p>The <var>maximum-use</var> may be given as a (floating point or integer) number followed by a scale factor. For all limits other than <var>cputime</var> the default scale is ‘<code>k</code>’ or “kilobytes” (1024 bytes); a scale factor of ‘<code>m</code>’ or “megabytes” may also be used. For <var>cputime</var> the default scale is “seconds”; a scale factor of ‘<code>m</code>’ for minutes or ‘<code>h</code>’ for hours, or a time of the form “mm:ss” giving minutes and seconds also may be used.</p> <p>For both <var>resource</var> names and scale factors, unambiguous prefixes of the names suffice.</p>  </dd> 
<dt><code>login</code></dt> 
<dd>Terminate a login shell, replacing it with an instance of /usr/bin/login. This is one way to log off, included for compatibility with <a href="/docs/linux/man/1-sh/">sh</a>(1).  </dd> 
<dt><code>logout</code></dt> 
<dd>Terminate a login shell. Especially useful if <var>ignoreeof</var> is set.  </dd> 
<dt><code>nice</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>nice</code> <var>+number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>nice</code> <var>command</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>nice</code> <var>+number command</var></dt> 
<dd>The first form sets the scheduling priority for this shell to 4. The second form sets the priority to the given <var>number</var>. The final two forms run command at priority 4 and <var>number</var> respectively. The greater the number, the less CPU the process will get. The superuser may specify negative priority by using “nice -number ...”. <var>command</var> is always executed in a sub-shell, and the restrictions placed on commands in simple <code>if</code> statements apply.  </dd> 
<dt><code>nohup</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>nohup</code> <var>command</var></dt> 
<dd>The first form can be used in shell scripts to cause hangups to be ignored for the remainder of the script. The second form causes the specified command to be run with hangups ignored. All processes detached with ‘<code>&amp;</code>’ are effectively <code>nohup</code>'ed.  </dd> 
<dt><code>notify</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>notify %</code><var>job ...</var></dt> 
<dd>Causes the shell to notify the user asynchronously when the status of the current or specified jobs change; normally notification is presented before a prompt. This is automatic if the shell variable <var>notify</var> is set.  </dd> 
<dt><code>onintr</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>onintr</code> <code>-</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>onintr</code> <var>label</var></dt> 
<dd>Control the action of the shell on interrupts. The first form restores the default action of the shell on interrupts, which is to terminate shell scripts or to return to the terminal command input level. The second form <code>onintr -</code> causes all interrupts to be ignored. The final form causes the shell to execute a <code>goto label</code> when an interrupt is received or a child process terminates because it was interrupted. <p>In any case, if the shell is running detached and interrupts are being ignored, all forms of <code>onintr</code> have no meaning and interrupts continue to be ignored by the shell and all invoked commands. Finally, <code>onintr</code> statements are ignored in the system startup files where interrupts are disabled (/etc/csh.cshrc, /etc/csh.login).</p>  </dd> 
<dt><code>popd</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>popd</code> <var>+n</var></dt> 
<dd>Pops the directory stack, returning to the new top directory. With an argument “+<var>n</var>” discards the <var>n</var>'th entry in the stack. The members of the directory stack are numbered from the top starting at 0.  </dd> 
<dt><code>pushd</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>pushd</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>pushd</code> <var>+n</var></dt> 
<dd>With no arguments, <code>pushd</code> exchanges the top two elements of the directory stack. Given a <var>name</var> argument, <code>pushd</code> changes to the new directory (ala <code>cd</code>) and pushes the old current working directory (as in <code>cwd</code>) onto the directory stack. With a numeric argument, <code>pushd</code> rotates the <var>n</var>'th argument of the directory stack around to be the top element and changes to it. The members of the directory stack are numbered from the top starting at 0.  </dd> 
<dt><code>rehash</code></dt> 
<dd>Causes the internal hash table of the contents of the directories in the <var>path</var> variable to be recomputed. This is needed if new commands are added to directories in the <code>path</code> while you are logged in. This should only be necessary if you add commands to one of your own directories, or if a systems programmer changes the contents of a system directory.  </dd> 
<dt><code>repeat</code> <var>count command</var></dt> 
<dd>The specified <var>command</var>, which is subject to the same restrictions as the <var>command</var> in the one line <code>if</code> statement above, is executed <var>count</var> times. I/O redirections occur exactly once, even if <var>count</var> is 0.  </dd> 
<dt><code>set</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var>=word</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name[index]</var>=word</dt> <dd style="width: auto;"> </dd> 
<dt><code>set</code> <var>name</var>=(wordlist)</dt> 
<dd>The first form of the command shows the value of all shell variables. Variables that have other than a single word as their value print as a parenthesized word list. The second form sets <var>name</var> to the null string. The third form sets <var>name</var> to the single <var>word</var>. The fourth form sets the <var>index</var>'th component of <var>name</var> to <var>word</var>; this component must already exist. The final form sets <var>name</var> to the list of words in <var>wordlist</var>. The value is always command and filename expanded. <p>These arguments may be repeated to set multiple values in a single set command. Note however, that variable expansion happens for all arguments before any setting occurs.</p>  </dd> 
<dt><code>setenv</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>setenv</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>setenv</code> <var>name value</var></dt> 
<dd>The first form lists all current environment variables. It is equivalent to <a href="/docs/linux/man/1-printenv/">printenv</a>(1). The last form sets the value of environment variable <var>name</var> to be <var>value</var>, a single string. The second form sets <var>name</var> to an empty string. The most commonly used environment variables <code>USER</code>, <code>TERM</code>, and <code>PATH</code> are automatically imported to and exported from the <code>csh</code> variables <var>user</var>, <var>term</var>, and <var>path</var>; there is no need to use <code>setenv</code> for these.  </dd> 
<dt><code>shift</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>shift</code> <var>variable</var></dt> 
<dd>The members of <code>argv</code> are shifted to the left, discarding <code>argv</code>[1]. It is an error for <code>argv</code> not to be set or to have less than one word as value. The second form performs the same function on the specified variable.  </dd> 
<dt><code>source</code> <var>name</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>source</code> <code>-h</code> <var>name</var></dt> 
<dd>The shell reads commands from <var>name</var>. <code>source</code> commands may be nested; if they are nested too deeply the shell may run out of file descriptors. An error in a <code>source</code> at any level terminates all nested <code>source</code> commands. Normally input during <code>source</code> commands is not placed on the history list; the <code>-h</code> option causes the commands to be placed on the history list without being executed.  </dd> 
<dt><code>stop</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>stop %</code><var>job ...</var></dt> 
<dd>Stops the current or specified jobs that are executing in the background.  </dd> 
<dt><code>suspend</code></dt> 
<dd>Causes the shell to stop in its tracks, much as if it had been sent a stop signal with <code>^Z</code>. This is most often used to stop shells started by <a href="/docs/linux/man/1-su/">su</a>(1).  </dd> 
<dt><code>switch</code> (<var>string</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>case</code> <var>str1</var>:</dt> <dd style="width: auto;"> </dd> 
<dt>    ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>    breaksw</code></dt> <dd style="width: auto;"> </dd> 
<dt>    ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>default</code>:</dt> <dd style="width: auto;"> </dd> 
<dt>    ...</dt> <dd style="width: auto;"> </dd> 
<dt><code>    breaksw</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>endsw</code></dt> 
<dd>Each case label is successively matched against the specified <var>string</var>, which is first command and filename expanded. The file metacharacters ‘<code>*</code>’, ‘<code>?</code>’ and “[...]” may be used in the case labels, which are variable expanded. If none of the labels match before the “default” label is found, then the execution begins after the default label. Each case label and the default label must appear at the beginning of a line. The command <code>breaksw</code> causes execution to continue after the <code>endsw</code>. Otherwise control may fall through case labels and the default label as in C. If no label matches and there is no default, execution continues after the <code>endsw</code>.  </dd> 
<dt><code>time</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>time</code> <var>command</var></dt> 
<dd>With no argument, a summary of time used by this shell and its children is printed. If arguments are given, the specified simple command is timed and a time summary as described under the <code>time</code> variable is printed. If necessary, an extra shell is created to print the time statistic when the command completes.  </dd> 
<dt><code>umask</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>umask</code> <var>value</var></dt> 
<dd>The file creation mask is displayed (first form) or set to the specified value (second form). The mask is given in octal. Common values for the mask are 002 giving all access to the group and read and execute access to others or 022 giving all access except write access for users in the group or others. The <a href="/docs/linux/man/2-chmod/">chmod</a>(2) manual page provides the complete list of bits that can be set.  </dd> 
<dt><code>unalias</code> <var>pattern</var></dt> 
<dd>All aliases whose names match the specified pattern are discarded. Thus all aliases are removed by <code>unalias *</code>. It is not an error for nothing to be <code>unalias</code>ed.  </dd> 
<dt><code>unhash</code></dt> 
<dd>Use of the internal hash table to speed location of executed programs is disabled.  </dd> 
<dt><code>unlimit</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>unlimit</code> <var>resource</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>unlimit</code> <code>-h</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>unlimit</code> <code>-h</code> <var>resource</var></dt> 
<dd>Removes the limitation on <var>resource</var>. If no <var>resource</var> is specified, then all <var>resource</var> limitations are removed. If <code>-h</code> is given, the corresponding hard limits are removed. Only the superuser may do this.  </dd> 
<dt><code>unset</code> <var>pattern</var></dt> 
<dd>All variables whose names match the specified pattern are removed. Thus all variables are removed by <code>unset *</code>; this has noticeably distasteful side-effects. It is not an error for nothing to be <code>unset</code>.  </dd> 
<dt><code>unsetenv</code> <var>pattern</var></dt> 
<dd>Removes all variables whose names match the specified pattern from the environment. See also the <code>setenv</code> command above and <a href="/docs/linux/man/1-printenv/">printenv</a>(1).  </dd> 
<dt><code>wait</code></dt> 
<dd>Wait for all background jobs. If the shell is interactive, then an interrupt can disrupt the wait. After the interrupt, the shell prints names and job numbers of all jobs known to be outstanding.  </dd> 
<dt><code>which</code> <var>command</var></dt> 
<dd>Displays the resolved command that will be executed by the shell.  </dd> 
<dt><code>while</code> (<var>expr</var>)</dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> 
<dt><code>end</code></dt> 
<dd>While the specified expression evaluates to non-zero, the commands between the <code>while</code> and the matching <code>end</code> are evaluated. <code>break</code> and <code>continue</code> may be used to terminate or continue the loop prematurely. (The <code>while</code> and <code>end</code> must appear alone on their input lines.) Prompting occurs here the first time through the loop as for the <code>foreach</code> statement if the input is a terminal.  </dd> 
<dt><code>%</code><var>job</var></dt> 
<dd>Brings the specified job into the foreground.  </dd> 
<dt><code>%</code><var>job</var> <code>&amp;</code></dt> 
<dd>Continues the specified job in the background.  </dd> 
<dt><code>@</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name</var>= expr</dt> <dd style="width: auto;"> </dd> 
<dt><code>@</code> <var>name[index]</var>= expr</dt> 
<dd>The first form prints the values of all the shell variables. The second form sets the specified <var>name</var> to the value of <var>expr</var>. If the expression contains ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>&amp;</code>’ or ‘<code>|</code>’ then at least this part of the expression must be placed within ‘<code>(</code>’ ‘<code>)</code>’. The third form assigns the value of <var>expr</var> to the <var>index</var>'th argument of <var>name</var>. Both <var>name</var> and its <var>index</var>'th component must already exist. <p>The operators ‘<code>*=</code>’, ‘<code>+=</code>’, etc. are available as in C. The space separating the name from the assignment operator is optional. Spaces are, however, mandatory in separating components of <var>expr</var>, which would otherwise be single words.</p> <p>Special postfix ‘<code>++</code>’ and ‘<code>--</code>’ operators increment and decrement <var>name</var> respectively; i.e., “@ i++”.</p> </dd>
</dl> <h3>Pre-defined and environment variables</h3>
<p>The following variables have special meaning to the shell. Of these, <var>argv</var>, <var>cwd</var>, <var>home</var>, <var>path</var>, <var>prompt</var>, <var>shell</var> and <var>status</var> are always set by the shell. Except for <var>cwd</var> and <var>status</var>, this setting occurs only at initialization; these variables will not then be modified unless done explicitly by the user.</p>
<p>The shell copies the environment variable <code>USER</code> into the variable <var>user</var>, <code>TERM</code> into <var>term</var>, and <code>HOME</code> into <var>home</var>, and copies these back into the environment whenever the normal shell variables are reset. The environment variable <code>PATH</code> is likewise handled; it is not necessary to worry about its setting other than in the file .cshrc as inferior <code>csh</code> processes will import the definition of <var>path</var> from the environment, and re-export it if you then change it.</p>
<dl> 
<dt><code>argv</code></dt> 
<dd>Set to the arguments to the shell, it is from this variable that positional parameters are substituted; i.e., “$1” is replaced by “$argv[1]”, etc.</dd> 
<dt><code>cdpath</code></dt> 
<dd>Gives a list of alternate directories searched to find subdirectories in <code>chdir</code> commands.</dd> 
<dt><code>cwd</code></dt> 
<dd>The full pathname of the current directory.</dd> 
<dt><code>echo</code></dt> 
<dd>Set when the <code>-x</code> command-line option is given. Causes each command and its arguments to be echoed just before it is executed. For non-built-in commands all expansions occur before echoing. Built-in commands are echoed before command and filename substitution, since these substitutions are then done selectively.</dd> 
<dt><code>filec</code></dt> 
<dd>Enable file name completion.</dd> 
<dt><code>histchars</code></dt> 
<dd>Can be given a string value to change the characters used in history substitution. The first character of its value is used as the history substitution character, replacing the default character ‘<code>!</code>’. The second character of its value replaces the character ‘<code>^</code>’ in quick substitutions.</dd> 
<dt><code>histfile</code></dt> 
<dd>Can be set to the pathname where history is going to be saved/restored.</dd> 
<dt><code>history</code></dt> 
<dd>Can be given a numeric value to control the size of the history list. Any command that has been referenced in this many events will not be discarded. Too large values of <var>history</var> may run the shell out of memory. The last executed command is always saved on the history list.</dd> 
<dt><code>home</code></dt> 
<dd>The home directory of the invoker, initialized from the environment. The filename expansion of “~” refers to this variable.</dd> 
<dt><code>ignoreeof</code></dt> 
<dd>If set, the shell ignores end-of-file from input devices which are terminals. This prevents shells from accidentally being killed by control-Ds.</dd> 
<dt><code>mail</code></dt> 
<dd>The files where the shell checks for mail. This checking is done after each command completion that will result in a prompt, if a specified interval has elapsed. The shell says “You have new mail.” if the file exists with an access time not greater than its modify time. <p>If the first word of the value of <var>mail</var> is numeric it specifies a different mail checking interval, in seconds, than the default, which is 10 minutes.</p> <p>If multiple mail files are specified, then the shell says “New mail in <var>name</var>” when there is mail in the file <var>name</var>.</p> </dd> 
<dt><code>noclobber</code></dt> 
<dd>As described in the section on Input/output, restrictions are placed on output redirection to ensure that files are not accidentally destroyed, and that ‘<code>&gt;&gt;</code>’ redirections refer to existing files.</dd> 
<dt><code>noglob</code></dt> 
<dd>If set, filename expansion is inhibited. This inhibition is most useful in shell scripts that are not dealing with filenames, or after a list of filenames has been obtained and further expansions are not desirable.</dd> 
<dt><code>nonomatch</code></dt> 
<dd>If set, it is not an error for a filename expansion to not match any existing files; instead the primitive pattern is returned. It is still an error for the primitive pattern to be malformed; i.e., “echo [” still gives an error.</dd> 
<dt><code>notify</code></dt> 
<dd>If set, the shell notifies asynchronously of job completions; the default is to present job completions just before printing a prompt.</dd> 
<dt><code>path</code></dt> 
<dd>Each word of the <var>path</var> variable specifies a directory in which commands are to be sought for execution. A null word specifies the current directory. If there is no <var>path</var> variable then only full path names will execute. The usual search path is “.”, “/bin”, “/usr/bin”, “/sbin” and “/usr/sbin”, but this may vary from system to system. For the superuser the default search path is “/bin”, “/usr/bin”, “/sbin”, and “/usr/sbin”. A shell that is given neither the <code>-c</code> nor the <code>-t</code> option will normally hash the contents of the directories in the <var>path</var> variable after reading <var>.cshrc</var>, and each time the <var>path</var> variable is reset. If new commands are added to these directories while the shell is active, it may be necessary to do a <code>rehash</code> or the commands may not be found.</dd> 
<dt><code>prompt</code></dt> 
<dd>The string that is printed before each command is read from an interactive terminal input. If a ‘<code>!</code>’ appears in the string, it will be replaced by the current event number unless a preceding ‘<code>\</code>’ is given. Default is the first part of the hostname, followed by “%”, or “#” for the superuser.</dd> 
<dt><code>savehist</code></dt> 
<dd>Is given a numeric value to control the number of entries of the history list that are saved in ~/.history when the user logs out. Any command that has been referenced in this many events will be saved. During start up the shell sources ~/.history into the history list enabling history to be saved across logins. Too large values of <var>savehist</var> will slow down the shell during start up. If <var>savehist</var> is just set, the shell will use the value of <var>history</var>.</dd> 
<dt><code>shell</code></dt> 
<dd>The file in which the shell resides. This variable is used in forking shells to interpret files that have execute bits set, but which are not executable by the system. (See the description of Non-built-in command execution below.) Initialized to the (system-dependent) home of the shell.</dd> 
<dt><code>status</code></dt> 
<dd>The status returned by the last command. If it terminated abnormally, then 0200 is added to the status. Built-in commands that fail return exit status 1, all other built-in commands set status to 0.</dd> 
<dt><code>time</code></dt> 
<dd>Controls automatic timing of commands. If set, then any command that takes more than this many CPU seconds will cause a line giving user, system, and real times, and a utilization percentage which is the ratio of user plus system times to real time to be printed when it terminates.</dd> 
<dt><code>verbose</code></dt> 
<dd>Set by the <code>-v</code> command-line option, causes the words of each command to be printed after history substitution.</dd>
</dl> <h3>Non-built-in command execution</h3>
<p>When a command to be executed is found to not be a built-in command, the shell attempts to execute the command via <a href="/docs/linux/man/2-execve/">execve</a>(2). Each word in the variable <var>path</var> names a directory from which the shell will attempt to execute the command. If it is given neither a <code>-c</code> nor a <code>-t</code> option, the shell will hash the names in these directories into an internal table so that it will only try an <code>exec</code> in a directory if there is a possibility that the command resides there. This shortcut greatly speeds command location when many directories are present in the search path. If this mechanism has been turned off (via <code>unhash</code>), or if the shell was given a <code>-c</code> or <code>-t</code> argument, and in any case for each directory component of <var>path</var> that does not begin with a ‘<code>/</code>’, the shell concatenates with the given command name to form a path name of a file which it then attempts to execute.</p>
<p>Parenthesized commands are always executed in a sub-shell. Thus</p>

<p><code>(cd; pwd); pwd</code></p>
<p>prints the <var>home</var> directory; leaving you where you were (printing this after the home directory), while</p>

<p><code>cd; pwd</code></p>
<p>leaves you in the <var>home</var> directory. Parenthesized commands are most often used to prevent <code>chdir</code> from affecting the current shell.</p>
<p>If the file has execute permissions but is not an executable binary to the system, then it is assumed to be a file containing shell commands and a new shell is spawned to read it.</p>
<p>If there is an alias for <code>shell</code> then the words of the alias will be prepended to the argument list to form the shell command. The first word of the alias should be the full path name of the shell (e.g., “$shell”). Note that this is a special, late occurring, case of <code>alias</code> substitution, and only allows words to be prepended to the argument list without change.</p> <h3>Signal handling</h3>
<p>The shell normally ignores <code>SIGQUIT</code> signals. Jobs running detached (either by <code>&amp;</code> or the <code>bg</code> or <code>%... &amp;</code> commands) are immune to signals generated from the keyboard, including hangups. Other signals have the values which the shell inherited from its parent. The shell's handling of interrupts and terminate signals in shell scripts can be controlled by <code>onintr</code>. Login shells catch the <code>SIGTERM</code> (terminate) signal; otherwise this signal is passed on to children from the state in the shell's parent. Interrupts are not allowed when a login shell is reading the file .logout.</p> <h2>LIMITATIONS</h2>
<p>Word lengths: Words can be no longer than 1024 characters. The number of arguments to a command that involves filename expansion is limited to 1/6th the number of characters allowed in an argument list. Command substitutions may substitute no more characters than are allowed in an argument list. To detect looping, the shell restricts the number of <code>alias</code> substitutions on a single line to 20.</p> <h2>FILES</h2>
<dl> 
<dt>~/.cshrc</dt> 
<dd>read at beginning of execution by each shell</dd> 
<dt>~/.login</dt> 
<dd>read by login shell, after .cshrc at login</dd> 
<dt>~/.logout</dt> 
<dd>read by login shell, at logout</dd> 
<dt>/bin/sh</dt> 
<dd>standard shell, for shell scripts not starting with a ‘<code>#</code>’</dd> 
<dt>/tmp/sh.*</dt> 
<dd>temporary file for ‘<code>&lt;&lt;</code>’</dd> 
<dt>/etc/passwd</dt> 
<dd>source of home directories for “~name”</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ksh/">ksh</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/4-tty/">tty</a>(4), <a href="/docs/linux/man/7-environ/">environ</a>(7), script(7)</p>
<p><cite>W. Joy, An Introduction to the C shell.</cite></p> <h2>HISTORY</h2>
<p><code>csh</code> first appeared in 2BSD. It was a first implementation of a command language interpreter incorporating a history mechanism (see History substitutions), job control facilities (see Jobs), interactive file name and user name completion (see File name completion), and a C-like syntax. There are now many shells that also have these mechanisms, plus a few more (and maybe some bugs too), which are available through the usenet.</p> <h2>AUTHORS</h2>
<p>Bill Joy, 1978. Job control and directory stack features first implemented by J.E. Kulp of IIASA, Laxenburg, Austria, with different syntax than that used now. File name completion code written by Ken Greer, HP Labs. Eight-bit implementation by Christos S. Zoulas, Cornell University.</p> <h2>BUGS</h2>
<p>When a command is restarted from a stop, the shell prints the directory it started in if this is different from the current directory; this can be misleading (i.e., wrong) as the job may have changed directories internally.</p>
<p>Shell built-in functions are not stoppable/restartable. Command sequences of the form “a ; b ; c” are also not handled gracefully when stopping is attempted. If you suspend ‘<code>b</code>’, the shell will immediately execute ‘<code>c</code>’. This is especially noticeable if this expansion results from an alias. It suffices to place the sequence of commands in ()'s to force it to a sub-shell; i.e., “(a ; b ; c)”.</p>
<p>Control over tty output after processes are started is primitive; perhaps this will inspire someone to work on a good virtual terminal interface. In a virtual terminal interface much more interesting things could be done with output control.</p>
<p>Alias substitution is most often used to clumsily simulate shell procedures; shell procedures should be provided instead of aliases.</p>
<p>Commands within loops, prompted for by ‘<code>?</code>’, are not placed on the <code>history</code> list. Control structure should be parsed instead of being recognized as built-in commands. This would allow control commands to be placed anywhere, to be combined with ‘<code>|</code>’, and to be used with ‘<code>&amp;</code>’ and ‘<code>;</code>’ metasyntax.</p>
<p>It should be possible to use the ‘<code>:</code>’ modifiers on the output of command substitutions.</p>
<p>The way the <var>filec</var> facility is implemented is ugly and expensive.</p>
