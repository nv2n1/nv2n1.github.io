---
title: "fish-language(1)"
name: "fish-language"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-language/"
description: "This document is a comprehensive overview of fish's scripting language."
---

<p>This document is a comprehensive overview of fish's scripting language.</p>
<p>For interactive features see Interactive use.</p> <h2>SYNTAX OVERVIEW</h2>
<p>Shells like fish are used by giving them commands. A command is executed by writing the name of the command followed by any arguments. For example:</p> 
<pre>echo hello world
</pre>
<p>echo command writes its arguments to the screen. In this example the output is <b>hello world</b>.</p>
<p>Everything in fish is done with commands. There are commands for repeating other commands, commands for assigning variables, commands for treating a group of commands as a single command, etc. All of these commands follow the same basic syntax.</p>
<p>Every program on your computer can be used as a command in fish. If the program file is located in one of the <b>PATH</b> directories, you can just type the name of the program to use it. Otherwise the whole filename, including the directory (like <b>/home/me/code/checkers/checkers</b> or <b>../checkers</b>) is required.</p>
<p>Here is a list of some useful commands:</p> <ul> <li>cd: Change the current directory</li> <li><b>ls</b>: List files and directories</li> <li><b>man</b>: Display a manual page - try <b>man ls</b> to get help on your &quot;ls&quot; command, or <b>man mv</b> to get information about &quot;mv&quot;.</li> <li><b>mv</b>: Move (rename) files</li> <li><b>cp</b>: Copy files</li> <li>open: Open files with the default application associated with each filetype</li> <li><b>less</b>: Display the contents of files</li>
</ul><p>Commands and arguments are separated by the space character <b>' '</b>. Every command ends with either a newline (by pressing the return key) or a semicolon <b>;</b>. Multiple commands can be written on the same line by separating them with semicolons.</p>
<p>A switch is a very common special type of argument. Switches almost always start with one or more hyphens <b>-</b> and alter the way a command operates. For example, the <b>ls</b> command usually lists the names of all files and directories in the current working directory. By using the <b>-l</b> switch, the behavior of <b>ls</b> is changed to not only display the filename, but also the size, permissions, owner, and modification time of each file.</p>
<p>Switches differ between commands and are usually documented on a command's manual page. There are some switches, however, that are common to most commands. For example, <b>--help</b> will usually display a help text, <b>--version</b> will usually display the command version, and <b>-i</b> will often turn on interactive prompting before taking action. Try <b>man your-command-here</b> to get information on your command's switches.</p>
<p>So the basic idea of fish is the same as with other unix shells: It gets a commandline, runs expansions, and the result is then run as a command.</p> <h2>TERMINOLOGY</h2>
<p>Here we define some of the terms used on this page and throughout the rest of the fish documentation:</p> <ul> <li><b>Argument</b>: A parameter given to a command. In <b>echo foo</b>, the &quot;foo&quot; is an argument.</li> <li><b>Builtin</b>: A command that is implemented by the shell. Builtins are so closely tied to the operation of the shell that it is impossible to implement them as external commands. In <b>echo foo</b>, the &quot;echo&quot; is a builtin.</li> <li><b>Command</b>: A program that the shell can run, or more specifically an external program that the shell runs in another process. External commands are provided on your system, as executable files. In <b>echo foo</b> the &quot;echo&quot; is a builtin command, in <b>command echo foo</b> the &quot;echo&quot; is an external command, provided by a file like /bin/echo.</li> <li><b>Function</b>: A block of commands that can be called as if they were a single command. By using functions, it is possible to string together multiple simple commands into one more advanced command.</li> <li><b>Job</b>: A running pipeline or command.</li> <li><b>Pipeline</b>: A set of commands strung together so that the output of one command is the input of the next command. <b>echo foo | grep foo</b> is a pipeline.</li> <li><b>Redirection</b>: An operation that changes one of the input or output streams associated with a job.</li> <li><b>Switch</b> or <b>Option</b>: A special kind of argument that alters the behavior of a command. A switch almost always begins with one or two hyphens. In <b>echo -n foo</b> the &quot;-n&quot; is an option.</li>
</ul><h2>QUOTES</h2>
<p>Sometimes you want to give a command an argument that contains characters special to fish, like spaces or <b>$</b> or <b>*</b>. To do that, you can use quotes:</p> 
<pre>rm &quot;my file.txt&quot;
</pre>
<p>to remove a file called <b>my file.txt</b> instead of trying to remove two files, <b>my</b> and <b>file.txt</b>.</p>
<p>fish understands two kinds of quotes: Single (<b>'</b>) and double (<b>&quot;</b>), and both work slightly differently.</p>
<p>Between single quotes, fish performs no expansions. Between double quotes, fish only performs variable expansion and command substitution in the <b>$(command)</b>. No other kind of expansion (including brace expansion or parameter expansion) is performed, and escape sequences (for example, <b>\n</b>) are ignored. Within quotes, whitespace is not used to separate arguments, allowing quoted arguments to contain spaces.</p>
<p>The only meaningful escape sequences in single quotes are <b>\'</b>, which escapes a single quote and <b>\\</b>, which escapes the backslash symbol. The only meaningful escapes in double quotes are <b>\&quot;</b>, which escapes a double quote, <b>\$</b>, which escapes a dollar character, <b>\</b> followed by a newline, which deletes the backslash and the newline, and <b>\\</b>, which escapes the backslash symbol.</p>
<p>Single quotes have no special meaning within double quotes and vice versa.</p>
<p>More examples:</p> 
<pre>grep 'enabled)$' foo.txt
</pre>
<p>searches for lines ending in <b>enabled)</b> in <b>foo.txt</b> (the <b>$</b> is special to <b>grep</b>: it matches the end of the line).</p> 
<pre>apt install &quot;postgres-*&quot;
</pre>
<p>installs all packages with a name starting with &quot;postgres-&quot;, instead of looking through the current directory for files named &quot;postgres-something&quot;.</p> <h2>ESCAPING CHARACTERS</h2>
<p>Some characters cannot be written directly on the command line. For these characters, so-called escape sequences are provided. These are:</p> <ul> <li><b>\a</b> represents the alert character.</li> <li><b>\e</b> represents the escape character.</li> <li><b>\f</b> represents the form feed character.</li> <li><b>\n</b> represents a newline character.</li> <li><b>\r</b> represents the carriage return character.</li> <li><b>\t</b> represents the tab character.</li> <li><b>\v</b> represents the vertical tab character.</li> <li><b>\xHH</b> or <b>\XHH</b>, where <b>HH</b> is a hexadecimal number, represents a byte of data with the specified value. For example, <b>\x9</b> is the tab character. If you are using a multibyte encoding, this can be used to enter invalid strings. Typically fish is run with the ASCII or UTF-8 encoding, so anything up to <b>\X7f</b> is an ASCII character.</li> <li><b>\ooo</b>, where <b>ooo</b> is an octal number, represents the ASCII character with the specified value. For example, <b>\011</b> is the tab character. The highest allowed value is <b>\177</b>.</li> <li><b>\uXXXX</b>, where <b>XXXX</b> is a hexadecimal number, represents the 16-bit Unicode character with the specified value. For example, <b>\u9</b> is the tab character.</li> <li><b>\UXXXXXXXX</b>, where <b>XXXXXXXX</b> is a hexadecimal number, represents the 32-bit Unicode character with the specified value. For example, <b>\U9</b> is the tab character. The highest allowed value is U10FFFF.</li> <li><b>\cX</b>, where <b>X</b> is a letter of the alphabet, represents the control sequence generated by pressing the control key and the specified letter. For example, <b>\ci</b> is the tab character. See C0 controls codes &lt;https://en.wikipedia.org/wiki/C0_and_C1_control_codes#C0_controls&gt; on Wikipedia.</li>
</ul><p>Some characters have special meaning to the shell. For example, an apostrophe <b>'</b> disables expansion (see Quotes). To tell the shell to treat these characters literally, escape them with a backslash. For example, the command:</p> 
<pre>echo \'hello world\'
</pre>
<p>outputs <b>'hello world'</b> (including the apostrophes), while the command:</p> 
<pre>echo 'hello world'
</pre>
<p>outputs <b>hello world</b> (without the apostrophes). In the former case the shell treats the apostrophes as literal <b>'</b> characters, while in the latter case it treats them as special expansion modifiers.</p>
<p>The special characters and their escape sequences are:</p> <ul> <li><b>\ </b> (backslash space) escapes the space character. This keeps the shell from splitting arguments on the escaped space.</li> <li><b>\$</b> escapes the dollar character.</li> <li><b>\\</b> escapes the backslash character.</li> <li><b>\*</b> escapes the star character.</li> <li><b>\?</b> escapes the question mark character (this is not necessary if the <b>qmark-noglob</b> feature flag is enabled).</li> <li><b>\~</b> escapes the tilde character.</li> <li><b>\#</b> escapes the hash character.</li> <li><b>\(</b> escapes the left parenthesis character.</li> <li><b>\)</b> escapes the right parenthesis character.</li> <li><b>\{</b> escapes the left curly bracket character.</li> <li><b>\}</b> escapes the right curly bracket character.</li> <li><b>\[</b> escapes the left bracket character.</li> <li><b>\]</b> escapes the right bracket character.</li> <li><b>\&lt;</b> escapes the less than character.</li> <li><b>\&gt;</b> escapes the more than character.</li> <li><b>\&amp;</b> escapes the ampersand character.</li> <li><b>\|</b> escapes the vertical bar character.</li> <li><b>\;</b> escapes the semicolon character.</li> <li><b>\&quot;</b> escapes the quote character.</li> <li><b>\'</b> escapes the apostrophe character.</li>
</ul><p>As a special case, <b>\</b> immediately followed by a literal new line is a &quot;continuation&quot; and tells fish to ignore the line break and resume input at the start of the next line (without introducing any whitespace or terminating a token).</p> <h2>INPUT/OUTPUT REDIRECTION</h2>
<p>Most programs use three input/output (I/O) streams:</p> <ul> <li>Standard input (stdin) for reading. Defaults to reading from the keyboard.</li> <li>Standard output (stdout) for writing output. Defaults to writing to the screen.</li> <li>Standard error (stderr) for writing errors and warnings. Defaults to writing to the screen.</li>
</ul><p>Each stream has a number called the file descriptor (FD): 0 for stdin, 1 for stdout, and 2 for stderr.</p>
<p>The destination of a stream can be changed using something called <i>redirection</i>. For example, <b>echo hello &gt; output.txt</b>, redirects the standard output of the <b>echo</b> command to a text file.</p> <ul> <li>To read standard input from a file, use <b>&lt;SOURCE_FILE</b>.</li> <li>To read standard input from a file or /dev/null if it can't be read, use <b>&lt;?SOURCE_FILE</b>.</li> <li>To write standard output to a file, use <b>&gt;DESTINATION</b>.</li> <li>To write standard error to a file, use <b>2&gt;DESTINATION</b>. [1]</li> <li>To append standard output to a file, use <b>&gt;&gt;DESTINATION_FILE</b>.</li> <li>To append standard error to a file, use <b>2&gt;&gt;DESTINATION_FILE</b>.</li> <li>To not overwrite (&quot;clobber&quot;) an existing file, use <b>&gt;?DESTINATION</b> or <b>2&gt;?DESTINATION</b>. This is known as the &quot;noclobber&quot; redirection.</li>
</ul><p><b>DESTINATION</b> can be one of the following:</p> <ul> <li>A filename to write the output to. Often <b>&gt;/dev/null</b> to silence output by writing it to the special &quot;sinkhole&quot; file.</li> <li>An ampersand (<b>&amp;</b>) followed by the number of another file descriptor like <b>&amp;2</b> for standard error. The output will be written to the destination descriptor.</li> <li>An ampersand followed by a minus sign (<b>&amp;-</b>). The file descriptor will be closed. Note: This may cause the program to fail because its writes will be unsuccessful.</li>
</ul><p>As a convenience, the redirection <b>&amp;&gt;</b> can be used to direct both stdout and stderr to the same destination. For example, <b>echo hello &amp;&gt; all_output.txt</b> redirects both stdout and stderr to the file <b>all_output.txt</b>. This is equivalent to <b>echo hello &gt; all_output.txt 2&gt;&amp;1</b>. You can also use <b>&amp;&gt;&gt;</b> to append both stdout and stderr to the same destination.</p>
<p>Any arbitrary file descriptor can be used in a redirection by prefixing the redirection with the FD number.</p> <ul> <li>To redirect the input of descriptor N, use <b>N&lt;DESTINATION</b>.</li> <li>To redirect the output of descriptor N, use <b>N&gt;DESTINATION</b>.</li> <li>To append the output of descriptor N to a file, use <b>N&gt;&gt;DESTINATION_FILE</b>.</li>
</ul><p>File descriptors cannot be used with a <b>&lt;?</b> input redirection, only a regular <b>&lt;</b> one.</p>
<p>For example:</p> 
<pre># Write `foo`'s standard error (file descriptor 2)
# to a file called &quot;output.stderr&quot;:
foo 2&gt; output.stderr
# if $num doesn't contain a number,
# this test will be false and print an error,
# so by ignoring the error we can be sure that we're dealing
# with a number in the &quot;if&quot; block:
if test &quot;$num&quot; -gt 2 2&gt;/dev/null
    # do things with $num as a number greater than 2
else
    # do things if $num is &lt;= 2 or not a number
end
# Save `make`s output in a file:
make &amp;&gt;/log
# Redirections stack and can be used with blocks:
begin
    echo stdout
    echo stderr &gt;&amp;2 # &lt;- this goes to stderr!
end &gt;/dev/null # ignore stdout, so this prints &quot;stderr&quot;
# print all lines that include &quot;foo&quot; from myfile, or nothing if it doesn't exist.
string match '*foo*' &lt;?myfile
</pre>
<p>It is an error to redirect a builtin, function, or block to a file descriptor above 2. However this is supported for external commands.</p>
<dl> 
<dt>[1]</dt> 
<dd>Previous versions of fish also allowed specifying this as <b>^DESTINATION</b>, but that made another character special so it was deprecated and removed. See feature flags.</dd>
</dl> <h2>PIPING</h2>
<p>Another way to redirect streams is a <i>pipe</i>. A pipe connects streams with each other. Usually the standard output of one command is connected with the standard input of another. This is done by separating commands with the pipe character <b>|</b>. For example:</p> 
<pre>cat foo.txt | head
</pre>
<p>The command <b>cat foo.txt</b> sends the contents of <b>foo.txt</b> to stdout. This output is provided as input for the <b>head</b> program, which prints the first 10 lines of its input.</p>
<p>It is possible to pipe a different output file descriptor by prepending its FD number and the output redirect symbol to the pipe. For example:</p> 
<pre>make fish 2&gt;| less
</pre>
<p>will attempt to build <b>fish</b>, and any errors will be shown using the <b>less</b> pager. [2]</p>
<p>As a convenience, the pipe <b>&amp;|</b> (as well as the <b>|&amp;</b> alias which is also supported by Bash) both redirect stdout and stderr to the same process.</p>
<dl> 
<dt>[2]</dt> 
<dd>A &quot;pager&quot; here is a program that takes output and &quot;paginates&quot; it. <b>less</b> doesn't just do pages, it allows arbitrary scrolling (even back!).</dd>
</dl> <h2>COMBINING PIPES AND REDIRECTIONS</h2>
<p>It is possible to use multiple redirections and a pipe at the same time. In that case, they are read in this order:</p> <dl> 
<dt>1.</dt> 
<dd>First the pipe is set up.</dd> 
<dt>2.</dt> 
<dd>Then the redirections are evaluated from left-to-right.</dd>
</dl><p>This is important when any redirections reference other file descriptors with the <b>&amp;N</b> syntax. When you say <b>&gt;&amp;2</b>, that will redirect stdout to where stderr is pointing to <i>at that time</i>.</p>
<p>Consider this helper function:</p> 
<pre># Make a function that prints something to stdout and stderr
function print
    echo out
    echo err &gt;&amp;2
end
</pre>
<p>Now let's see a few cases:</p> 
<pre># Redirect both stderr and stdout to less
print 2&gt;&amp;1 | less
# or
print &amp;| less
# Show the &quot;out&quot; on stderr, silence the &quot;err&quot;
print &gt;&amp;2 2&gt;/dev/null
# Silence both
print &gt;/dev/null 2&gt;&amp;1
</pre>
<h2>JOB CONTROL</h2>
<p>When you start a job in fish, fish itself will pause, and give control of the terminal to the program it just started. Sometimes, you want to continue using the commandline, and have the job run in the background. To create a background job, append an <b>&amp;</b> (ampersand) to your command. This will tell fish to run the job in the background. Background jobs are very useful when running programs that have a graphical user interface.</p>
<p>Example:</p> 
<pre>emacs &amp;
</pre>
<p>will start the emacs text editor in the background. fg can be used to bring it into the foreground again when needed.</p>
<p>Most programs allow you to suspend the program's execution and return control to fish by pressing <b>ctrl</b>-<b>z</b> (also referred to as <b>^Z</b>). Once back at the fish commandline, you can start other programs and do anything you want. If you then want you can go back to the suspended command by using the fg (foreground) command.</p>
<p>If you instead want to put a suspended job into the background, use the bg command.</p>
<p>To get a listing of all currently started jobs, use the jobs command. These listed jobs can be removed with the disown command.</p>
<p>At the moment, functions cannot be started in the background. Functions that are stopped and then restarted in the background using the bg command will not execute correctly.</p>
<p>If the <b>&amp;</b> character is followed by a non-separating character, it is not interpreted as background operator. Separating characters are whitespace and the characters <b>;&lt;&gt;&amp;|</b>.</p> <h2>FUNCTIONS</h2>
<p>Functions are programs written in the fish syntax. They group together various commands and their arguments using a single name.</p>
<p>For example, here's a simple function to list directories:</p> 
<pre>function ll
    ls -l $argv
end
</pre>
<p>The first line tells fish to define a function by the name of <b>ll</b>, so it can be used by writing <b>ll</b> on the commandline. The second line tells fish that the command <b>ls -l $argv</b> should be called when <b>ll</b> is invoked. $argv is a list variable, which always contains all arguments sent to the function. In the example above, these are passed on to the <b>ls</b> command. The <b>end</b> on the third line ends the definition.</p>
<p>Calling this as <b>ll /tmp/</b> will end up running <b>ls -l /tmp/</b>, which will list the contents of /tmp.</p>
<p>This is a kind of function known as an alias.</p>
<p>fish's prompt is also defined in a function, called fish_prompt. It is run when the prompt is about to be displayed and its output forms the prompt:</p> 
<pre>function fish_prompt
    # A simple prompt. Displays the current directory
    # (which fish stores in the $PWD variable)
    # and then a user symbol - a '►' for a normal user and a '#' for root.
    set -l user_char '►'
    if fish_is_root_user
        set user_char '#'
    end
    echo (set_color yellow)$PWD (set_color purple)$user_char
end
</pre>
<p>To edit a function, you can use funced, and to save a function funcsave. This will store it in a function file that fish will autoload when needed.</p>
<p>The functions builtin can show a function's current definition (and type will also do if given a function).</p>
<p>For more information on functions, see the documentation for the function builtin.</p> <h3>Defining aliases</h3>
<p>One of the most common uses for functions is to slightly alter the behavior of an already existing command. For example, one might want to redefine the <b>ls</b> command to display colors. The switch for turning on colors on GNU systems is <b>--color=auto</b>. An alias around <b>ls</b> might look like this:</p> 
<pre>function ls
    command ls --color=auto $argv
end
</pre>
<p>There are a few important things that need to be noted about aliases:</p> <ul> <li>Always take care to add the $argv variable to the list of parameters to the wrapped command. This makes sure that if the user specifies any additional parameters to the function, they are passed on to the underlying command.</li> <li>If the alias has the same name as the aliased command, you need to prefix the call to the program with <b>command</b> to tell fish that the function should not call itself, but rather a command with the same name. If you forget to do so, the function would call itself until the end of time. Usually fish is smart enough to figure this out and will refrain from doing so (which is hopefully in your interest).</li>
</ul><p>To easily create a function of this form, you can use the alias command. Unlike other shells, this just makes functions - fish has no separate concept of an &quot;alias&quot;, we just use the word for a simple wrapping function like this. alias immediately creates a function. Consider using <b>alias --save</b> or funcsave to save the created function into an autoload file instead of recreating the alias each time.</p>
<p>For an alternative, try abbreviations. These are words that are expanded while you type, instead of being actual functions inside the shell.</p> <h3>Autoloading functions</h3>
<p>Functions can be defined on the commandline or in a configuration file, but they can also be automatically loaded. This has some advantages:</p> <ul> <li>An autoloaded function becomes available automatically to all running shells.</li> <li>If the function definition is changed, all running shells will automatically reload the altered version, after a while.</li> <li>Startup time and memory usage is improved, etc.</li>
</ul><p>When fish needs to load a function, it searches through any directories in the list variable <b>$fish_function_path</b> for a file with a name consisting of the name of the function plus the suffix <b>.fish</b> and loads the first it finds.</p>
<p>For example if you try to execute something called <b>banana</b>, fish will go through all directories in $fish_function_path looking for a file called <b>banana.fish</b> and load the first one it finds.</p>
<p>By default <b>$fish_function_path</b> contains the following:</p> <ul> <li>A directory for users to keep their own functions, usually <b>~/.config/fish/functions</b> (controlled by the <b>XDG_CONFIG_HOME</b> environment variable).</li> <li>A directory for functions for all users on the system, usually <b>/etc/fish/functions</b> (really <b>$__fish_sysconfdir/functions</b>).</li> <li>Directories for other software to put their own functions. These are in the directories under <b>$__fish_user_data_dir</b> (usually <b>~/.local/share/fish</b>, controlled by the <b>XDG_DATA_HOME</b> environment variable) and in the <b>XDG_DATA_DIRS</b> environment variable, in a subdirectory called <b>fish/vendor_functions.d</b>. The default value for <b>XDG_DATA_DIRS</b> is usually <b>/usr/share/fish/vendor_functions.d</b> and <b>/usr/local/share/fish/vendor_functions.d</b>.</li>
</ul><p>If you are unsure, your functions probably belong in <b>~/.config/fish/functions</b>.</p>
<p>As we've explained, autoload files are loaded <i>by name</i>, so, while you can put multiple functions into one file, the file will only be loaded automatically once you try to execute the one that shares the name.</p>
<p>Autoloading also won't work for event handlers, since fish cannot know that a function is supposed to be executed when an event occurs when it hasn't yet loaded the function. See the event handlers section for more information.</p>
<p>If a file of the right name doesn't define the function, fish will not read other autoload files, instead it will go on to try builtins and finally commands. This allows masking a function defined later in $fish_function_path, e.g. if your administrator has put something into /etc/fish/functions that you want to skip.</p>
<p>If you are developing another program and want to install fish functions for it, install them to the &quot;vendor&quot; functions directory. As this path varies from system to system, you can use <b>pkgconfig</b> to discover it with the output of <b>pkg-config --variable functionsdir fish</b>. Your installation system should support a custom path to override the pkgconfig path, as other distributors may need to alter it easily.</p> <h2>COMMENTS</h2>
<p>Anything after a <b>#</b> until the end of the line is a comment. That means it's purely for the reader's benefit, fish ignores it.</p>
<p>This is useful to explain what and why you are doing something:</p> 
<pre>function ls
    # The function is called ls,
    # so we have to explicitly call `command ls` to avoid calling ourselves.
    command ls --color=auto $argv
end
</pre>
<p>There are no multiline comments. If you want to make a comment span multiple lines, start each line with a <b>#</b>.</p>
<p>Comments can also appear after a line like so:</p> 
<pre>set -gx EDITOR emacs # I don't like vim.
</pre>
<h2>CONDITIONS</h2>
<p>fish has some builtins that let you execute commands only if a specific criterion is met: if, switch, and and or, and also the familiar &amp;&amp;/|| syntax.</p> <h3>The <b>if</b> statement</h3>
<p>The if statement runs a block of commands if the condition was true.</p>
<p>Like other shells, but unlike typical programming languages you might know, the condition here is a <i>command</i>. fish runs it, and if it returns a true exit status (that's 0), the if-block is run. For example:</p> 
<pre>if test -e /etc/os-release
    cat /etc/os-release
end
</pre>
<p>This uses the test command to see if the file /etc/os-release exists. If it does, it runs <b>cat</b>, which prints it on the screen.</p>
<p>Unlike other shells, the condition command ends after the first job, there is no <b>then</b> here. Combiners like <b>and</b> and <b>or</b> extend the condition.</p>
<p>A more complicated example with a command substitution:</p> 
<pre>if test &quot;$(uname)&quot; = Linux
    echo I like penguins
end
</pre>
<p>Because <b>test</b> can be used for many different tests, it is important to quote variables and command substitutions. If the <b>$(uname)</b> was not quoted, and <b>uname</b> printed nothing it would run <b>test = Linux</b>, which is an error.</p>
<p><b>if</b> can also take <b>else if</b> clauses with additional conditions and an else clause that is executed when everything else was false:</p> 
<pre>if test &quot;$number&quot; -gt 10
   echo Your number was greater than 10
else if test &quot;$number&quot; -gt 5
   echo Your number was greater than 5
else if test &quot;$number&quot; -gt 1
   echo Your number was greater than 1
else
   echo Your number was smaller or equal to 1
end
</pre>
<p>The not keyword can be used to invert the status:</p> 
<pre># Check if the file contains the string &quot;fish&quot; anywhere.
# This executes the `grep` command, which searches for a string,
# and if it finds it returns a status of 0.
# The `not` then turns 0 into 1 or anything else into 0.
# The `-q` switch stops it from printing any matches.
if not grep -q fish myanimals
    echo &quot;You don't have fish!&quot;
else
    echo &quot;You have fish!&quot;
end
</pre>
<p>Other things commonly used in if-conditions:</p> <ul> <li>contains - to see if a list contains a specific element (<b>if contains -- /usr/bin $PATH</b>)</li> <li>string - to e.g. match strings (<b>if string match -q -- '*-' $arg</b>)</li> <li>path - to check if paths of some criteria exist (<b>if path is -rf -- ~/.config/fish/config.fish</b>)</li> <li>type - to see if a command, function or builtin exists (<b>if type -q git</b>)</li>
</ul><h3>The <b>switch</b> statement</h3>
<p>The switch command is used to execute one of possibly many blocks of commands depending on the value of a string. It can take multiple case blocks that are executed when the string matches. They can take wildcards. For example:</p> 
<pre>switch (uname)
case Linux
    echo Hi Tux!
case Darwin
    echo Hi Hexley!
case DragonFly '*BSD'
    echo Hi Beastie! # this also works for FreeBSD and NetBSD
case '*'
    echo Hi, stranger!
end
</pre>
<p>Unlike other shells or programming languages, there is no fallthrough - the first matching <b>case</b> block is executed and then control jumps out of the <b>switch</b>.</p> <h3>Combiners (<b>and</b> / <b>or</b> / <b>&amp;&amp;</b> / <b>||</b>)</h3>
<p>For simple checks, you can use combiners. and or <b>&amp;&amp;</b> run the second command if the first succeeded, while or or <b>||</b> run it if the first failed. For example:</p> 
<pre># $XDG_CONFIG_HOME is a standard place to store configuration.
# If it's not set applications should use ~/.config.
set -q XDG_CONFIG_HOME; and set -l configdir $XDG_CONFIG_HOME
or set -l configdir ~/.config
</pre>
<p>Note that combiners are <i>lazy</i> - only the part that is necessary to determine the final status is run.</p>
<p>Compare:</p> 
<pre>if sleep 2; and false
    echo 'How did I get here? This should be impossible'
end
</pre>
<p>and:</p> 
<pre>if false; and sleep 2
    echo 'How did I get here? This should be impossible'
end
</pre>
<p>These do essentially the same thing, but the former takes 2 seconds longer because the <b>sleep</b> always needs to run.</p>
<p>Or you can have a case where it is necessary to stop early:</p> 
<pre>if command -sq foo; and foo
</pre>
<p>If this went on after seeing that the command &quot;foo&quot; doesn't exist, it would try to run <b>foo</b> and error because it wasn't found!</p>
<p>Combiners execute step-by-step, so it isn't recommended to build longer chains of them because they might do something you don't want. Consider:</p> 
<pre>test -e /etc/my.config
or echo &quot;OH NO WE NEED A CONFIG FILE&quot;
and return 1
</pre>
<p>This will execute <b>return 1</b> also if the <b>test</b> succeeded. This is because fish runs <b>test -e /etc/my.config</b>, sets $status to 0, then skips the <b>echo</b>, keeps $status at 0, and then executes the <b>return 1</b> because $status is still 0.</p>
<p>So if you have more complex conditions or want to run multiple things after something failed, consider using an if. Here that would be:</p> 
<pre>if not test -e /etc/my.config
    echo &quot;OH NO WE NEED A CONFIG FILE&quot;
    return 1
end
</pre>
<h2>LOOPS AND BLOCKS</h2>
<p>Like most programming language, fish also has the familiar while and for loops.</p>
<p><b>while</b> works like a repeated if:</p> 
<pre>while true
    echo Still running
    sleep 1
end
</pre>
<p>will print &quot;Still running&quot; once a second. You can abort it with ctrl-c.</p>
<p><b>for</b> loops work like in other shells, which is more like python's for-loops than e.g. C's:</p> 
<pre>for file in *
    echo file: $file
end
</pre>
<p>will print each file in the current directory. The part after the <b>in</b> is a list of arguments, so you can use any expansions there:</p> 
<pre>set moreanimals bird fox
for animal in {cat,}fish dog $moreanimals
   echo I like the $animal
end
</pre>
<p>If you need a list of numbers, you can use the <b>seq</b> command to create one:</p> 
<pre>for i in (seq 1 5)
    echo $i
end
</pre>
<p>break is available to break out of a loop, and continue to jump to the next iteration.</p>
<p>Input and output redirections (including pipes) can also be applied to loops:</p> 
<pre>while read -l line
    echo line: $line
end &lt; file
</pre>
<p>In addition there's a begin block that just groups commands together so you can redirect to a block or use a new variable scope without any repetition:</p> 
<pre>begin
   set -l foo bar # this variable will only be available in this block!
end
</pre>
<h2>PARAMETER EXPANSION</h2>
<p>When fish is given a commandline, it expands the parameters before sending them to the command. There are multiple different kinds of expansions:</p> <ul> <li>Wildcards, to create filenames from patterns - <b>*.jpg</b></li> <li>Variable expansion, to use the value of a variable - <b>$HOME</b></li> <li>Command substitution, to use the output of another command - <b>$(cat /path/to/file)</b></li> <li>Brace expansion, to write lists with common pre- or suffixes in a shorter way <b>{/usr,}/bin</b></li> <li>Tilde expansion, to turn the <b>~</b> at the beginning of paths into the path to the home directory <b>~/bin</b></li>
</ul><p>Parameter expansion is limited to 524288 items. There is a limit to how many arguments the operating system allows for any command, and 524288 is far above it. This is a measure to stop the shell from hanging doing useless computation.</p> <h3>Wildcards (&quot;Globbing&quot;)</h3>
<p>When a parameter includes an unquoted <b>*</b> star (or &quot;asterisk&quot;) or a <b>?</b> question mark, fish uses it as a wildcard to match files.</p> <ul> <li><b>*</b> matches any number of characters (including zero) in a file name, not including <b>/</b>.</li> <li><b>**</b> matches any number of characters (including zero), and also descends into subdirectories. If <b>**</b> is a segment by itself, that segment may match zero times, for compatibility with other shells.</li> <li><b>?</b> can match any single character except <b>/</b>. This is deprecated and can be disabled via the <b>qmark-noglob</b> feature flag, so <b>?</b> will be an ordinary character.</li>
</ul><p>Wildcard matches are sorted case insensitively. When sorting matches containing numbers, they are naturally sorted, so that the strings '1' '5' and '12' would be sorted like 1, 5, 12.</p>
<p>Hidden files (where the name begins with a dot) are not considered when wildcarding unless the wildcard string has a dot in that place.</p>
<p>Wildcards never expand to <b>.</b> (current directory) or <b>..</b> (parent directory).</p>
<p>Examples:</p> <ul> <li><b>a*</b> matches any files beginning with an 'a' in the current directory.</li> <li><b>**</b> matches any files and directories in the current directory and all of its subdirectories.</li> <li><b>~/.*</b> matches all hidden files (also known as &quot;dotfiles&quot;) and directories in your home directory.</li>
</ul><p>For most commands, if any wildcard fails to expand, the command is not executed, $status is set to nonzero, and a warning is printed. This behavior is like what bash does with <b>shopt -s failglob</b>. There are exceptions, namely set and path, overriding variables in overrides, count and for. Their globs will instead expand to zero arguments (so the command won't see them at all), like with <b>shopt -s nullglob</b> in bash.</p>
<p>Examples:</p> 
<pre># List the .foo files, or warns if there aren't any.
ls *.foo
# List the .foo files, if any.
set foos *.foo
if count $foos &gt;/dev/null
    ls $foos
end
</pre>
<p>Unlike bash (by default), fish will not pass on the literal glob character if no match was found, so for a command like <b>apt install</b> that does the matching itself, you need to add quotes:</p> 
<pre>apt install &quot;ncurses-*&quot;
</pre>
<h3>Variable expansion</h3>
<p>One of the most important expansions in fish is the &quot;variable expansion&quot;. This is the replacing of a dollar sign (<b>$</b>) followed by a variable name with the _value_ of that variable.</p>
<p>A simple example:</p> 
<pre>echo $HOME
</pre>
<p>which will replace <b>$HOME</b> with the home directory of the current user, and pass it to echo, which will then print it.</p>
<p>Some variables like <b>$HOME</b> are already set because fish sets them by default or because fish's parent process passed them to fish when it started it. You can define your own variables by setting them with set:</p> 
<pre>set my_directory /home/cooluser/mystuff
ls $my_directory
# shows the contents of /home/cooluser/mystuff
</pre>
<p>For more on how setting variables works, see Shell variables and the following sections.</p>
<p>Sometimes a variable has no value because it is undefined or empty, and it expands to nothing:</p> 
<pre>echo $nonexistentvariable
# Prints no output.
</pre>
<p>To separate a variable name from text you can encase the variable within double-quotes or braces:</p> 
<pre>set WORD cat
echo The plural of $WORD is &quot;$WORD&quot;s
# Prints &quot;The plural of cat is cats&quot; because $WORD is set to &quot;cat&quot;.
echo The plural of $WORD is {$WORD}s
# ditto
</pre>
<p>Without the quotes or braces, fish will try to expand a variable called <b>$WORDs</b>, which may not exist.</p>
<p>The latter syntax <b>{$WORD}</b> is a special case of brace expansion.</p>
<p>If $WORD here is undefined or an empty list, the &quot;s&quot; is not printed. However, it is printed if $WORD is the empty string (like after <b>set WORD &quot;&quot;</b>).</p>
<p>For more on shell variables, read the Shell variables section.</p> <h3>Quoting variables</h3>
<p>Variable expansion also happens in double quoted strings. Inside double quotes (<b>&quot;these&quot;</b>), variables will always expand to exactly one argument. If they are empty or undefined, it will result in an empty string. If they have one element, they'll expand to that element. If they have more than that, the elements will be joined with spaces, unless the variable is a path variable - in that case it will use a colon (<b>:</b>) instead [3].</p>
<p>fish variables are all lists, and they are split into elements when they are <i>set</i> - that means it is important to decide whether to use quotes or not with set:</p> 
<pre>set foo 1 2 3 # a variable with three elements
rm $foo # runs the equivalent of `rm 1 2 3` - trying to delete three files: 1, 2 and 3.
rm &quot;$foo&quot; # runs `rm '1 2 3'` - trying to delete one file called '1 2 3'
set foo # an empty variable
rm $foo # runs `rm` without arguments
rm &quot;$foo&quot; # runs the equivalent of `rm ''`
set foo &quot;1 2 3&quot;
rm $foo # runs the equivalent of `rm '1 2 3'` - trying to delete one file
rm &quot;$foo&quot; # same thing
</pre>
<p>This is unlike other shells, which do what is known as &quot;Word Splitting&quot;, where they split the variable when it is <i>used</i> in an expansion. E.g. in bash:</p> 
<pre>foo=&quot;1 2 3&quot;
rm $foo # runs the equivalent of `rm 1 2 3`
rm &quot;$foo&quot; # runs the equivalent of `rm '1 2 3'`
</pre>
<p>This is the cause of very common problems with filenames with spaces in bash scripts.</p>
<p>In fish, unquoted variables will expand to as many arguments as they have elements. That means an empty list will expand to nothing, a variable with one element will expand to that element, and a variable with multiple elements will expand to each of those elements separately.</p>
<p>If a variable expands to nothing, it will cancel out any other strings attached to it. See the Combining Lists section for more information.</p>
<p>Most of the time, not quoting a variable is correct. The exception is when you need to ensure that the variable is passed as one element, even if it might be unset or have multiple elements. This happens often with test:</p> 
<pre>set -l foo one two three
test -n $foo
# prints an error that it got too many arguments, because it was executed like
test -n one two three
test -n &quot;$foo&quot;
# works, because it was executed like
test -n &quot;one two three&quot;
</pre>
<dl> 
<dt>[3]</dt> 
<dd>Unlike bash or zsh, which will join with the first character of $IFS (which usually is space).</dd>
</dl> <h3>Dereferencing variables</h3>
<p>The <b>$</b> symbol can also be used multiple times, as a kind of &quot;dereference&quot; operator (the <b>*</b> in C or C++), like in the following code:</p> 
<pre>set foo a b c
set a 10; set b 20; set c 30
for i in (seq (count $$foo))
    echo $$foo[$i]
end
# Output is:
# 10
# 20
# 30
</pre>
<p><b>$$foo[$i]</b> is &quot;the value of the variable named by <b>$foo[$i]</b>&quot;.</p>
<p>This can also be used to give a variable name to a function:</p> 
<pre>function print_var
    for arg in $argv
        echo Variable $arg is $$arg
    end
end
set -g foo 1 2 3
set -g bar a b c
print_var foo bar
# prints &quot;Variable foo is 1 2 3&quot; and &quot;Variable bar is a b c&quot;
</pre>
<p>Of course the variable will have to be accessible from the function, so it needs to be global/universal or exported. It also can't clash with a variable name used inside the function. So if we had made $foo there a local variable, or if we had named it &quot;arg&quot; instead, it would not have worked.</p>
<p>When using this feature together with slices, the slices will be used from the inside out. <b>$$foo[5]</b> will use the fifth element of <b>$foo</b> as a variable name, instead of giving the fifth element of all the variables $foo refers to. That would instead be expressed as <b>$$foo[1..-1][5]</b> (take all elements of <b>$foo</b>, use them as variable names, then give the fifth element of those).</p>
<p>Some more examples:</p> 
<pre>set listone 1 2 3
set listtwo 4 5 6
set var listone listtwo
echo $$var
# Output is 1 2 3 4 5 6
echo $$var[1]
# Output is 1 2 3
echo $$var[2][3]
# $var[2] is listtwo, third element of that is 6, output is 6
echo $$var[..][2]
# The second element of every variable, so output is 2 5
</pre>
<h3>Variables as command</h3>
<p>Like other shells, you can run the value of a variable as a command.</p> 
<pre>&gt; set -g EDITOR emacs
&gt; $EDITOR foo # opens emacs, possibly the GUI version
</pre>
<p>If you want to give the command an argument inside the variable it needs to be a separate element:</p> 
<pre>&gt; set EDITOR emacs -nw
&gt; $EDITOR foo # opens emacs in the terminal even if the GUI is installed
&gt; set EDITOR &quot;emacs -nw&quot;
&gt; $EDITOR foo # tries to find a command called &quot;emacs -nw&quot;
</pre>
<p>Also like other shells, this only works with commands, builtins and functions - it will not work with keywords because they have syntactical importance.</p>
<p>For instance <b>set if $if</b> won't allow you to make an if-block, and <b>set cmd command</b> won't allow you to use the command decorator, but only uses like <b>$cmd -q foo</b>.</p> <h3>Command substitution</h3>
<p>A <b>command substitution</b> is an expansion that uses the <i>output</i> of a command as the arguments to another. For example:</p> 
<pre>echo $(pwd)
</pre>
<p>This executes the pwd command, takes its output (more specifically what it wrote to the standard output &quot;stdout&quot; stream) and uses it as arguments to echo. So the inner command (the <b>pwd</b>) is run first and has to complete before the outer command can even be started.</p>
<p>If the inner command prints multiple lines, fish will use each separate line as a separate argument to the outer command. Unlike other shells, the value of <b>$IFS</b> is not used [4], fish splits on newlines.</p>
<p>Command substitutions can also be double-quoted:</p> 
<pre>echo &quot;$(pwd)&quot;
</pre>
<p>When using double quotes, the command output is not split up by lines, but trailing empty lines are still removed.</p>
<p>If the output is piped to string split or string split0 as the last step, those splits are used as they appear instead of splitting lines.</p>
<p>fish also allows spelling command substitutions without the dollar, like <b>echo (pwd)</b>. This variant will not be expanded in double-quotes (<b>echo &quot;(pwd)&quot;</b> will print <b>(pwd)</b>).</p>
<p>The exit status of the last run command substitution is available in the status variable if the substitution happens in the context of a set command (so <b>if set -l (something)</b> checks if <b>something</b> returned true).</p>
<p>To use only some lines of the output, refer to slices.</p>
<p>Examples:</p> 
<pre># Outputs 'image.png'.
echo (basename image.jpg .jpg).png
# Convert all JPEG files in the current directory to the
# PNG format using the 'convert' program.
for i in *.jpg; convert $i (basename $i .jpg).png; end
# Set the ``data`` variable to the contents of 'data.txt'
# without splitting it into a list.
set data &quot;$(cat data.txt)&quot;
# Set ``$data`` to the contents of data, splitting on NUL-bytes.
set data (cat data | string split0)
</pre>
<p>Sometimes you want to pass the output of a command to another command that only accepts files. If it's just one file, you can usually pass it via a pipe, like:</p> 
<pre>grep fish myanimallist1 | wc -l
</pre>
<p>but if you need multiple or the command doesn't read from standard input, &quot;process substitution&quot; is useful. Other shells allow this via <b>foo &lt;(bar) &lt;(baz)</b>, and fish uses the psub command:</p> 
<pre># Compare only the lines containing &quot;fish&quot; in two files:
diff -u (grep fish myanimallist1 | psub) (grep fish myanimallist2 | psub)
</pre>
<p>This creates a temporary file, stores the output of the command in that file and prints the filename, so it is given to the outer command.</p>
<p>fish has a default limit of 1 GiB on the data it will read in a command substitution. If that limit is reached the command (all of it, not just the command substitution - the outer command won't be executed at all) fails and <b>$status</b> is set to 122. This is so command substitutions can't cause the system to go out of memory, because typically your operating system has a much lower limit, so reading more than that would be useless and harmful. This limit can be adjusted with the <b>fish_read_limit</b> variable (<i>0</i> meaning no limit). This limit also affects the read command.</p>
<dl> 
<dt>[4]</dt> 
<dd>One exception: Setting <b>$IFS</b> to empty will disable line splitting. This is deprecated, use string split instead.</dd>
</dl> <h3>Brace expansion</h3>
<p>Curly braces can be used to write comma-separated lists. They will be expanded with each element becoming a new parameter, with the surrounding string attached. This is useful to save on typing, and to separate a variable name from surrounding text.</p>
<p>Examples:</p> 
<pre>&gt; echo input.{c,h,txt}
input.c input.h input.txt
# Move all files with the suffix '.c' or '.h' to the subdirectory src.
&gt; mv *.{c,h} src/
# Make a copy of `file` at `file.bak`.
&gt; cp file{,.bak}
&gt; set -l dogs hot cool cute &quot;good &quot;
&gt; echo {$dogs}dog
hotdog cooldog cutedog good dog
</pre>
<p>If there is no &quot;,&quot; or variable expansion between the curly braces, they will not be expanded:</p> 
<pre># This {} isn't special
&gt; echo foo-{}
foo-{}
# This passes &quot;HEAD@{2}&quot; to git
&gt; git reset --hard HEAD@{2}
&gt; echo {{a,b}}
{a} {b} # because the inner brace pair is expanded, but the outer isn't.
</pre>
<p>If after expansion there is nothing between the braces, the argument will be removed (see the Combining Lists section):</p> 
<pre>&gt; echo foo-{$undefinedvar}
# Output is an empty line, like a bare `echo`.
</pre>
<p>If there is nothing between a brace and a comma or two commas, it's interpreted as an empty element:</p> 
<pre>&gt; echo {,,/usr}/bin
/bin /bin /usr/bin
</pre>
<p>To use a &quot;,&quot; as an element, quote or escape it.</p>
<p>The very first character of a command token is never interpreted as expanding brace, because it's the beginning of a compound statement:</p> 
<pre>&gt; {echo hello, &amp;&amp; echo world}
hello,
world
</pre>
<h3>Combining lists</h3>
<p>fish expands lists like brace expansions:</p> 
<pre>&gt;_ set -l foo x y z
&gt;_ echo 1$foo
# Any element of $foo is combined with the &quot;1&quot;:
1x 1y 1z
&gt;_ echo {good,bad}&quot; apples&quot;
# Any element of the {} is combined with the &quot; apples&quot;:
good apples bad apples
# Or we can mix the two:
&gt;_ echo {good,bad}&quot; &quot;$foo
good x bad x good y bad y good z bad z
</pre>
<p>Any string attached to a list will be concatenated to each element.</p>
<p>Two lists will be expanded in all combinations - every element of the first with every element of the second:</p> 
<pre>&gt;_ set -l a x y z; set -l b 1 2 3
&gt;_ echo $a$b # same as {x,y,z}{1,2,3}
x1 y1 z1 x2 y2 z2 x3 y3 z3
</pre>
<p>A result of this is that, if a list has no elements, this combines the string with no elements, which means the entire token is removed!</p> 
<pre>&gt;_ set -l c # &lt;- this list is empty!
&gt;_ echo {$c}word
# Output is an empty line - the &quot;word&quot; part is gone
</pre>
<p>This can be quite useful. For example, if you want to go through all the files in all the directories in <b>PATH</b>, use</p> 
<pre>for file in $PATH/*
</pre>
<p>Because <b>PATH</b> is a list, this expands to all the files in all the directories in it. And if there are no directories in <b>PATH</b>, the right answer here is to expand to no files.</p>
<p>Sometimes this may be unwanted, especially that tokens can disappear after expansion. In those cases, you should double-quote variables - <b>echo &quot;$c&quot;word</b>.</p>
<p>This also happens after command substitution. To avoid tokens disappearing there, make the inner command return a trailing newline, or double-quote it:</p> 
<pre>&gt;_ set b 1 2 3
&gt;_ echo (echo x)$b
x1 x2 x3
&gt;_ echo (printf '%s' '')banana
# the printf prints nothing, so this is nothing times &quot;banana&quot;,
# which is nothing.
&gt;_ echo (printf '%s\n' '')banana
# the printf prints a newline,
# so the command substitution expands to an empty string,
# so this is `''banana`
banana
&gt;_ echo &quot;$(printf '%s' '')&quot;banana
# quotes mean this is one argument, the banana stays
</pre>
<h3>Slices</h3>
<p>Sometimes it's necessary to access only some of the elements of a list (all fish variables are lists), or some of the lines a command substitution outputs. Both are possible in fish by writing a set of indices in brackets, like:</p> 
<pre># Make $var a list of four elements
set var one two three four
# Print the second:
echo $var[2]
# prints &quot;two&quot;
# or print the first three:
echo $var[1..3]
# prints &quot;one two three&quot;
</pre>
<p>In index brackets, fish understands ranges written like <b>a..b</b> ('a' and 'b' being indices). They are expanded into a sequence of indices from a to b (so <b>a a+1 a+2 ... b</b>), going up if b is larger and going down if a is larger. Negative indices can also be used - they are taken from the end of the list, so <b>-1</b> is the last element, and <b>-2</b> the one before it. If an index doesn't exist the range is clamped to the next possible index.</p>
<p>If a list has 5 elements the indices go from 1 to 5, so a range of <b>2..16</b> will only go from element 2 to element 5.</p>
<p>If the end is negative the range always goes up, so <b>2..-2</b> will go from element 2 to 4, and <b>2..-16</b> won't go anywhere because there is no way to go from the second element to one that doesn't exist, while going up. If the start is negative the range always goes down, so <b>-2..1</b> will go from element 4 to 1, and <b>-16..2</b> won't go anywhere because there is no way to go from an element that doesn't exist to the second element, while going down.</p>
<p>A missing starting index in a range defaults to 1. This is allowed if the range is the first index expression of the sequence. Similarly, a missing ending index, defaulting to -1 is allowed for the last index in the sequence.</p>
<p>Multiple ranges are also possible, separated with a space.</p>
<p>Some examples:</p> 
<pre>echo (seq 10)[1 2 3]
# Prints: 1 2 3
# Limit the command substitution output
echo (seq 10)[2..5]
# Uses elements from 2 to 5
# Output is: 2 3 4 5
echo (seq 10)[7..]
# Prints: 7 8 9 10
# Use overlapping ranges:
echo (seq 10)[2..5 1..3]
# Takes elements from 2 to 5 and then elements from 1 to 3
# Output is: 2 3 4 5 1 2 3
# Reverse output
echo (seq 10)[-1..1]
# Uses elements from the last output line to
# the first one in reverse direction
# Output is: 10 9 8 7 6 5 4 3 2 1
# The command substitution has only one line,
# so these will result in empty output:
echo (echo one)[2..-1]
echo (echo one)[-3..1]
</pre>
<p>The same works when setting or expanding variables:</p> 
<pre># Reverse path variable
set PATH $PATH[-1..1]
# or
set PATH[-1..1] $PATH
# Use only n last items of the PATH
set n -3
echo $PATH[$n..-1]
</pre>
<p>Variables can be used as indices for expansion of variables, like so:</p> 
<pre>set index 2
set letters a b c d
echo $letters[$index] # returns 'b'
</pre>
<p>However using variables as indices for command substitution is currently not supported, so:</p> 
<pre>echo (seq 5)[$index] # This won't work
set sequence (seq 5) # It needs to be written on two lines like this.
echo $sequence[$index] # returns '2'
</pre>
<p>When using indirect variable expansion with multiple <b>$</b> (<b>$$name</b>), you have to give all indices up to the variable you want to slice:</p> 
<pre>&gt; set -l list 1 2 3 4 5
&gt; set -l name list
&gt; echo $$name[1]
1 2 3 4 5
&gt; echo $$name[1..-1][1..3] # or $$name[1][1..3], since $name only has one element.
1 2 3
</pre>
<h3>Home directory expansion</h3>
<p>The <b>~</b> (tilde) character at the beginning of a parameter, followed by a username, is expanded into the home directory of the specified user. A lone <b>~</b>, or a <b>~</b> followed by a slash, is expanded into the home directory of the process owner:</p> 
<pre>ls ~/Music # lists my music directory
echo ~root # prints root's home directory, probably &quot;/root&quot;
</pre>
<h3>Combining different expansions</h3>
<p>All of the above expansions can be combined. If several expansions result in more than one parameter, all possible combinations are created.</p>
<p>When combining multiple parameter expansions, expansions are performed in the following order:</p> <ul> <li>Command substitutions</li> <li>Variable expansions</li> <li>Bracket expansion</li> <li>Wildcard expansion</li>
</ul><p>Expansions are performed from right to left, nested bracket expansions and command substitutions are performed from the inside and out.</p>
<p>Example:</p>
<p>If the current directory contains the files 'foo' and 'bar', the command <b>echo a(ls){1,2,3}</b> will output <b>abar1 abar2 abar3 afoo1 afoo2 afoo3</b>.</p> <h2>TABLE OF OPERATORS</h2>
<p>Putting it together, here is a quick reference to fish's operators, all of the special symbols it uses:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Symbol</td> <td style="border-right-style: solid;">Meaning</td> <td>Example</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$</b></td> <td style="border-right-style: solid;">Variable expansion</td> <td><b>echo $foo</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>$()</b> and <b>()</b></td> <td style="border-right-style: solid;">Command substitution</td> <td><b>cat (grep foo bar)</b> or <b>cat $(grep foo bar)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;</b> and <b>&gt;</b></td> <td style="border-right-style: solid;">Redirection, like <b>command &gt; file</b></td> <td><b>git shortlog -nse . &gt; authors</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>|</b></td> <td style="border-right-style: solid;">Pipe, connect two or more commands</td> <td><b>foo | grep bar | grep baz</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>;</b></td> <td style="border-right-style: solid;">End of the command, instead of a newline</td> <td><b>command1; command2</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&amp;</b></td> <td style="border-right-style: solid;">Backgrounding</td> <td><b>sleep 5m &amp;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>{}</b></td> <td style="border-right-style: solid;">Brace expansion</td> <td><b>ls {/usr,}/bin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&amp;&amp;</b> and <b>||</b></td> <td style="border-right-style: solid;">Combiners</td> <td><b>mkdir foo &amp;&amp; cd foo</b> or <b>rm foo || exit</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>*</b> and <b>**</b></td> <td style="border-right-style: solid;">Wildcards</td> <td><b>cat *.fish</b> or <b>count **.jpg</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>\\</b></td> <td style="border-right-style: solid;">Escaping</td> <td><b>echo foo\nbar</b> or <b>echo \$foo</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>''</b> and <b>&quot;&quot;</b></td> <td style="border-right-style: solid;">Quoting</td> <td><b>rm &quot;file with spaces&quot;</b> or <b>echo '$foo'</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>~</b></td> <td style="border-right-style: solid;">Home directory expansion</td> <td><b>ls ~/</b> or <b>ls ~root/</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>#</b></td> <td style="border-right-style: solid;">Comments</td> <td><b>echo Hello # this isn't printed</b></td> </tr>
</table> <h2>SHELL VARIABLES</h2>
<p>Variables are a way to save data and pass it around. They can be used just by the shell, or they can be &quot;exported&quot;, so that a copy of the variable is available to any external command the shell starts. An exported variable is referred to as an &quot;environment variable&quot;.</p>
<p>To set a variable value, use the set command. A variable name can not be empty and can contain only letters, digits, and underscores. It may begin and end with any of those characters.</p>
<p>Example:</p>
<p>To set the variable <b>smurf_color</b> to the value <b>blue</b>, use the command <b>set smurf_color blue</b>.</p>
<p>After a variable has been set, you can use the value of a variable in the shell through variable expansion.</p>
<p>Example:</p> 
<pre>set smurf_color blue
echo Smurfs are usually $smurf_color
set pants_color red
echo Papa smurf, who is $smurf_color, wears $pants_color pants
</pre>
<p>So you set a variable with <b>set</b>, and use it with a <b>$</b> and the name.</p> <h3>Variable Scope</h3>
<p>All variables in fish have a scope. For example they can be global or local to a function or block:</p> 
<pre># This variable is global, we can use it everywhere.
set --global name Patrick
# This variable is local, it will not be visible in a function we call from here.
set --local place &quot;at the Krusty Krab&quot;
function local
    # This can find $name, but not $place
    echo Hello this is $name $place
    # This variable is local, it will not be available
    # outside of this function
    set --local instrument mayonnaise
    echo My favorite instrument is $instrument
    # This creates a local $name, and won't touch the global one
    set --local name Spongebob
    echo My best friend is $name
end
local
# Will print:
# Hello this is Patrick
# My favorite instrument is mayonnaise
# My best friend is Spongebob
echo $name, I am $place and my instrument is $instrument
# Will print:
# Patrick, I am at the Krusty Krab and my instrument is
</pre>
<p>There are four kinds of variable scopes in fish: universal, global, function and local variables.</p> <ul> <li>Universal variables are shared between all fish sessions a user is running on one computer. They are stored on disk and persist even after reboot.</li> <li>Global variables are specific to the current fish session. They can be erased by explicitly requesting <b>set -e</b>.</li> <li>Function variables are specific to the currently executing function. They are erased (&quot;go out of scope&quot;) when the current function ends. Outside of a function, they don't go out of scope.</li> <li>Local variables are specific to the current block of commands, and automatically erased when a specific block goes out of scope. A block of commands is a series of commands that begins with one of the commands <b>for</b>, <b>while</b> , <b>if</b>, <b>function</b>, <b>begin</b> or <b>switch</b>, and ends with the command <b>end</b>. Outside of a block, this is the same as the function scope.</li>
</ul><p>Variables can be explicitly set to be universal with the <b>-U</b> or <b>--universal</b> switch, global with <b>-g</b> or <b>--global</b>, function-scoped with <b>-f</b> or <b>--function</b> and local to the current block with <b>-l</b> or <b>--local</b>. The scoping rules when creating or updating a variable are:</p> <ul> <li>When a scope is explicitly given, it will be used. If a variable of the same name exists in a different scope, that variable will not be changed.</li> <li>When no scope is given, but a variable of that name exists, the variable of the smallest scope will be modified. The scope will not be changed.</li> <li>When no scope is given and no variable of that name exists, the variable is created in function scope if inside a function, or global scope if no function is executing.</li>
</ul><p>There can be many variables with the same name, but different scopes. When you use a variable, the smallest scoped variable of that name will be used. If a local variable exists, it will be used instead of the global or universal variable of the same name.</p>
<p>Example:</p>
<p>There are a few possible uses for different scopes.</p>
<p>Typically inside functions you should use local scope:</p> 
<pre>function something
    set -l file /path/to/my/file
    if not test -e &quot;$file&quot;
        set file /path/to/my/otherfile
    end
end
# or
function something
    if test -e /path/to/my/file
        set -f file /path/to/my/file
    else
        set -f file /path/to/my/otherfile
    end
end
</pre>
<p>If you want to set something in config.fish, or set something in a function and have it available for the rest of the session, global scope is a good choice:</p> 
<pre># Don't shorten the working directory in the prompt
set -g fish_prompt_pwd_dir_length 0
# Set my preferred cursor style:
function setcursors
   set -g fish_cursor_default block
   set -g fish_cursor_insert line
   set -g fish_cursor_visual underscore
end
# Set my language
set -gx LANG de_DE.UTF-8
</pre>
<p>Here is an example of local vs function-scoped variables:</p> 
<pre>function test-scopes
    begin
        # This is a nice local scope where all variables will die
        set -l pirate 'There be treasure in them thar hills'
        set -f captain Space, the final frontier
        # If no variable of that name was defined, it is function-local.
        set gnu &quot;In the beginning there was nothing, which exploded&quot;
    end
    # This will not output anything, since the pirate was local
    echo $pirate
    # This will output the good Captain's speech
    # since $captain had function-scope.
    echo $captain
    # This will output Sir Terry's wisdom.
    echo $gnu
end
</pre>
<p>When a function calls another, local variables aren't visible:</p> 
<pre>function shiver
    set phrase 'Shiver me timbers'
end
function avast
    set --local phrase 'Avast, mateys'
    # Calling the shiver function here can not
    # change any variables in the local scope
    # so phrase remains as we set it here.
    shiver
    echo $phrase
end
avast
# Outputs &quot;Avast, mateys&quot;
</pre>
<p>When in doubt, use function-scoped variables. When you need to make a variable accessible everywhere, make it global. When you need to persistently store configuration, make it universal. When you want to use a variable only in a short block, make it local.</p> <h3>Overriding variables for a single command</h3>
<p>If you want to override a variable for a single command, you can use &quot;var=val&quot; statements before the command:</p> 
<pre># Call git status on another directory
# (can also be done via `git -C somerepo status`)
GIT_DIR=somerepo git status
</pre>
<p>Unlike other shells, fish will first set the variable and then perform other expansions on the line, so:</p> 
<pre>set foo banana
foo=gagaga echo $foo
# prints gagaga, while in other shells it might print &quot;banana&quot;
</pre>
<p>Multiple elements can be given in a brace expansion:</p> 
<pre># Call bash with a reasonable default path.
PATH={/usr,}/{s,}bin bash
</pre>
<p>Or with a glob:</p> 
<pre># Run vlc on all mp3 files in the current directory
# If no file exists it will still be run with no arguments
mp3s=*.mp3 vlc $mp3s
</pre>
<p>Unlike other shells, this does <i>not</i> inhibit any lookup (aliases or similar). Calling a command after setting a variable override will result in the exact same command being run.</p>
<p>This syntax is supported since fish 3.1.</p> <h3>Universal Variables</h3>
<p>Universal variables are variables that are shared between all the user's fish sessions on the computer. All changes to universal variables are persistent and instantly propagated across fish sessions.</p>
<p>Universal variables are stored in the file <b>.config/fish/fish_variables</b>. Do not edit this file directly, as your edits may be overwritten. Edit the variables through fish scripts or by using fish interactively instead.</p>
<p>Do not append to universal variables in config.fish, because these variables will then get longer with each new shell instance. Instead, set them once at the command line.</p> <h3>Exporting variables</h3>
<p>Variables in fish can be exported, so they will be inherited by any commands started by fish. In particular, this is necessary for variables used to configure external commands like <b>PAGER</b> or <b>GOPATH</b>, but also for variables that contain general system settings like <b>PATH</b> or <b>LANGUAGE</b>. If an external command needs to know a variable, it needs to be exported. Exported variables are also often called &quot;environment variables&quot;.</p>
<p>This also applies to fish - when it starts up, it receives environment variables from its parent (usually the terminal). These typically include system configuration like <b>PATH</b> and locale variables.</p>
<p>Variables can be explicitly set to be exported with the <b>-x</b> or <b>--export</b> switch, or not exported with the <b>-u</b> or <b>--unexport</b> switch. The exporting rules when setting a variable are similar to the scoping rules for variables - when an option is passed it is respected, otherwise the variable's existing state is used. If no option is passed and the variable didn't exist yet it is not exported.</p>
<p>As a naming convention, exported variables are in uppercase and unexported variables are in lowercase.</p>
<p>For example:</p> 
<pre>set -gx ANDROID_HOME ~/.android # /opt/android-sdk
set -gx CDPATH . ~ (test -e ~/Videos; and echo ~/Videos)
set -gx EDITOR emacs -nw
set -gx GOPATH ~/dev/go
set -gx GTK2_RC_FILES &quot;$XDG_CONFIG_HOME/gtk-2.0/gtkrc&quot;
set -gx LESSHISTFILE &quot;-&quot;
</pre>
<p>Note: Exporting is not a scope, but an additional state. It typically makes sense to make exported variables global as well, but local-exported variables can be useful if you need something more specific than Overrides. They are <i>copied</i> to functions so the function can't alter them outside, and still available to commands. Global variables are accessible to functions whether they are exported or not.</p> <h3>Lists</h3>
<p>fish can store a list (or an &quot;array&quot; if you wish) of multiple strings inside of a variable:</p> 
<pre>&gt; set mylist first second third
&gt; printf '%s\n' $mylist # prints each element on its own line
first
second
third
</pre>
<p>To access one element of a list, use the index of the element inside of square brackets, like this:</p> 
<pre>echo $PATH[3]
</pre>
<p>List indices start at 1 in fish, not 0 like in other languages. This is because it requires less subtracting of 1 and many common Unix tools like <b>seq</b> work better with it (<b>seq 5</b> prints 1 to 5, not 0 to 5). An invalid index is silently ignored resulting in no value (not even an empty string, no argument at all).</p>
<p>If you don't use any brackets, all the elements of the list will be passed to the command as separate items. This means you can iterate over a list with <b>for</b>:</p> 
<pre>for i in $PATH
    echo $i is in the path
end
</pre>
<p>This goes over every directory in <b>PATH</b> separately and prints a line saying it is in the path.</p>
<p>To create a variable <b>smurf</b>, containing the items <b>blue</b> and <b>small</b>, write:</p> 
<pre>set smurf blue small
</pre>
<p>It is also possible to set or erase individual elements of a list:</p> 
<pre># Set smurf to be a list with the elements 'blue' and 'small'
set smurf blue small
# Change the second element of smurf to 'evil'
set smurf[2] evil
# Erase the first element
set -e smurf[1]
# Output 'evil'
echo $smurf
</pre>
<p>If you specify a negative index when expanding or assigning to a list variable, the index will be taken from the <i>end</i> of the list. For example, the index -1 is the last element of the list:</p> 
<pre>&gt; set fruit apple orange banana
&gt; echo $fruit[-1]
banana
&gt; echo $fruit[-2..-1]
orange
banana
&gt; echo $fruit[-1..1] # reverses the list
banana
orange
apple
</pre>
<p>As you see, you can use a range of indices, see slices for details.</p>
<p>All lists are one-dimensional and can't contain other lists, although it is possible to fake nested lists using dereferencing - see variable expansion.</p>
<p>When a list is exported as an environment variable, it is either space or colon delimited, depending on whether it is a path variable:</p> 
<pre>&gt; set -x smurf blue small
&gt; set -x smurf_PATH forest mushroom
&gt; env | grep smurf
smurf=blue small
smurf_PATH=forest:mushroom
</pre>
<p>fish automatically creates lists from all environment variables whose name ends in <b>PATH</b> (like <b>PATH</b>, <b>CDPATH</b> or <b>MANPATH</b>), by splitting them on colons. Other variables are not automatically split.</p>
<p>Lists can be inspected with the count or the contains commands:</p> 
<pre>&gt; count $smurf
2
&gt; contains blue $smurf
# blue was found, so it exits with status 0
# (without printing anything)
&gt; echo $status
0
&gt; contains -i blue $smurf
1
</pre>
<p>A nice thing about lists is that they are passed to commands one element as one argument, so once you've set your list, you can pass it:</p> 
<pre>set -l grep_args -r &quot;my string&quot;
grep $grep_args . # will run the same as `grep -r &quot;my string&quot;` .
</pre>
<p>Unlike other shells, fish does not do &quot;word splitting&quot; - elements in a list stay as they are, even if they contain spaces or tabs.</p> <h3>Argument Handling</h3>
<p>An important list is <b>$argv</b>, which contains the arguments to a function or script. For example:</p> 
<pre>function myfunction
    echo $argv[1]
    echo $argv[3]
end
</pre>
<p>This function takes whatever arguments it gets and prints the first and third:</p> 
<pre>&gt; myfunction first second third
first
third
&gt; myfunction apple cucumber banana
apple
banana
</pre>
<p>That covers the positional arguments, but commandline tools often get various options and flags, and $argv would contain them intermingled with the positional arguments. Typical unix argument handling allows short options (<b>-h</b>, also grouped like in <b>ls -lah</b>), long options (<b>--help</b>) and allows those options to take arguments (<b>--color=auto</b> or <b>--position anywhere</b> or <b>complete -C&quot;git &quot;</b>) as well as a <b>--</b> separator to signal the end of options. Handling all of these manually is tricky and error-prone.</p>
<p>A more robust approach to option handling is argparse, which checks the defined options and puts them into various variables, leaving only the positional arguments in $argv. Here's a simple example:</p> 
<pre>function mybetterfunction
    # We tell argparse about -h/--help and -s/--second
    # - these are short and long forms of the same option.
    # The &quot;--&quot; here is mandatory,
    # it tells it from where to read the arguments.
    argparse h/help s/second -- $argv
    # exit if argparse failed because
    # it found an option it didn't recognize
    # - it will print an error
    or return
    # If -h or --help is given, we print a little help text and return
    if set -ql _flag_help
        echo &quot;mybetterfunction [-h|--help] [-s|--second] [ARGUMENT ...]&quot;
        return 0
    end
    # If -s or --second is given, we print the second argument,
    # not the first and third.
    # (this is also available as _flag_s because of the short version)
    if set -ql _flag_second
        echo $argv[2]
    else
        echo $argv[1]
        echo $argv[3]
    end
end
</pre>
<p>The options will be <i>removed</i> from $argv, so $argv[2] is the second <i>positional</i> argument now:</p> 
<pre>&gt; mybetterfunction first -s second third
second
</pre>
<p>For more information on argparse, like how to handle option arguments, see the argparse documentation.</p> <h3>PATH variables</h3>
<p>Path variables are a special kind of variable used to support colon-delimited path lists including <b>PATH</b>, <b>CDPATH</b>, <b>MANPATH</b>, <b>PYTHONPATH</b>, <b>LANGUAGE</b> (for localization) etc. All variables that end in &quot;PATH&quot; (case-sensitive) become PATH variables by default.</p>
<p>PATH variables act as normal lists, except they are implicitly joined and split on colons.</p> 
<pre>set MYPATH 1 2 3
echo &quot;$MYPATH&quot;
# 1:2:3
set MYPATH &quot;$MYPATH:4:5&quot;
echo $MYPATH
# 1 2 3 4 5
echo &quot;$MYPATH&quot;
# 1:2:3:4:5
</pre>
<p>Path variables will also be exported in the colon form, so <b>set -x MYPATH 1 2 3</b> will have external commands see it as <b>1:2:3</b>.</p> 
<pre>&gt; set -gx MYPATH /bin /usr/bin /sbin
&gt; env | grep MYPATH
MYPATH=/bin:/usr/bin:/sbin
</pre>
<p>This is for compatibility with other tools. Unix doesn't have variables with multiple elements, the closest thing it has are colon-lists like <b>PATH</b>. For obvious reasons this means no element can contain a <b>:</b>.</p>
<p>Variables can be marked or unmarked as PATH variables via the <b>--path</b> and <b>--unpath</b> options to <b>set</b>.</p> <h3>Special variables</h3>
<p>You can change the settings of fish by changing the values of certain variables.</p> <dl> 
<dt><b>PATH</b></dt> 
<dd>A list of directories in which to search for commands. This is a common unix variable also used by other tools.</dd>
</dl><dl> 
<dt><b>CDPATH</b></dt> 
<dd>A list of directories in which the cd builtin looks for a new directory.</dd>
</dl><dl> 
<dt><b>Locale Variables</b></dt> 
<dd>Locale variables such as <b>LANG</b>, <b>LC_ALL</b>, <b>LC_MESSAGES</b>, <b>LC_NUMERIC</b> and <b>LC_TIME</b> set the language option for the shell and subprograms. See the section Locale variables and status language for more information.</dd>
</dl><dl> 
<dt><b>Color variables</b></dt> 
<dd>A number of variable starting with the prefixes <b>fish_color</b> and <b>fish_pager_color</b>. See Variables for changing highlighting colors for more information.</dd>
</dl><dl> 
<dt><b>fish_term24bit</b></dt> 
<dd>If this is set to 0, fish will not output 24-bit RGB true-color sequences but the nearest color on the 256 color palette (or the 16 color palette, if <b>fish_term256</b> is 0). See also set_color. The default is 1 but for historical reasons, fish defaults to behaving as if it was 0 on some terminals that are known to not support true-color sequences.</dd>
</dl><dl> 
<dt><b>fish_term256</b></dt> 
<dd>If this is set to 0 and <b>fish_term24bit</b> is 0, translate RGB colors down to the 16 color palette. Also, if this is set to 0, set_color commands such as <b>set_color ff0000 red</b> will prefer the named color.</dd>
</dl><dl> 
<dt><b>fish_ambiguous_width</b></dt> 
<dd>controls the computed width of ambiguous-width characters. This should be set to 1 if your terminal renders these characters as single-width (typical), or 2 if double-width.</dd>
</dl><dl> 
<dt><b>fish_emoji_width</b></dt> 
<dd>controls whether fish assumes emoji render as 2 cells or 1 cell wide. This is necessary because the correct value changed from 1 to 2 in Unicode 9, and some terminals may not be aware. Set this if you see graphical glitching related to emoji (or other &quot;special&quot; characters). It defaults to 2.</dd>
</dl><dl> 
<dt><b>fish_autosuggestion_enabled</b></dt> 
<dd>controls if Autosuggestions are enabled. Set it to 0 to disable, anything else to enable. By default they are on.</dd>
</dl><dl> 
<dt><b>fish_transient_prompt</b></dt> 
<dd>If this is set to 1, fish will redraw prompts with a <b>--final-rendering</b> argument before running a commandline, allowing you to change it before pushing it to the scrollback. This enables transient prompts.</dd>
</dl><dl> 
<dt><b>fish_handle_reflow</b></dt> 
<dd>determines whether fish should try to repaint the commandline when the terminal resizes. In terminals that reflow text this should be disabled. Set it to 1 to enable, anything else to disable.</dd>
</dl><dl> 
<dt><b>fish_key_bindings</b></dt> 
<dd>the name of the function that sets up the keyboard shortcuts for the command-line editor.</dd>
</dl><dl> 
<dt><b>fish_escape_delay_ms</b></dt> 
<dd>sets how long fish waits for another key after seeing an escape, to distinguish pressing the escape key from the start of an escape sequence. The default is 30ms. Increasing it increases the latency but allows pressing escape instead of alt for alt+character bindings. For more information, see the chapter in the bind documentation.</dd>
</dl><dl> 
<dt><b>fish_sequence_key_delay_ms</b></dt> 
<dd>sets how long fish waits for another key after seeing a key that is part of a longer sequence, to disambiguate. For instance if you had bound <b>\cx\ce</b> to open an editor, fish would wait for this long in milliseconds to see a ctrl-e after a ctrl-x. If the time elapses, it will handle it as a ctrl-x (by default this would copy the current commandline to the clipboard). See also Key sequences.</dd>
</dl><dl> 
<dt><b>fish_complete_path</b></dt> 
<dd>determines where fish looks for completion. When trying to complete for a command, fish looks for files in the directories in this variable.</dd>
</dl><dl> 
<dt><b>fish_cursor_selection_mode</b></dt> 
<dd>controls whether the selection is inclusive or exclusive of the character under the cursor (see Copy and Paste).</dd>
</dl><dl> 
<dt><b>fish_function_path</b></dt> 
<dd>determines where fish looks for functions. When fish autoloads a function, it will look for files in these directories.</dd>
</dl><dl> 
<dt><b>fish_greeting</b></dt> 
<dd>the greeting message printed on startup. This is printed by a function of the same name that can be overridden for more complicated changes (see funced)</dd>
</dl><dl> 
<dt><b>fish_history</b></dt> 
<dd>the current history session name. If set, all subsequent commands within an interactive fish session will be logged to a separate file identified by the value of the variable. If unset, the default session name &quot;fish&quot; is used. If set to an empty string, history is not saved to disk (but is still available within the interactive session).</dd>
</dl><dl> 
<dt><b>fish_trace</b></dt> 
<dd>if set and not empty, will cause fish to print commands before they execute, similar to <b>set -x</b> in bash. The trace is printed to the path given by the <i>--debug-output</i> option to fish or the <b>FISH_DEBUG_OUTPUT</b> variable. It goes to stderr by default. Set it to <b>all</b> to also trace execution of key bindings, event handlers as well as prompt and title functions.</dd>
</dl><dl> 
<dt><b>FISH_DEBUG</b></dt> 
<dd>Controls which debug categories <b>fish</b> enables for output, analogous to the <b>--debug</b> option.</dd>
</dl><dl> 
<dt><b>FISH_DEBUG_OUTPUT</b></dt> 
<dd>Specifies a file to direct debug output to.</dd>
</dl><dl> 
<dt><b>fish_user_paths</b></dt> 
<dd>a list of directories that are prepended to <b>PATH</b>. This can be a universal variable.</dd>
</dl><dl> 
<dt><b>umask</b></dt> 
<dd>the current file creation mask. The preferred way to change the umask variable is through the umask function. An attempt to set umask to an invalid value will always fail.</dd>
</dl><dl> 
<dt><b>SHELL_PROMPT_PREFIX</b></dt> 
<dd>if set, this string is automatically prepended to the left prompt. This is a standard environment variable that may be set by tools like systemd's <b>run0</b> to indicate special shell sessions.</dd>
</dl><dl> 
<dt><b>SHELL_PROMPT_SUFFIX</b></dt> 
<dd>if set, this string is automatically appended to the left prompt. This is a standard environment variable that may be set by tools like systemd's <b>run0</b> to indicate special shell sessions.</dd>
</dl><dl> 
<dt><b>SHELL_WELCOME</b></dt> 
<dd>if set, this string is displayed when an interactive shell starts, after the greeting. This is a standard environment variable that may be set by tools like systemd's <b>run0</b> to display session information.</dd>
</dl><dl> 
<dt><b>BROWSER</b></dt> 
<dd>your preferred web browser. If this variable is set, fish will use the specified browser instead of the system default browser to display the fish documentation.</dd>
</dl><p>fish also provides additional information through the values of certain environment variables. Most of these variables are read-only and their value can't be changed with <b>set</b>.</p> <dl> 
<dt><b>_</b></dt> 
<dd>the name of the currently running command (though this is deprecated, and the use of <b>status current-command</b> is preferred).</dd>
</dl><dl> 
<dt><b>argv</b></dt> 
<dd>a list of arguments to the shell or function. <b>argv</b> is only defined when inside a function call, or if fish was invoked with a list of arguments, like <b>fish myscript.fish foo bar</b>. This variable can be changed.</dd>
</dl><dl> 
<dt><b>argv_opts</b></dt> 
<dd>argparse sets this to the list of successfully parsed options, including option-arguments. This variable can be changed.</dd>
</dl><dl> 
<dt><b>CMD_DURATION</b></dt> 
<dd>the runtime of the last command in milliseconds.</dd>
</dl><dl> 
<dt><b>COLUMNS and LINES</b></dt> 
<dd>the current size of the terminal in height and width. These values are only used by fish if the operating system does not report the size of the terminal. Both variables must be set in that case otherwise a default of 80x24 will be used. They are updated when the window size changes.</dd>
</dl><dl> 
<dt><b>fish_kill_signal</b></dt> 
<dd>the signal that terminated the last foreground job, or 0 if the job exited normally.</dd>
</dl><dl> 
<dt><b>fish_killring</b></dt> 
<dd>a list of entries in fish's kill ring of cut text.</dd>
</dl><dl> 
<dt><b>fish_read_limit</b></dt> 
<dd>how many bytes fish will process with read or in a command substitution.</dd>
</dl><dl> 
<dt><b>fish_pid</b></dt> 
<dd>the process ID (PID) of the shell.</dd>
</dl><dl> 
<dt><b>fish_terminal_color_theme</b></dt> 
<dd>a read-only variable; set to <b>light</b> or <b>dark</b> when the terminal uses a light or dark color theme respectively; set to <b>unknown</b> if the terminal does not report its colors. Like status terminal, this is only populated once the first interactive prompt is shown. This is used in an --on-variable event handler to update syntax highlighting variables whenever the terminal's color theme changes. See here for how to specify <b>light</b> and <b>dark</b> variants in your theme.</dd>
</dl><dl> 
<dt><b>history</b></dt> 
<dd>a list containing the last commands that were entered.</dd>
</dl><dl> 
<dt><b>HOME</b></dt> 
<dd>the user's home directory. This variable can be changed.</dd>
</dl><dl> 
<dt><b>hostname</b></dt> 
<dd>the machine's hostname.</dd>
</dl><dl> 
<dt><b>IFS</b></dt> 
<dd>the internal field separator that is used for word splitting with the read builtin. Setting this to the empty string will also disable line splitting in command substitution. This variable can be changed.</dd>
</dl><dl> 
<dt><b>last_pid</b></dt> 
<dd>the process ID (PID) of the last background process.</dd>
</dl><dl> 
<dt><b>PWD</b></dt> 
<dd>the current working directory.</dd>
</dl><dl> 
<dt><b>pipestatus</b></dt> 
<dd>a list of exit statuses of all processes that made up the last executed pipe. See exit status.</dd>
</dl><dl> 
<dt><b>SHLVL</b></dt> 
<dd>the level of nesting of shells. fish increments this in interactive shells, otherwise it only passes it along.</dd>
</dl><dl> 
<dt><b>status</b></dt> 
<dd>the exit status of the last foreground job to exit. If the job was terminated through a signal, the exit status will be 128 plus the signal number.</dd>
</dl><dl> 
<dt><b>status_generation</b></dt> 
<dd>the &quot;generation&quot; count of <b>$status</b>. This will be incremented only when the previous command produced an explicit status. (For example, background jobs will not increment this).</dd>
</dl><dl> 
<dt><b>USER</b></dt> 
<dd>the current username. This variable can be changed.</dd>
</dl><dl> 
<dt><b>EUID</b></dt> 
<dd>the current effective user id, set by fish at startup. This variable can be changed.</dd>
</dl><dl> 
<dt><b>version</b></dt> 
<dd>the version of the currently running fish (also available as <b>FISH_VERSION</b> for backward compatibility).</dd>
</dl><p>As a convention, an uppercase name is usually used for exported variables, while lowercase variables are not exported. (<b>CMD_DURATION</b> is an exception for historical reasons). This rule is not enforced by fish, but it is good coding practice to use casing to distinguish between exported and unexported variables.</p>
<p>fish also uses some variables internally, their name usually starting with <b>__fish</b>. These are internal and should not typically be modified directly.</p> <h3>The status variable</h3>
<p>Whenever a process exits, an exit status is returned to the program that started it (usually the shell). This exit status is an integer number, which tells the calling application how the execution of the command went. In general, a zero exit status means that the command executed without problem, but a non-zero exit status means there was some form of problem.</p>
<p>fish stores the exit status of the last process in the last job to exit in the <b>status</b> variable.</p>
<p>If fish encounters a problem while executing a command, the status variable may also be set to a specific value:</p> <ul> <li>0 is generally the exit status of commands if they successfully performed the requested operation.</li> <li>1 is generally the exit status of commands if they failed to perform the requested operation.</li> <li>121 is generally the exit status of commands if they were supplied with invalid arguments.</li> <li>123 means that the command was not executed because the command name contained invalid characters.</li> <li>124 means that the command was not executed because none of the wildcards in the command produced any matches.</li> <li>125 means that while an executable with the specified name was located, the operating system could not actually execute the command.</li> <li>126 means that while a file with the specified name was located, it was not executable.</li> <li>127 means that no function, builtin or command with the given name could be located.</li>
</ul><p>If a process exits through a signal, the exit status will be 128 plus the number of the signal.</p>
<p>The status can be negated with not (or <b>!</b>), which is useful in a condition. This turns a status of 0 into 1 and any non-zero status into 0.</p>
<p>There is also <b>$pipestatus</b>, which is a list of all <b>status</b> values of processes in a pipe. One difference is that not applies to <b>$status</b>, but not <b>$pipestatus</b>, because it loses information.</p>
<p>For example:</p> 
<pre>not cat file | grep -q fish
echo status is: $status pipestatus is $pipestatus
</pre>
<p>Here <b>$status</b> reflects the status of <b>grep</b>, which returns 0 if it found something, negated with <b>not</b> (so 1 if it found something, 0 otherwise). <b>$pipestatus</b> reflects the status of <b>cat</b> (which returns non-zero for example when it couldn't find the file) and <b>grep</b>, without the negation.</p>
<p>So if both <b>cat</b> and <b>grep</b> succeeded, <b>$status</b> would be 1 because of the <b>not</b>, and <b>$pipestatus</b> would be 0 and 0.</p>
<p>It's possible for the first command to fail while the second succeeds. One common example is when the second program quits early.</p>
<p>For example, if you have a pipeline like:</p> 
<pre>cat file1 file2 | head -n 50
</pre>
<p>This will tell <b>cat</b> to print two files, &quot;file1&quot; and &quot;file2&quot;, one after the other, and the <b>head</b> will then only print the first 50 lines. In this case you might often see this constellation:</p> 
<pre>&gt; cat file1 file2 | head -n 50
# 50 lines of output
&gt; echo $pipestatus
141 0
</pre>
<p>Here, the &quot;141&quot; signifies that <b>cat</b> was killed by signal number 13 (128 + 13 == 141) - a <b>SIGPIPE</b>. You can also use <b>fish_kill_signal</b> to see the signal number. This happens because it was still working, and then <b>head</b> closed the pipe, so <b>cat</b> received a signal that it didn't ignore and so it died.</p>
<p>Whether <b>cat</b> here will see a SIGPIPE depends on how long the file is and how much it writes at once, so you might see a pipestatus of &quot;0 0&quot;, depending on the implementation. This is a general unix issue and not specific to fish. Some shells feature a &quot;pipefail&quot; feature that will call a pipeline failed if one of the processes in it failed, and this is a big problem with it.</p> <h3>Locale Variables</h3>
<p>The &quot;locale&quot; of a program is its set of language and regional settings. In UNIX, these are made up of several categories. The categories used by fish are:</p> <dl> 
<dt><b>LANG</b></dt> 
<dd>This is the typical environment variable for specifying a locale. A user may set this variable to express the language they speak, their region, and a character encoding. The encoding part is ignored, fish always assumes UTF-8. The actual values are specific to their platform, except for special values like <b>C</b> or <b>POSIX</b>. <p>The value of <b>LANG</b> is used for each category unless the variable for that category was set or <b>LC_ALL</b> is set. So typically you only need to set LANG.</p> <p>Example values are <b>en_US.UTF-8</b> for the American English or <b>de_AT.UTF-8</b> for Austrian German. Your operating system might have a <b>locale</b> command that you can call as <b>locale -a</b> to see a list of defined locales.</p> </dd>
</dl><dl> 
<dt><b>LANGUAGE</b></dt> 
<dd>This is treated like <b>LC_MESSAGES</b> except that it can hold multiple values, which allows to specify a priority list of languages for translation. It's a PATH variable, like in GNU gettext &lt;https://www.gnu.org/software/gettext/manual/html_node/The-LANGUAGE-variable.html&gt;. <p>Language identifiers without a region specified (e.g. <b>zh</b>) result in all available variants of this language being tried in arbitrary order. In this example, we might first look for messages in the <b>zh_CN</b> catalog, followed by <b>zh_TW</b>, or the other way around. This is different from GNU gettext, which uses a &quot;default&quot; variant of the language instead. If you prefer a certain variant, specify it earlier in the list, e.g. <b>zh_TW:zh</b> if your preferred language is <b>zh_TW</b>, and you prefer any other variants of <b>zh</b> over the English default. If <b>zh_TW</b> is the only variant of <b>zh</b> you want, specifying <b>zh_TW</b> in the <b>LANGUAGE</b> variable will result in messages which are not available in <b>zh_TW</b> being displayed in English.</p> <p>See also builtin _ (underscore).</p> </dd>
</dl><dl> 
<dt><b>LC_ALL</b></dt> 
<dd>Overrides the <b>LANG</b> and all other <b>LC_*</b> variables. Please use <b>LC_ALL</b> only as a temporary override.</dd>
</dl><dl> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>Determines the language in which messages are displayed, see builtin _ (underscore).</dd>
</dl><dl> 
<dt><b>LC_NUMERIC</b></dt> 
<dd>Sets the locale for formatting numbers.</dd>
</dl><dl> 
<dt><b>LC_TIME</b></dt> 
<dd>Determines how date and time are displayed. Used in the history builtin.</dd>
</dl><h2>BUILTIN COMMANDS</h2>
<p>fish includes a number of commands in the shell directly. We call these &quot;builtins&quot;. These include:</p> <ul> <li>Builtins that manipulate the shell state - cd changes directory, set sets variables</li> <li>Builtins for dealing with data, like string for strings and math for numbers, count for counting lines or arguments, path for dealing with path</li> <li>status for asking about the shell's status</li> <li>printf and echo for creating output</li> <li>test for checking conditions</li> <li>argparse for parsing function arguments</li> <li>source to read a script in the current shell (so changes to variables stay) and eval to execute a string as script</li> <li>random to get random numbers or pick a random element from a list</li> <li>read for reading from a pipe or the terminal</li>
</ul><p>For a list of all builtins, use <b>builtin -n</b>.</p>
<p>For a list of all builtins, functions and commands shipped with fish, see the list of commands. The documentation is also available by using the <b>--help</b> switch.</p> <h2>COMMAND LOOKUP</h2>
<p>When fish is told to run something, it goes through multiple steps to find it.</p>
<p>If it contains a <b>/</b>, fish tries to execute the given file, from the current directory on.</p>
<p>If it doesn't contain a <b>/</b>, it could be a function, builtin, or external command, and so fish goes through the full lookup.</p>
<p>In order:</p> <dl> 
<dt>1.</dt> 
<dd>It tries to resolve it as a function.</dd>
</dl> <ul> <li>If the function is already known, it uses that</li> <li>If there is a file of the name with a &quot;.fish&quot; suffix in <b>fish_function_path</b>, it loads that. (If there is more than one file only the first is used)</li> <li>If the function is now defined it uses that</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>It tries to resolve it as a builtin.</dd> 
<dt>3.</dt> 
<dd>It tries to find an executable file in <b>PATH</b>.</dd>
</dl> <ul> <li>If it finds a file, it tells the kernel to run it.</li> <li>If the kernel knows how to run the file (e.g. via a <b>#!</b> line - <b>#!/bin/sh</b> or <b>#!/usr/bin/python</b>), it does it.</li> <li>If the kernel reports that it couldn't run it because of a missing interpreter, and the file passes a rudimentary check, fish tells <b>/bin/sh</b> to run it.</li>
</ul>
<p>If none of these work, fish runs the function fish_command_not_found and sets <b>status</b> to 127.</p>
<p>You can use type to see how fish resolved something:</p> 
<pre>&gt; type --short --all echo
echo is a builtin
echo is /usr/bin/echo
</pre>
<h2>QUERYING FOR USER INPUT</h2>
<p>Sometimes, you want to ask the user for input, for instance to confirm something. This can be done with the read builtin.</p>
<p>Let's make up an example. This function will glob the files in all the directories it gets as arguments, and if there are more than five it will ask the user if it is supposed to show them, but only if it is connected to a terminal:</p> 
<pre>function show_files
    # This will glob on all arguments. Any non-directories will be ignored.
    set -l files $argv/*
    # If there are more than 5 files
    if test (count $files) -gt 5
        # and both stdin (for reading input)
        # and stdout (for writing the prompt)
        # are terminals
        and isatty stdin
        and isatty stdout
        # Keep asking until we get a valid response
        while read --nchars 1 -l response --prompt-str=&quot;Are you sure? (y/n)&quot;
              or return 1 # if the read was aborted with ctrl-c/ctrl-d
            switch $response
                case y Y
                    echo Okay
                    # We break out of the while and go on with the function
                    break
                case n N
                    # We return from the function without printing
                    echo Not showing
                    return 1
                case '*'
                    # We go through the while loop and ask again
                    echo Not valid input
                    continue
            end
        end
    end
    # And now we print the files
    printf '%s\n' $files
end
</pre>
<p>If you run this as <b>show_files /</b>, it will most likely ask you until you press Y/y or N/n. If you run this as <b>show_files / | cat</b>, it will print the files without asking. If you run this as <b>show_files .</b>, it might print something without asking because there are fewer than five files.</p> <h2>SHELL VARIABLE AND FUNCTION NAMES</h2>
<p>The names given to variables and functions (so-called &quot;identifiers&quot;) have to follow certain rules:</p> <ul> <li>A variable name cannot be empty. It can contain only letters, digits, and underscores. It may begin and end with any of those characters.</li> <li>A function name cannot be empty. It may not begin with a hyphen (&quot;-&quot;) and may not contain a slash (&quot;/&quot;). All other characters, including a space, are valid. A function name also can't be the same as a reserved keyword or essential builtin like <b>if</b> or <b>set</b>.</li> <li>A bind mode name (e.g., <b>bind -m abc ...</b>) must be a valid variable name.</li>
</ul><p>Other things have other restrictions. For instance what is allowed for file names depends on your system, but at the very least they cannot contain a &quot;/&quot; (because that is the path separator) or NULL byte (because that is how UNIX ends strings).</p> <h2>CONFIGURATION FILES</h2>
<p>When fish is started, it reads and runs its configuration files. Where these are depends on build configuration and environment variables.</p>
<p>The main file is <b>~/.config/fish/config.fish</b> (or more precisely <b>$XDG_CONFIG_HOME/fish/config.fish</b>).</p>
<p>Configuration files are run in the following order:</p> <dl> 
<dt>•</dt> 
<dd>Configuration snippets (named <b>*.fish</b>) in the directories:</dd>
</dl> <ul> <li><b>$__fish_config_dir/conf.d</b> (by default, <b>~/.config/fish/conf.d/</b>)</li> <li><b>$__fish_sysconf_dir/conf.d</b> (by default, <b>/etc/fish/conf.d/</b>)</li> <li>Directories for others to ship configuration snippets for their software:</li>
</ul> <ul> <li>the directories under <b>$__fish_user_data_dir</b> (usually <b>~/.local/share/fish</b>, controlled by the <b>XDG_DATA_HOME</b> environment variable)</li> <li>a <b>fish/vendor_conf.d</b> directory in the directories listed in <b>$XDG_DATA_DIRS</b> (default <b>/usr/share/fish/vendor_conf.d</b> and <b>/usr/local/share/fish/vendor_conf.d</b>)</li>
</ul>
<p>These directories are also accessible in <b>$__fish_vendor_confdirs</b>. Note that changing that in a running fish won't do anything as by that point the directories have already been read.</p>
<p>If there are multiple files with the same name in these directories, only the first will be executed. They are executed in order of their filename, sorted (like globs) in a natural order (i.e. &quot;01&quot; sorts before &quot;2&quot;).</p>
<ul> <li>System-wide configuration files, where administrators can include initialization for all users on the system - similar to <b>/etc/profile</b> for POSIX-style shells - in <b>$__fish_sysconf_dir</b> (usually <b>/etc/fish/config.fish</b>).</li> <li>User configuration, usually in <b>~/.config/fish/config.fish</b> (controlled by the <b>XDG_CONFIG_HOME</b> environment variable, and accessible as <b>$__fish_config_dir</b>).</li>
</ul><p><b>~/.config/fish/config.fish</b> is sourced <i>after</i> the snippets. This is so you can copy snippets and override some of their behavior.</p>
<p>These files are all executed on the startup of every shell. If you want to run a command only on starting an interactive shell, use the exit status of the command <b>status --is-interactive</b> to determine if the shell is interactive. If you want to run a command only when using a login shell, use <b>status --is-login</b> instead. This will speed up the starting of non-interactive or non-login shells.</p>
<p>If you are developing another program, you may want to add configuration for all users of fish on a system. This is discouraged; if not carefully written, they may have side-effects or slow the startup of the shell. Additionally, users of other shells won't benefit from the fish-specific configuration. However, if they are required, you can install them to the &quot;vendor&quot; configuration directory. As this path may vary from system to system, <b>pkg-config</b> should be used to discover it: <b>pkg-config --variable confdir fish</b>.</p>
<p>For system integration, fish also ships a file called <b>__fish_build_paths.fish</b>. This can be customized during build, for instance because your system requires special paths to be used.</p> <h2>FUTURE FEATURE FLAGS</h2>
<p>Feature flags are how fish stages changes that might break scripts. Breaking changes are introduced as opt-in, in a few releases they become opt-out, and eventually the old behavior is removed.</p>
<p>You can see the current list of features via <b>status features</b>:</p> 
<pre>&gt; status features
stderr-nocaret          on  3.0 ^ no longer redirects stderr
qmark-noglob            on  3.0 ? no longer globs
regex-easyesc           on  3.1 string replace -r needs fewer \\'s
ampersand-nobg-in-token on  3.4 &amp; only backgrounds if followed by a separating character
remove-percent-self     off 4.0 %self is no longer expanded (use $fish_pid)
test-require-arg        off 4.0 builtin test requires an argument
mark-prompt             on  4.0 write OSC 133 prompt markers to the terminal
ignore-terminfo         on  4.1 do not look up $TERM in terminfo database
query-term              on  4.1 query the TTY to enable extra functionality
omit-term-workarounds   off 4.3 skip workarounds for incompatible terminals
</pre>
<p>Here is what they mean:</p> <ul> <li><b>stderr-nocaret</b> was introduced in fish 3.0 and cannot be turned off since fish 3.5. It can still be tested for compatibility, but a <b>no-stderr-nocaret</b> value will be ignored. The flag made <b>^</b> an ordinary character instead of denoting an stderr redirection. Use <b>2&gt;</b> instead.</li> <li><b>qmark-noglob</b> was also introduced in fish 3.0 (and made the default in 4.0). It makes <b>?</b> an ordinary character instead of a single-character glob. Use a <b>*</b> instead (which will match multiple characters) or find other ways to match files like <b>find</b>.</li> <li><b>regex-easyesc</b> was introduced in 3.1 (and made the default in 3.5). It makes it so the replacement expression in <b>string replace -r</b> does one fewer round of escaping. Before, to escape a backslash you would have to use <b>string replace -ra '([ab])' '\\\\\\\\$1'</b>. After, just <b>'\\\\$1'</b> is enough. Check your <b>string replace</b> calls if you use this anywhere.</li> <li><b>ampersand-nobg-in-token</b> was introduced in fish 3.4 (and made the default in 3.5). It makes it so a <b>&amp;</b> is no longer interpreted as the backgrounding operator in the middle of a token, so dealing with URLs becomes easier. Either put spaces or a semicolon after the <b>&amp;</b>. This is recommended formatting anyway, and <b>fish_indent</b> will have done it for you already.</li> <li><b>remove-percent-self</b> turns off the special <b>%self</b> expansion. It was introduced in 4.0. To get fish's pid, you can use the <b>fish_pid</b> variable.</li> <li><b>test-require-arg</b> removes builtin test's one-argument form (<b>test &quot;string&quot;</b>. It was introduced in 4.0. To test if a string is non-empty, use <b>test -n &quot;string&quot;</b>. If disabled, any call to <b>test</b> that would change sends a debug message of category &quot;deprecated-test&quot;, so starting fish with <b>fish --debug=deprecated-test</b> can be used to find offending calls.</li> <li><b>mark-prompt</b> makes fish report to the terminal the beginning and end of both shell prompts and command output.</li> <li><b>ignore-terminfo</b> was introduced in fish 4.1 and cannot be turned off since fish 4.5. It can still be tested for compatibility, but a <b>no-ignore-terminfo</b> value will be ignored. The flag disabled lookup of $TERM in the terminfo database.</li> <li><b>query-term</b> allows fish to query the terminal by writing escape sequences and reading the terminal's response. This enables features such as scrolling. If you use an incompatible terminal, you can -- for the time being -- work around it by running (once) <b>set -Ua fish_features no-query-term</b>.</li> <li><b>omit-term-workarounds</b> prevents fish from trying to work around incompatible terminals.</li>
</ul><p>These changes are introduced off by default. They can be enabled on a per session basis:</p> 
<pre>&gt; fish --features qmark-noglob,regex-easyesc
</pre>
<p>or opted into globally for a user:</p> 
<pre>&gt; set -U fish_features regex-easyesc qmark-noglob
</pre>
<p>Features will only be set on startup, so this variable will only take effect if it is universal or exported.</p>
<p>You can also use the version as a group, so <b>3.0</b> is equivalent to &quot;stderr-nocaret&quot; and &quot;qmark-noglob&quot;. Instead of a version, the special group <b>all</b> enables all features.</p>
<p>Prefixing a feature with <b>no-</b> turns it off instead. E.g. to reenable the <b>?</b> single-character glob:</p> 
<pre>set -Ua fish_features no-qmark-noglob
</pre>
<h2>EVENT HANDLERS</h2>
<p>When defining a new function in fish, it is possible to make it into an event handler, i.e. a function that is automatically run when a specific event takes place. Events that can trigger a handler currently are:</p> <ul> <li>When a signal is delivered</li> <li>When a job exits</li> <li>When the value of a variable is updated</li> <li>When the prompt is about to be shown</li>
</ul><p>Example:</p>
<p>To specify a signal handler for the WINCH signal, write:</p> 
<pre>function my_signal_handler --on-signal WINCH
    echo Got WINCH signal!
end
</pre>
<p>fish already has the following named events for the <b>--on-event</b> switch:</p> <ul> <li><b>fish_prompt</b> is emitted whenever a new fish prompt is about to be displayed.</li> <li><b>fish_preexec</b> is emitted right before executing an interactive command. The commandline is passed as the first parameter. Not emitted if command is empty.</li> <li><b>fish_posterror</b> is emitted right after executing a command with syntax errors. The commandline is passed as the first parameter.</li> <li><b>fish_postexec</b> is emitted right after executing an interactive command. The commandline is passed as the first parameter. Not emitted if command is empty.</li> <li><b>fish_exit</b> is emitted right before fish exits.</li> <li><b>fish_cancel</b> is emitted when a commandline is cleared.</li> <li><b>fish_focus_in</b> is emitted when fish's terminal gains focus.</li> <li><b>fish_focus_out</b> is emitted when fish's terminal loses focus.</li>
</ul><p>Events can be fired with the emit command, and do not have to be defined before. The names just need to match. For example:</p> 
<pre>function handler --on-event imdone
    echo generator is done $argv
end
function generator
    sleep 1
    # The &quot;imdone&quot; is the name of the event
    # the rest is the arguments to pass to the handler
    emit imdone with $argv
end
</pre>
<p>If there are multiple handlers for an event, they will all be run, but the order might change between fish releases, so you should not rely on it.</p>
<p>Please note that event handlers only become active when a function is loaded, which means you need to otherwise source or execute a function instead of relying on autoloading. One approach is to put it into your configuration file.</p>
<p>For more information on how to define new event handlers, see the documentation for the function command.</p> <h2>DEBUGGING FISH SCRIPTS</h2>
<p>fish includes basic built-in debugging facilities that allow you to stop execution of a script at an arbitrary point. When this happens you are presented with an interactive prompt where you can execute any fish command to inspect or change state (there are no debug commands as such). For example, you can check or change the value of any variables using printf and set. As another example, you can run status print-stack-trace to see how the current breakpoint was reached. To resume normal execution of the script, type exit or <b>ctrl</b>-<b>d</b>.</p>
<p>To start a debug session insert the builtin command <b>breakpoint</b> at the point in a function or script where you wish to gain control, then run the function or script. Also, the default action of the <b>TRAP</b> signal is to call this builtin, meaning a running script can be actively debugged by sending it the <b>TRAP</b> signal (<b>kill -s TRAP &lt;PID&gt;</b>). There is limited support for interactively setting or modifying breakpoints from this debug prompt: it is possible to insert new breakpoints in (or remove old ones from) other functions by using the <b>funced</b> function to edit the definition of a function, but it is not possible to add or remove a breakpoint from the function/script currently loaded and being executed.</p>
<p>Another way to debug script issues is to set the <b>fish_trace</b> variable, e.g. <b>fish_trace=1 fish_prompt</b> to see which commands fish executes when running the fish_prompt function.</p> <h3>Profiling fish scripts</h3>
<p>If you specifically want to debug performance issues, <b>fish</b> can be run with the <b>--profile /path/to/profile.log</b> option to save a profile to the specified path. This profile log includes a breakdown of how long each step in the execution took.</p>
<p>For example:</p> 
<pre>&gt; fish --profile /tmp/sleep.prof -ic 'sleep 3s'
&gt; cat /tmp/sleep.prof
Time    Sum     Command
3003419 3003419 &gt; sleep 3s
</pre>
<p>This will show the time for each command itself in the first column, the time for the command and every subcommand (like any commands inside of a function or command substitutions) in the second and the command itself in the third, separated with tabs.</p>
<p>The time is given in microseconds.</p>
<p>To see the slowest commands last, <b>sort -nk2 /path/to/logfile</b> is useful.</p>
<p>For profiling fish's startup there is also <b>--profile-startup /path/to/logfile</b>.</p>
<p>See fish for more information.</p> <h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>
