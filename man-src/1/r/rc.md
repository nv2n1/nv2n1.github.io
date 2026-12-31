---

title: "rc(1)"
name: "rc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rc/"
description: "rc, cd, eval, exec, exit, flag, rfork, shift, wait, whatis, ., ~ – command language"
---

<p>rc, cd, eval, exec, exit, flag, rfork, shift, wait, whatis, ., ~ – command language</p> <h2>SYNOPSIS</h2>
<pre><code>rc [ -srdiIlxepvV ] [ -c command ] [ file [ arg ... ]]</code></pre><h2>DESCRIPTION</h2>
<p><i>Rc</i> is the Plan 9 shell. It executes command lines read from a terminal or a file or, with the <b>-c</b> flag, from <i>rc's</i> argument list.</p> <h3>Command Lines</h3>
<p>A command line is a sequence of commands, separated by ampersands or semicolons (<b>&amp;</b> or <b>;</b>), terminated by a newline. The commands are executed in sequence from left to right. <i>Rc</i> does not wait for a command followed by <b>&amp;</b> to finish executing before starting the following command. Whenever a command followed by <b>&amp;</b> is executed, its process id is assigned to the <i>rc</i> variable <b>$apid</b>. Whenever a command <i>not</i> followed by <b>&amp;</b> exits or is terminated, the <i>rc</i> variable <b>$status</b> gets the process's wait message (see <i><a href="/docs/linux/man/3-wait/">wait</a></i>(3)); it will be the null string if the command was successful.</p>
<p>A long command line may be continued on subsequent lines by typing a backslash (<b>\</b>) followed by a newline. This sequence is treated as though it were a blank. Backslash is not otherwise a special character.</p>
<p>A number-sign (<b>#</b>) and any following characters up to (but not including) the next newline are ignored, except in quotation marks.</p> <h3>Simple Commands</h3>
<p>A simple command is a sequence of arguments interspersed with I/O redirections. If the first argument is the name of an <i>rc</i> function or of one of <i>rc's</i> built-in commands, it is executed by <i>rc</i>. Otherwise if the name starts with a slash (<b>/</b>), it must be the path name of the program to be executed. Names containing no initial slash are searched for in a list of directory names stored in <b>$path</b>. The first executable file of the given name found in a directory in <b>$path</b> is the program to be executed. To be executable, the user must have execute permission (see <i><a href="/docs/linux/man/3-stat/">stat</a></i>(3)) and the file must be either an executable binary for the current machine's CPU type, or a shell script. Shell scripts begin with a line containing the full path name of a shell (usually <b>/bin/rc</b>), prefixed by</p>
<p>The first word of a simple command cannot be a keyword unless it is quoted or otherwise disguised. The keywords are</p>
<pre>	for in while if not switch fn ~ ! @
</pre> <h3>Arguments and Variables</h3>
<p>A number of constructions may be used where <i>rc's</i> syntax requires an argument to appear. In many cases a construction's value will be a list of arguments rather than a single string.</p>
<p>The simplest kind of argument is the unquoted word: a sequence of one or more characters none of which is a blank, tab, newline, or any of the following:</p>
<pre>	# ; &amp; | ^ $ = ` ' { } ( ) &lt; &gt;
</pre><p>An unquoted word that contains any of the characters <b>*</b> <b>?</b> <b>[</b> is a pattern for matching against file names. The character <b>*</b> matches any sequence of characters, <b>?</b> matches any single character, and <b>[</b><i>class</i><b>]</b> matches any character in the <i>class</i>. If the first character of <i>class</i> is <b>~</b>, the class is complemented. The <i>class</i> may also contain pairs of characters separated by <b>-</b>, standing for all characters lexically between the two. The character <b>/</b> must appear explicitly in a pattern, as must the first character of the path name components <b>.</b> and <b>..</b>. A pattern is replaced by a list of arguments, one for each path name matched, except that a pattern matching no names is not replaced by the empty list, but rather stands for itself. Pattern matching is done after all other operations. Thus,</p><pre>	x=/tmp echo $x^/*.c
</pre><p>matches <b>/tmp/*.c</b>, rather than matching <b>/*.c</b> and then prefixing <b>/tmp</b>.</p><p>A quoted word is a sequence of characters surrounded by single quotes (<b>'</b>). A single quote is represented in a quoted word by a pair of quotes (<b>''</b>).</p>
<p>Each of the following is an argument.</p>
<p><b>(</b><i>arguments</i><b>)</b> <br/> The value of a sequence of arguments enclosed in parentheses is a list comprising the members of each element of the sequence. Argument lists have no recursive structure, although their syntax may suggest it. The following are entirely equivalent:</p>
<pre>	echo hi there everybody
	((echo) (hi there) everybody)
</pre>
<p><b>$</b><i>argument</i></p>
<p><b>$</b><i>argument</i><b>(</b><i>subscript</i><b>)</b> <br/> The <i>argument</i> after the <b>$</b> is the name of a variable whose value is substituted. Multiple levels of indirection are possible, but of questionable utility. Variable values are lists of strings. If <i>argument</i> is a number <i>n</i>, the value is the <i>n</i>th element of <b>$*</b>, unless <b>$*</b> doesn't have <i>n</i> elements, in which case the value is empty. If <i>argument</i> is followed by a parenthesized list of subscripts, the value substituted is a list composed of the requested elements (origin 1). The parenthesis must follow the variable name with no spaces. Subscripts can also take the form <i>m</i><b>-</b><i>n</i> or <i>m</i><b>-</b> to indicate a sequence of elements. Assignments to variables are described below.</p>
<p><b>$#</b><i>argument</i> <br/> The value is the number of elements in the named variable. A variable never assigned a value has zero elements.</p>
<p>$&quot;<i>argument</i> <br/> The value is a single string containing the components of the named variable separated by spaces. A variable with zero elements yields the empty string.</p>
<p><b>`{</b><i>command</i><b>}</b> <br/> <i>rc</i> executes the <i>command</i> and reads its standard output, splitting it into a list of arguments, using characters in <b>$ifs</b> as separators. If <b>$ifs</b> is not otherwise set, its value is <b>' \t\n'</b>.</p>
<p><b>&lt;{</b><i>command</i><b>}</b></p>
<p><b>&gt;{</b><i>command</i><b>}</b> <br/> The <i>command</i> is executed asynchronously with its standard output or standard input connected to a pipe. The value of the argument is the name of a file referring to the other end of the pipe. This allows the construction of non-linear pipelines. For example, the following runs two commands <b>old</b> and <b>new</b> and uses <b>cmp</b> to compare their outputs</p>
<pre>	cmp &lt;{old} &lt;{new}
</pre>
<p><i>argument</i><b>^</b><i>argument</i> <br/> The <b>^</b> operator concatenates its two operands. If the two operands have the same number of components, they are concatenated pairwise. If not, then one operand must have one component, and the other must be non-empty, and concatenation is distributive.</p> <h3>Free Carets</h3>
<p>In most circumstances, <i>rc</i> will insert the <b>^</b> operator automatically between words that are not separated by white space. Whenever one of <b>$</b> <b>'</b> <b>`</b> follows a quoted or unquoted word or an unquoted word follows a quoted word with no intervening blanks or tabs, a <b>^</b> is inserted between the two. If an unquoted word immediately follows a <b>$</b> and contains a character other than an alphanumeric, underscore, or <b>*</b>, a <b>^</b> is inserted before the first such character. Thus</p>
<dl> 
 
<dd><b>cc -$flags $stem.c</b></dd>
</dl>
<p>is equivalent to</p>
<dl> 
 
<dd><b>cc -^$flags $stem^.c</b></dd>
</dl> <h3>I/O Redirections</h3>
<p>The sequence <b>&gt;</b><i>file</i> redirects the standard output file (file descriptor 1, normally the terminal) to the named <i>file</i>; <b>&gt;&gt;</b><i>file</i> appends standard output to the file. The standard input file (file descriptor 0, also normally the terminal) may be redirected from a file by the sequence <b>&lt;</b><i>file</i><b>,</b> or from an inline `here document' by the sequence <b>&lt;&lt;</b><i>eof-marker.</i> The contents of a here document are lines of text taken from the command input stream up to a line containing nothing but the <i>eof-marker</i>, which may be either a quoted or unquoted word. If <i>eof-marker</i> is unquoted, variable names of the form <b>$</b><i>word</i> have their values substituted from <i>rc's</i> environment. If <b>$</b><i>word</i> is followed by a caret (<b>^</b>), the caret is deleted. If <i>eof-marker</i> is quoted, no substitution occurs.</p>
<p>Redirections may be applied to a file-descriptor other than standard input or output by qualifying the redirection operator with a number in square brackets. For example, the diagnostic output (file descriptor 2) may be redirected by writing <b>cc junk.c &gt;[2]junk</b>.</p>
<p>A file descriptor may be redirected to an already open descriptor by writing <b>&gt;[</b><i>fd0</i><b>=</b><i>fd1</i><b>]</b> or <b>&lt;[</b><i>fd0</i><b>=</b><i>fd1</i><b>].</b> <i>Fd1</i> is a previously opened file descriptor and <i>fd0</i> becomes a new copy (in the sense of <i><a href="/docs/linux/man/3-dup/">dup</a></i>(3)) of it. A file descriptor may be closed by writing <b>&gt;[</b><i>fd0</i><b>=]</b> or <b>&lt;[</b><i>fd0</i><b>=].</b></p>
<p>Redirections are executed from left to right. Therefore, <b>cc junk.c &gt;/dev/null &gt;[2=1]</b> and <b>cc junk.c &gt;[2=1] &gt;/dev/null</b> have different effects: the first puts standard output in <b>/dev/null</b> and then puts diagnostic output in the same place, where the second directs diagnostic output to the terminal and sends standard output to <b>/dev/null</b>.</p> <h3>Compound Commands</h3>
<p>A pair of commands separated by a pipe operator (<b>|</b>) is a command. The standard output of the left command is sent through a pipe to the standard input of the right command. The pipe operator may be decorated to use different file descriptors. <b>|[</b><i>fd</i><b>]</b> connects the output end of the pipe to file descriptor <i>fd</i> rather than 1. <b>|[</b><i>fd0</i><b>=</b><i>fd1</i><b>]</b> connects output to <i>fd1</i> of the left command and input to <i>fd0</i> of the right command.</p>
<p>A pair of commands separated by <b>&amp;&amp;</b> or <b>||</b> is a command. In either case, the left command is executed and its exit status examined. If the operator is <b>&amp;&amp;</b> the right command is executed if the left command's status is null. <b>||</b> causes the right command to be executed if the left command's status is non-null.</p>
<p>The exit status of a command may be inverted (non-null is changed to null, null is changed to non-null) by preceding it with a <b>!</b>.</p>
<p>The <b>|</b> operator has highest precedence, and is left-associative (i.e. binds tighter to the left than the right). <b>!</b> has intermediate precedence, and <b>&amp;&amp;</b> and <b>||</b> have the lowest precedence.</p>
<p>The unary <b>@</b> operator, with precedence equal to <b>!</b>, causes its operand to be executed in a subshell.</p>
<p>Each of the following is a command.</p>
<p><b>if (</b> <i>list</i> <b>)</b> <i>command</i> <br/> A <i>list</i> is a sequence of commands, separated by <b>&amp;</b>, <b>;</b>, or newline. It is executed and if its exit status is null, the <i>command</i> is executed.</p>
<p><b>if not</b> <i>command</i> <br/> The immediately preceding command must have been <b>if(</b><i>list</i><b>)</b> <i>command</i>. If its condition was non-zero, the <i>command</i> is executed.</p>
<p><b>for(</b><i>name</i> <b>in</b> <i>arguments</i><b>)</b> <i>command</i></p>
<p><b>for(</b><i>name</i><b>)</b> <i>command</i> <br/> The <i>command</i> is executed once for each <i>argument</i> with that argument assigned to <i>name</i>. If the argument list is omitted, <b>$*</b> is used.</p>
<p><b>while(</b><i>list</i><b>)</b> <i>command</i> <br/> The <i>list</i> is executed repeatedly until its exit status is non-null. Each time it returns null status, the <i>command</i> is executed. An empty <i>list</i> is taken to give null status.</p>
<p><b>switch(</b><i>argument</i><b>){</b><i>list</i><b>}</b> <br/> The <i>list</i> is searched for simple commands beginning with the word <b>case</b>. (The search is only at the `top level' of the <i>list</i>. That is, <b>cases</b> in nested constructs are not found.) <i>Argument</i> is matched against each word following <b>case</b> using the pattern-matching algorithm described above, except that <b>/</b> and the first characters of <b>.</b> and <b>..</b> need not be matched explicitly. When a match is found, commands in the list are executed up to the next following <b>case</b> command (at the top level) or the closing brace.</p>
<p><b>{</b><i>list</i><b>}</b> <br/> Braces serve to alter the grouping of commands implied by operator priorities. The <i>body</i> is a sequence of commands separated by <b>&amp;</b>, <b>;</b>, or newline.</p>
<p><b>fn </b><i>name</i><b>{</b><i>list</i><b>}</b></p>
<p><b>fn </b><i>name</i> <br/> The first form defines a function with the given <i>name</i>. Subsequently, whenever a command whose first argument is <i>name</i> is encountered, the current value of the remainder of the command's argument list will be assigned to <b>$*</b>, after saving its current value, and <i>rc</i> will execute the <i>list</i>. The second form removes <i>name</i>'s function definition.</p>
<p><b>fn </b><i>note</i><b>{</b><i>list</i><b>}</b> <br/>
</p>
<p><b>fn </b><i>note</i> <br/> A function with a special name will be called when <i>rc</i> receives a corresponding note; see <i>notify</i>(3). The valid note names (and corresponding notes) are <b>sighup</b> (<b>hangup</b>), <b>sigint</b> (<b>interrupt</b>), <b>sigalrm</b> (<b>alarm</b>), and <b>sigfpe</b> (floating point trap). By default <i>rc</i> exits on receiving any signal, except when run interactively, in which case interrupts and quits normally cause <i>rc</i> to stop whatever it's doing and start reading a new command. The second form causes <i>rc</i> to handle a signal in the default manner. <i>Rc</i> recognizes an artificial note, <b>sigexit</b>, which occurs when <i>rc</i> is about to finish executing.</p>
<p><i>name</i><b>=</b><i>argument command</i> <br/> Any command may be preceded by a sequence of assignments interspersed with redirections. The assignments remain in effect until the end of the command, unless the command is empty (i.e. the assignments stand alone), in which case they are effective until rescinded by later assignments.</p> <h3>Built-in Commands</h3>
<p>These commands are executed internally by <i>rc</i>, usually because their execution changes or depends on <i>rc</i>'s internal state.</p>
<p><b>.</b><i> file ...</i> <br/> Execute commands from <i>file</i>. <b>$*</b> is set for the duration to the remainder of the argument list following <i>file</i>. <i>File</i> is searched for using <b>$path</b>.</p>
<p><b>builtin</b><i> command ...</i> <br/> Execute <i>command</i> as usual except that any function named <i>command</i> is ignored in favor of the built-in meaning.</p>
<p><b>cd [</b><i>dir</i><b>]</b> <br/> Change the current directory to <i>dir</i>. The default argument is <b>$home</b>. <i>dir</i> is searched for in each of the directories mentioned in <b>$cdpath</b>.</p>
<p><b>eval [</b><i>arg ...</i><b>]</b> <br/> The arguments are concatenated separated by spaces into a single string, read as input to <i>rc</i>, and executed.</p>
<p><b>exec [</b><i>command ...</i><b>]</b> <br/> This instance of <i>rc</i> replaces itself with the given (non-built-in) <i>command</i>.</p>
<p><b>flag </b><i>f</i><b> [+-]</b> <br/> Either set (<b>+</b>), clear (<b>-</b>), or test (neither <b>+</b> nor <b>-</b>) the flag <i>f</i>, where <i>f</i> is a single character, one of the command line flags (see Invocation, below).</p>
<p><b>exit [</b><i>status</i><b>]</b> <br/> Exit with the given exit status. If none is given, the current value of <b>$status</b> is used.</p>
<p><b>rfork </b>[<b>nNeEsfFm</b>] <br/> Become a new process group using <b>rfork(</b><i>flags</i><b>)</b> where <i>flags</i> is composed of the bitwise OR of the <b>rfork</b> flags specified by the option letters (see <i><a href="/docs/linux/man/2-fork/">fork</a></i>(2)). If no <i>flags</i> are given, they default to <b>ens</b>. The <i>flags</i> and their meanings are: <b>n</b> is <b>RFNAMEG</b>; <b>N</b> is <b>RFCNAMEG</b>; <b>e</b> is <b>RFENVG</b>; <b>E</b> is <b>RFCENVG</b>; <b>s</b> is <b>RFNOTEG</b>; <b>f</b> is <b>RFFDG</b>; <b>F</b> is <b>RFCFDG</b>; and <b>m</b> is <b>RFNOMNT</b>.</p>
<p><b>shift [</b><i>n</i><b>]</b> <br/> Delete the first <i>n</i> (default 1) elements of <b>$*</b>.</p>
<p><b>wait [</b><i>pid</i><b>]</b> <br/> Wait for the process with the given <i>pid</i> to exit. If no <i>pid</i> is given, all outstanding processes are waited for.</p>
<p><b>whatis</b><i> name ...</i> <br/> Print the value of each <i>name</i> in a form suitable for input to <i>rc</i>. The output is an assignment to any variable, the definition of any function, a call to <b>builtin</b> for any built-in command, or the completed pathname of any executable file.</p>
<p><b>~</b><i> subject pattern ...</i> <br/> The <i>subject</i> is matched against each <i>pattern</i> in sequence. If it matches any pattern, <b>$status</b> is set to zero. Otherwise, <b>$status</b> is set to one. Patterns are the same as for file name matching, except that <b>/</b> and the first character of <b>.</b> and <b>..</b> need not be matched explicitly. The <i>patterns</i> are not subjected to file name matching before the <b>~</b> command is executed, so they need not be enclosed in quotation marks.</p> <h3>Environment</h3>
<p>The <i>environment</i> is a list of strings made available to executing binaries by the kernel. <i>Rc</i> creates an environment entry for each variable whose value is non-empty, and for each function. The string for a variable entry has the variable's name followed by <b>=</b> and its value. If the value has more than one component, these are separated by SOH (001) characters. The string for a function is just the <i>rc</i> input that defines the function. The name of a function in the environment is the function name preceded by</p>
<p>When <i>rc</i> starts executing it reads variable and function definitions from its environment.</p> <h3>Special Variables</h3>
<p>The following variables are set or used by <i>rc</i>.</p>
<dl> 
<dt><b>$*</b></dt> 
<dd>Set to <i>rc</i>'s argument list during initialization. Whenever a <b>.</b> command or a function is executed, the current value is saved and <b>$*</b> receives the new argument list. The saved value is restored on completion of the <b>.</b> or function.</dd> 
<dt><b>$apid</b></dt> 
<dd>Whenever a process is started asynchronously with <b>&amp;</b>, <b>$apid</b> is set to its process id.</dd> 
<dt><b>$home</b></dt> 
<dd>The default directory for <b>cd</b>.</dd> 
<dt><b>$ifs</b></dt> 
<dd>The input field separators used in backquote substitutions. If <b>$ifs</b> is not set in <i>rc</i>'s environment, it is initialized to blank, tab and newline.</dd> 
<dt><b>$path</b></dt> 
<dd>The search path used to find commands and input files for the <b>.</b> command. If not set in the environment, it is initialized by parsing the <b>$PATH</b> variable (as in <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1)) or by <b>path=(. /bin)</b>. The variables <b>$path</b> and <b>$PATH</b> are maintained together: changes to one will be reflected in the other.</dd> 
<dt><b>$pid</b></dt> 
<dd>Set during initialization to <i>rc</i>'s process id.</dd> 
<dt><b>$prompt</b></dt> 
<dd>When <i>rc</i> is run interactively, the first component of <b>$prompt</b> is printed before reading each command. The second component is printed whenever a newline is typed and more lines are required to complete the command. If not set in the environment, it is initialized by <b>prompt=('% ' ' ')</b>.</dd> 
<dt><b>$status</b></dt> 
<dd>Set to the wait message of the last-executed program. (unless started with <b>&amp;).</b> <b>!</b> and <b>~</b> also change <b>$status</b>. Its value is used to control execution in <b>&amp;&amp;</b>, <b>||</b>, <b>if</b> and <b>while</b> commands. When <i>rc</i> exits at end-of-file of its input or on executing an <b>exit</b> command with no argument, <b>$status</b> is its exit status.</dd>
</dl> <h3>Invocation</h3>
<p>If <i>rc</i> is started with no arguments it reads commands from standard input. Otherwise its first non-flag argument is the name of a file from which to read commands (but see <b>-c</b> below). Subsequent arguments become the initial value of <b>$*</b>. <i>Rc</i> accepts the following command-line flags.</p>
<dl> 
<dt><b>-c</b><i> string</i></dt> 
<dd>Commands are read from <i>string</i>.</dd> 
<dt><b>-s</b></dt> 
<dd>Print out exit status after any command where the status is non-null.</dd> 
<dt><b>-e</b></dt> 
<dd>Exit if <b>$status</b> is non-null after executing a simple command.</dd> 
<dt><b>-i</b></dt> 
<dd>If <b>-i</b> is present, or <i>rc</i> is given no arguments and its standard input is a terminal, it runs interactively. Commands are prompted for using <b>$prompt</b>.</dd> 
<dt><b>-I</b></dt> 
<dd>Makes sure <i>rc</i> is not run interactively.</dd> 
<dt><b>-l</b></dt> 
<dd>If <b>-l</b> is given or the first character of argument zero is <b>-</b>, <i>rc</i> reads commands from <b>$home/lib/profile</b>, if it exists, before reading its normal input.</dd> 
<dt><b>-p</b></dt> 
<dd>A no-op.</dd> 
<dt><b>-d</b></dt> 
<dd>A no-op.</dd> 
<dt><b>-v</b></dt> 
<dd>Echo input on file descriptor 2 as it is read.</dd> 
<dt><b>-x</b></dt> 
<dd>Print each simple command before executing it.</dd> 
<dt><b>-r</b></dt> 
<dd>Print debugging information (internal form of commands as they are executed).</dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/rc</b></p> <h2>SEE ALSO</h2>
<p>Tom Duff, ``Rc - The Plan 9 Shell''.</p> <h2>BUGS</h2>
<p>There should be a way to match patterns against whole lists rather than just single strings.</p>
<p>Using <b>~</b> to check the value of <b>$status</b> changes <b>$status</b>.</p>
<p>Functions that use here documents don't work.</p>
<p>Free carets don't get inserted next to keywords.</p>
<p>The <b>&lt;{</b><i>command</i><b>}</b> syntax depends on the underlying operating system providing a file descriptor device tree at <b>/dev/fd</b>.</p>
<p>By default, FreeBSD 5 does not provide file descriptors greater than 2 in <b>/dev/fd</b>. To fix this, add</p>
<dl> 
 
<dd> <pre>/fdescfs    /dev/fd    fdescfs    rw    0    0
    </pre> </dd>
</dl>
<p>to <b>/etc/fstab</b>, and then <b>mount</b> <b>/dev/fd</b>. (Adding the line to <b>fstab</b> ensures causes FreeBSD to mount the file system automatically at boot time.)</p>
