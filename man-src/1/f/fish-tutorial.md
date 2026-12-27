---
title: "fish-tutorial(1)"
name: "fish-tutorial"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-tutorial/"
description: "fish-tutorial"
---

<h2>WHY FISH?</h2>
<p>fish is a fully-equipped command line shell (like bash or zsh) that is smart and user-friendly. fish supports powerful features like syntax highlighting, autosuggestions, and tab completions that just work, with nothing to learn or configure.</p>
<p>If you want to make your command line more productive, more useful, and more fun, without learning a bunch of arcane syntax and configuration options, then fish might be just what you're looking for!</p> <h2>GETTING STARTED</h2>
<p>Once installed, just type in <b>fish</b> into your current shell to try it out!</p>
<p>You will be greeted by the standard fish prompt, which means you are all set up and can start using fish:</p> 
<pre>&gt; fish
Welcome to fish, the friendly interactive shell
Type help for instructions on how to use fish
you@hostname ~&gt;
</pre>
<p>This prompt that you see above is the fish default prompt: it shows your username, hostname, and working directory. You can customize it, see how to change your prompt.</p>
<p>From now on, we'll pretend your prompt is just a <b>&gt;</b> to save space.</p> <h2>LEARNING FISH</h2>
<p>This tutorial assumes a basic understanding of command line shells and Unix commands, and that you have a working copy of fish.</p>
<p>If you have a strong understanding of other shells, and want to know what fish does differently, search for the magic phrase <i>unlike other shells</i>, which is used to call out important differences.</p>
<p>Or, if you want a quick overview over the differences to other shells like Bash, see Fish For Bash Users.</p>
<p>For the full, detailed description of how to use fish interactively, see Interactive Use.</p>
<p>For a comprehensive description of fish's scripting language, see The Fish Language.</p> <h2>RUNNING COMMANDS</h2>
<p>fish runs commands like other shells: you type a command, followed by its arguments. Spaces are separators:</p> 
<pre>&gt; echo hello world
hello world
</pre>
<p>This runs the command <b>echo</b> with the arguments <b>hello</b> and <b>world</b>. In this case that's the same as one argument <b>hello world</b>, but in many cases it's not. If you need to pass an argument that includes a space, you can escape with a backslash, or quote it using single or double quotes:</p> 
<pre>&gt; mkdir My\ Files
# Makes a directory called &quot;My Files&quot;, with a space in the name
&gt; cp ~/Some\ File 'My Files'
# Copies a file called &quot;Some File&quot; in the home directory to &quot;My Files&quot;
&gt; ls &quot;My Files&quot;
Some File
</pre>
<h2>GETTING HELP</h2>
<p>Run <b>help</b> to open fish's help in a web browser, and <b>man</b> with the page (like <b>fish-language</b>) to open it in a man page. You can also ask for help with a specific command, for example, <b>help set</b> to open in a web browser, or <b>man set</b> to see it in the terminal.</p> 
<pre>&gt; man set
set - handle shell variables
  Synopsis...
</pre>
<p>To open this section, use <b>help getting-help</b>.</p>
<p>This only works for fish's own documentation for itself and its built-in commands (the &quot;builtins&quot;). For any other commands on your system, they should provide their own documentation, often in the man system. For example <b>man ls</b> should tell you about your computer's <b>ls</b> command.</p> <h2>SYNTAX HIGHLIGHTING</h2>
<p>You'll quickly notice that fish performs syntax highlighting as you type. Invalid commands are colored red by default:</p> 
<pre>&gt; /bin/mkd
</pre>
<p>A command may be invalid because it does not exist, or refers to a file that you cannot execute. When the command becomes valid, it is shown in a different color:</p> 
<pre>&gt; /bin/mkdir
</pre>
<p>Valid file paths are underlined as you type them:</p> 
<pre>&gt; cat ~/somefi
</pre>
<p>This tells you that there exists a file that starts with <b>somefi</b>, which is useful feedback as you type.</p>
<p>These colors, and many more, can be changed by running <b>fish_config</b>, or by modifying color variables directly.</p>
<p>For example, if you want to disable (almost) all coloring:</p> 
<pre>fish_config theme choose none
</pre>
<p>This picks the &quot;none&quot; theme. To see all themes:</p> 
<pre>fish_config theme show
</pre>
<p>Just running <b>fish_config</b> will open up a browser interface that allows you to pick from the available themes.</p> <h2>AUTOSUGGESTIONS</h2>
<p>As you type fish will suggest commands to the right of the cursor, in gray. For example:</p> 
<pre>&gt; /bin/hostname
</pre>
<p>It knows about paths and options:</p> 
<pre>&gt; grep --ignore-case
</pre>
<p>And history too. Type a command once, and you can re-summon it by just typing a few letters:</p> 
<pre>&gt; rsync -avze ssh . myname@somelonghost.com:/some/long/path/doo/dee/doo/dee/doo
</pre>
<p>To accept the autosuggestion, hit <b>right</b> (<b>→</b>) or <b>ctrl</b>-<b>f</b>. To accept a single word of the autosuggestion, <b>alt</b>-<b>right</b> (<b>→</b>). If the autosuggestion is not what you want, just ignore it.</p>
<p>If you don't like autosuggestions, you can disable them by setting <b>$fish_autosuggestion_enabled</b> to 0:</p> 
<pre>set -g fish_autosuggestion_enabled 0
</pre>
<h2>TAB COMPLETIONS</h2>
<p>A rich set of tab completions work &quot;out of the box&quot;.</p>
<p>Press <b>tab</b> and fish will attempt to complete the command, argument, or path:</p> 
<pre>&gt; /pri<b>tab</b> =&gt; /private/
</pre>
<p>If there's more than one possibility, it will list them:</p> 
<pre>&gt; ~/stuff/s<b>tab</b>
~/stuff/script.sh  (command)  ~/stuff/sources/  (directory)
</pre>
<p>Hit tab again to cycle through the possibilities. The part in parentheses there (that &quot;command&quot; and &quot;directory&quot;) is the completion description. It's just a short hint to explain what kind of argument it is.</p>
<p>fish can also complete many commands, like git branches:</p> 
<pre>&gt; git merge pr<b>tab</b> =&gt; git merge prompt_designer
&gt; git checkout b<b>tab</b>
builtin_list_io_merge (Branch)  builtin_set_color (Branch) busted_events (Tag)
</pre>
<p>Try hitting tab and see what fish can do!</p> <h2>VARIABLES</h2>
<p>Like other shells, a dollar sign followed by a variable name is replaced with the value of that variable:</p> 
<pre>&gt; echo My home directory is $HOME
My home directory is /home/tutorial
</pre>
<p>This is known as variable substitution, and it also happens in double quotes, but not single quotes:</p> 
<pre>&gt; echo &quot;My current directory is $PWD&quot;
My current directory is /home/tutorial
&gt; echo 'My current directory is $PWD'
My current directory is $PWD
</pre>
<p>Unlike other shells, fish has an ordinary command to set variables: <b>set</b>, which takes a variable name, and then its value.</p> 
<pre>&gt; set name 'Mister Noodle'
&gt; echo $name
Mister Noodle
</pre>
<p>(Notice the quotes: without them, <b>Mister</b> and <b>Noodle</b> would have been separate arguments, and <b>$name</b> would have been made into a list of two elements.)</p>
<p>Unlike other shells, variables are not further split after substitution:</p> 
<pre>&gt; mkdir $name
&gt; ls
Mister Noodle
</pre>
<p>In bash, this would have created two directories &quot;Mister&quot; and &quot;Noodle&quot;. In fish, it created only one: the variable had the value &quot;Mister Noodle&quot;, so that is the argument that was passed to <b>mkdir</b>, spaces and all.</p>
<p>You can erase (or &quot;delete&quot;) a variable with <b>-e</b> or <b>--erase</b></p> 
<pre>&gt; set -e MyVariable
&gt; env | grep MyVariable
(no output)
</pre>
<p>For more, see Variable expansion.</p> <h2>EXPORTS (SHELL VARIABLES)</h2>
<p>Sometimes you need to have a variable available to an external command, often as a setting. For example many programs like <b>git</b> or <b>man</b> read the <b>$PAGER</b> variable to figure out your preferred pager (the program that lets you scroll text). Other variables used like this include <b>$BROWSER</b>, <b>$LANG</b> (to configure your language) and <b>$PATH</b>. You'll note these are written in ALLCAPS, but that's just a convention.</p>
<p>To give a variable to an external command, it needs to be &quot;exported&quot;. This is done with a flag to <b>set</b>, either <b>--export</b> or just <b>-x</b>.</p> 
<pre>&gt; set -x MyVariable SomeValue
&gt; env | grep MyVariable
MyVariable=SomeValue
</pre>
<p>It can also be unexported with <b>--unexport</b> or <b>-u</b>.</p>
<p>This works the other way around as well! If fish is started by something else, it inherits that parents exported variables. So if your terminal emulator starts fish, and it exports <b>$LANG</b> set to <b>en_US.UTF-8</b>, fish will receive that setting. And whatever started your terminal emulator also gave <i>it</i> some variables that it will then pass on unless it specifically decides not to. This is how fish usually receives the values for things like <b>$LANG</b>, <b>$PATH</b> and <b>$TERM</b>, without you having to specify them again.</p>
<p>Exported variables can be local or global or universal - &quot;exported&quot; is not a scope! Usually you'd make them global via <b>set -gx MyVariable SomeValue</b>.</p>
<p>For more, see Exporting variables.</p> <h2>LISTS</h2>
<p>The <b>set</b> command above used quotes to ensure that <b>Mister Noodle</b> was one argument. If it had been two arguments, then <b>name</b> would have been a list of length 2. In fact, all variables in fish are really lists, that can contain any number of values, or none at all.</p>
<p>Some variables, like <b>$PWD</b>, only have one value. By convention, we talk about that variable's value, but we really mean its first (and only) value.</p>
<p>Other variables, like <b>$PATH</b>, really do have multiple values. During variable expansion, the variable expands to become multiple arguments:</p> 
<pre>&gt; echo $PATH
/usr/bin /bin /usr/sbin /sbin /usr/local/bin
</pre>
<p>Variables whose name ends in &quot;PATH&quot; are automatically split on colons to become lists. They are joined using colons when exported to subcommands. This is for compatibility with other tools, which expect $PATH to use colons. You can also explicitly add this quirk to a variable with <b>set --path</b>, or remove it with <b>set --unpath</b>.</p>
<p>Lists cannot contain other lists: there is no recursion. A variable is a list of strings, full stop.</p>
<p>Get the length of a list with <b>count</b>:</p> 
<pre>&gt; count $PATH
5
</pre>
<p>You can append (or prepend) to a list by setting the list to itself, with some additional arguments. Here we append /usr/local/bin to $PATH:</p> 
<pre>&gt; set PATH $PATH /usr/local/bin
</pre>
<p>You can access individual elements with square brackets. Indexing starts at 1 from the beginning, and -1 from the end:</p> 
<pre>&gt; echo $PATH
/usr/bin /bin /usr/sbin /sbin /usr/local/bin
&gt; echo $PATH[1]
/usr/bin
&gt; echo $PATH[-1]
/usr/local/bin
</pre>
<p>You can also access ranges of elements, known as &quot;slices&quot;:</p> 
<pre>&gt; echo $PATH[1..2]
/usr/bin /bin
&gt; echo $PATH[-1..2]
/usr/local/bin /sbin /usr/sbin /bin
</pre>
<p>You can iterate over a list (or a slice) with a for loop:</p> 
<pre>for val in $PATH
  echo &quot;entry: $val&quot;
end
# Will print:
# entry: /usr/bin/
# entry: /bin
# entry: /usr/sbin
# entry: /sbin
# entry: /usr/local/bin
</pre>
<p>One particular bit is that you can use lists like Brace expansion. If you attach another string to a list, it'll combine every element of the list with the string:</p> 
<pre>&gt; set mydirs /usr/bin /bin
&gt; echo $mydirs/fish # this is just like {/usr/bin,/bin}/fish
/usr/bin/fish /bin/fish
</pre>
<p>This also means that, if the list is empty, there will be no argument:</p> 
<pre>&gt; set empty # no argument
&gt; echo $empty/this_is_gone # prints an empty line
</pre>
<p>If you quote the list, it will be used as one string and so you'll get one argument even if it is empty.</p>
<p>For more, see Lists. For more on combining lists with strings (or even other lists), see cartesian products and Variable expansion.</p> <h2>WILDCARDS</h2>
<p>fish supports the familiar wildcard <b>*</b>. To list all JPEG files:</p> 
<pre>&gt; ls *.jpg
lena.jpg
meena.jpg
santa maria.jpg
</pre>
<p>You can include multiple wildcards:</p> 
<pre>&gt; ls l*.p*
lena.png
lesson.pdf
</pre>
<p>The recursive wildcard <b>**</b> searches directories recursively:</p> 
<pre>&gt; ls /var/**.log
/var/log/system.log
/var/run/sntp.log
</pre>
<p>If that directory traversal is taking a long time, you can <b>ctrl</b>-<b>c</b> out of it.</p>
<p>For more, see Wildcards.</p> <h2>PIPES AND REDIRECTIONS</h2>
<p>You can pipe between commands with the usual vertical bar:</p> 
<pre>&gt; echo hello world | wc
      1       2      12
</pre>
<p>stdin and stdout can be redirected via the familiar <b>&lt;</b> and <b>&gt;</b>. stderr is redirected with a <b>2&gt;</b>.</p> 
<pre>&gt; grep fish &lt; /etc/shells &gt; ~/output.txt 2&gt; ~/errors.txt
</pre>
<p>To redirect stdout and stderr into one file, you can use <b>&amp;&gt;</b>:</p> 
<pre>&gt; make &amp;&gt; make_output.txt
</pre>
<p>For more, see Input and output redirections and Pipes.</p> <h2>COMMAND SUBSTITUTIONS</h2>
<p>Command substitutions use the output of one command as an argument to another. Unlike other shells, fish does not use backticks `` for command substitutions. Instead, it uses parentheses with or without a dollar:</p> 
<pre>&gt; echo In (pwd), running $(uname)
In /home/tutorial, running FreeBSD
</pre>
<p>A common idiom is to capture the output of a command in a variable:</p> 
<pre>&gt; set os (uname)
&gt; echo $os
Linux
</pre>
<p>Command substitutions without a dollar are not expanded within quotes, so the version with a dollar is simpler:</p> 
<pre>&gt; touch &quot;testing_$(date +%s).txt&quot;
&gt; ls *.txt
testing_1360099791.txt
</pre>
<p>Unlike other shells, fish does not split command substitutions on any whitespace (like spaces or tabs), only newlines. Usually this is a big help because unix commands operate on a line-by-line basis. Sometimes it can be an issue with commands like <b>pkg-config</b> that print what is meant to be multiple arguments on a single line. To split it on spaces too, use <b>string split</b>.</p> 
<pre>&gt; printf '%s\n' (pkg-config --libs gio-2.0)
-lgio-2.0 -lgobject-2.0 -lglib-2.0
&gt; printf '%s\n' (pkg-config --libs gio-2.0 | string split -n &quot; &quot;)
-lgio-2.0
-lgobject-2.0
-lglib-2.0
</pre>
<p>If you need a command substitutions output as one argument, without any splits, use quoted command substitution:</p> 
<pre>&gt; echo &quot;first line
second line&quot; &gt; myfile
&gt; set myfile &quot;$(cat myfile)&quot;
&gt; printf '|%s|' $myfile
|first line
second line|
</pre>
<p>For more, see Command substitution.</p> <h2>SEPARATING COMMANDS (SEMICOLON)</h2>
<p>Like other shells, fish allows multiple commands either on separate lines or the same line.</p>
<p>To write them on the same line, use the semicolon (&quot;;&quot;). That means the following two examples are equivalent:</p> 
<pre>echo fish; echo chips
# or
echo fish
echo chips
</pre>
<p>This is useful interactively to enter multiple commands. In a script it's easier to read if the commands are on separate lines.</p> <h2>EXIT STATUS</h2>
<p>When a command exits, it returns a status code as a non-negative integer (that's a whole number &gt;= 0).</p>
<p>Unlike other shells, fish stores the exit status of the last command in <b>$status</b> instead of <b>$?</b>.</p> 
<pre>&gt; false
&gt; echo $status
1
</pre>
<p>This indicates how the command fared - 0 usually means success, while the others signify kinds of failure. For instance fish's <b>set --query</b> returns the number of variables it queried that weren't set - <b>set --query PATH</b> usually returns 0, <b>set --query arglbargl boogagoogoo</b> usually returns 2.</p>
<p>There is also a <b>$pipestatus</b> list variable for the exit statuses [1] of processes in a pipe.</p>
<p>For more, see The status variable.</p>
<dl> 
<dt>[1]</dt> 
<dd>or &quot;stati&quot; if you prefer, or &quot;statūs&quot; if you've time-travelled from ancient Rome or work as a latin teacher</dd>
</dl> <h2>COMBINERS (AND, OR, NOT)</h2>
<p>fish supports the familiar <b>&amp;&amp;</b> and <b>||</b> to combine commands, and <b>!</b> to negate them:</p> 
<pre>&gt; ./configure &amp;&amp; make &amp;&amp; sudo make install
</pre>
<p>Here, <b>make</b> is only executed if <b>./configure</b> succeeds (returns 0), and <b>sudo make install</b> is only executed if both <b>./configure</b> and <b>make</b> succeed.</p>
<p>fish also supports and, or, and not. The first two are job modifiers and have lower precedence. Example usage:</p> 
<pre>&gt; cp file1 file1_bak &amp;&amp; cp file2 file2_bak; and echo &quot;Backup successful&quot;; or echo &quot;Backup failed&quot;
Backup failed
</pre>
<p>As mentioned in the section on the semicolon, this can also be written in multiple lines, like so:</p> 
<pre>cp file1 file1_bak &amp;&amp; cp file2 file2_bak
and echo &quot;Backup successful&quot;
or echo &quot;Backup failed&quot;
</pre>
<h2>CONDITIONALS (IF, ELSE, SWITCH)</h2>
<p>Use if and else to conditionally execute code, based on the exit status of a command.</p> 
<pre>if grep fish /etc/shells
    echo Found fish
else if grep bash /etc/shells
    echo Found bash
else
    echo Got nothing
end
</pre>
<p>To compare strings or numbers or check file properties (whether a file exists or is writeable and such), use test, like</p> 
<pre>if test &quot;$fish&quot; = &quot;flounder&quot;
    echo FLOUNDER
end
# or
if test &quot;$number&quot; -gt 5
    echo $number is greater than five
else
    echo $number is five or less
end
# or
# This test is true if the path /etc/hosts exists
# - it could be a file or directory or symlink (or possibly something else).
if test -e /etc/hosts
    echo We most likely have a hosts file
else
    echo We do not have a hosts file
end
</pre>
<p>Combiners can also be used to make more complex conditions, like</p> 
<pre>if command -sq fish; and grep fish /etc/shells
    echo fish is installed and configured
end
</pre>
<p>For even more complex conditions, use begin and end to group parts of them.</p>
<p>There is also a switch command:</p> 
<pre>switch (uname)
case Linux
    echo Hi Tux!
case Darwin
    echo Hi Hexley!
case FreeBSD NetBSD DragonFly
    echo Hi Beastie!
case '*'
    echo Hi, stranger!
end
</pre>
<p>As you see, case does not fall through, and can accept multiple arguments or (quoted) wildcards.</p>
<p>For more, see Conditions.</p> <h2>FUNCTIONS</h2>
<p>A fish function is a list of commands, which may optionally take arguments. Unlike other shells, arguments are not passed in &quot;numbered variables&quot; like <b>$1</b>, but instead in a single list <b>$argv</b>. To create a function, use the function builtin:</p> 
<pre>function say_hello
    echo Hello $argv
end
say_hello
# prints: Hello
say_hello everybody!
# prints: Hello everybody!
</pre>
<p>Unlike other shells, fish does not have aliases or special prompt syntax. Functions take their place. [2]</p>
<p>You can list the names of all functions with the functions builtin (note the plural!). fish starts out with a number of functions:</p> 
<pre>&gt; functions
N_, abbr, alias, bg, cd, cdh, contains_seq, dirh, dirs, disown, down-or-search, edit_command_buffer, export, fg, fish_add_path, fish_breakpoint_prompt, fish_clipboard_copy, fish_clipboard_paste, fish_config, fish_default_key_bindings, fish_default_mode_prompt, fish_git_prompt, fish_hg_prompt, fish_hybrid_key_bindings, fish_indent, fish_is_root_user, fish_job_summary, fish_key_reader, fish_md5, fish_mode_prompt, fish_npm_helper, fish_opt, fish_print_git_action, fish_print_hg_root, fish_prompt, fish_sigtrap_handler, fish_svn_prompt, fish_title, fish_update_completions, fish_vcs_prompt, fish_vi_cursor, fish_vi_key_bindings, funced, funcsave, grep, help, history, hostname, isatty, kill, la, ll, ls, man, nextd, open, popd, prevd, prompt_hostname, prompt_pwd, psub, pushd, realpath, seq, setenv, suspend, trap, type, umask, up-or-search, vared, wait
</pre>
<p>You can see the source for any function by passing its name to <b>functions</b>:</p> 
<pre>&gt; functions ls
function ls --description 'List contents of directory'
    command ls -G $argv
end
</pre>
<p>For more, see Functions.</p>
<dl> 
<dt>[2]</dt> 
<dd>There is a function called alias, but it's just a shortcut to make functions. fish also provides abbreviations, through the abbr command.</dd>
</dl> <h2>LOOPS</h2>
<p>While loops:</p> 
<pre>while true
    echo &quot;Loop forever&quot;
end
# Prints:
# Loop forever
# Loop forever
# Loop forever
# yes, this really will loop forever. Unless you abort it with ctrl-c.
</pre>
<p>For loops can be used to iterate over a list. For example, a list of files:</p> 
<pre>for file in *.txt
    cp $file $file.bak
end
</pre>
<p>Iterating over a list of numbers can be done with <b>seq</b>:</p> 
<pre>for x in (seq 5)
    touch file_$x.txt
end
</pre>
<p>For more, see Loops and blocks.</p> <h2>PROMPT</h2>
<p>Unlike other shells, there is no prompt variable like <b>PS1</b>. To display your prompt, fish executes the fish_prompt function and uses its output as the prompt. And if it exists, fish also executes the fish_right_prompt function and uses its output as the right prompt.</p>
<p>You can define your own prompt from the command line:</p> 
<pre>&gt; function fish_prompt; echo &quot;New Prompt % &quot;; end
New Prompt % _
</pre>
<p>Then, if you are happy with it, you can save it to disk by typing <b>funcsave fish_prompt</b>. This saves the prompt in <b>~/.config/fish/functions/fish_prompt.fish</b>. (Or, if you want, you can create that file manually from the start.)</p>
<p>Multiple lines are OK. Colors can be set via set_color by passing it named ANSI colors, or hex RGB values:</p> 
<pre>function fish_prompt
    set_color purple
    date &quot;+%m/%d/%y&quot;
    set_color FF0000
    echo (pwd) '&gt;' (set_color --reset)
end
</pre>
<p>This prompt would look like:</p> 
<pre>02/06/13
/home/tutorial &gt; _
</pre>
<p>See also Writing your own prompt.</p>
<p>You can choose among sample prompts by running <b>fish_config</b> for a web UI or <b>fish_config prompt</b> for a simpler version inside your terminal.</p> <h2>$PATH</h2>
<p><b>$PATH</b> is an environment variable containing the directories that fish searches for commands. Unlike other shells, $PATH is a list, not a colon-delimited string.</p>
<p>fish takes care to set <b>$PATH</b> to a default, but typically it is just inherited from fish's parent process and is set to a value that makes sense for the system - see Exports.</p>
<p>To prepend /usr/local/bin and /usr/sbin to <b>$PATH</b>, you can write:</p> 
<pre>&gt; set PATH /usr/local/bin /usr/sbin $PATH
</pre>
<p>To remove /usr/local/bin from <b>$PATH</b>, you can write:</p> 
<pre>&gt; set PATH (string match -v /usr/local/bin $PATH)
</pre>
<p>For compatibility with other shells and external commands, $PATH is a path variable, and so will be joined with colons (not spaces) when you quote it:</p> 
<pre>&gt; echo &quot;$PATH&quot;
/usr/local/sbin:/usr/local/bin:/usr/bin
</pre>
<p>and it will be exported like that, and when fish starts it splits the $PATH it receives into a list on colon.</p>
<p>You can do so directly in <b>config.fish</b>, like you might do in other shells with <b>.profile</b>. See this example.</p>
<p>A faster way is to use the fish_add_path function, which adds given directories to the path if they aren't already included. It does this by modifying the <b>$fish_user_paths</b> universal variable, which is automatically prepended to <b>$PATH</b>. For example, to permanently add <b>/usr/local/bin</b> to your <b>$PATH</b>, you could write:</p> 
<pre>&gt; fish_add_path /usr/local/bin
</pre>
<p>The advantage is that you don't have to go mucking around in files: just run this once at the command line, and it will affect the current session and all future instances too. You can also add this line to config.fish, as it only adds the component if necessary.</p>
<p>Or you can modify $fish_user_paths yourself, but you should be careful <i>not</i> to append to it unconditionally in config.fish, or it will grow longer and longer.</p> <h2>STARTUP (WHERE'S .BASHRC?)</h2>
<p>fish starts by executing commands in <b>~/.config/fish/config.fish</b>. You can create it if it does not exist.</p>
<p>It is possible to directly create functions and variables in <b>config.fish</b> file, using the commands shown above. For example:</p> 
<pre>&gt; cat ~/.config/fish/config.fish
set -x PATH $PATH /sbin/
function ll
    ls -lh $argv
end
</pre>
<p>However, it is more common and efficient to use autoloading functions and universal variables.</p>
<p>If you want to organize your configuration, fish also reads commands in .fish files in <b>~/.config/fish/conf.d/</b>. See Configuration Files for the details.</p> <h2>AUTOLOADING FUNCTIONS</h2>
<p>When fish encounters a command, it attempts to autoload a function for that command, by looking for a file with the name of that command in <b>~/.config/fish/functions/</b>.</p>
<p>For example, if you wanted to have a function <b>ll</b>, you would add a text file <b>ll.fish</b> to <b>~/.config/fish/functions</b>:</p> 
<pre>&gt; cat ~/.config/fish/functions/ll.fish
function ll
    ls -lh $argv
end
</pre>
<p>This is the preferred way to define your prompt as well:</p> 
<pre>&gt; cat ~/.config/fish/functions/fish_prompt.fish
function fish_prompt
    echo (pwd) &quot;&gt; &quot;
end
</pre>
<p>See the documentation for funced and funcsave for ways to create these files automatically, and $fish_function_path to control their location.</p> <h2>UNIVERSAL VARIABLES</h2>
<p>A universal variable is a variable whose value is shared across all instances of fish, now and in the future - even after a reboot. You can make a variable universal with <b>set -U</b>:</p> 
<pre>&gt; set -U EDITOR vim
</pre>
<p>Now in another shell:</p> 
<pre>&gt; echo $EDITOR
vim
</pre>
<p>You only need to set universal variables once interactively. There is no need to add them to your config files. For more details, see Universal Variables.</p> <h2>READY FOR MORE?</h2>
<p>If you want to learn more about fish, there is lots of detailed documentation, the official gitter channel &lt;https://gitter.im/fish-shell/fish-shell&gt;, an official mailing list &lt;https://lists.sourceforge.net/lists/listinfo/fish-users&gt;, and the github page &lt;https://github.com/fish-shell/fish-shell/&gt;.</p> <h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>
