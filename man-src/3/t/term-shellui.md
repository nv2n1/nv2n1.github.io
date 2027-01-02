---
title: "Term::ShellUI(3)"
name: "term-shellui"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-shellui/"
description: "Term::ShellUI – A fully-featured shell-like command line environment"
---

<p>Term::ShellUI – A fully-featured shell-like command line environment</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::ShellUI;
  my $term = new Term::ShellUI(
      commands =&gt; {
              "cd" =&gt; {
                  desc =&gt; "Change to directory DIR",
                  maxargs =&gt; 1, args =&gt; sub { shift-&gt;complete_onlydirs(@_); },
                  proc =&gt; sub { chdir($_[0] || $ENV{HOME} || $ENV{LOGDIR}); },
              },
              "chdir" =&gt; { alias =&gt; 'cd' },
              "pwd" =&gt; {
                  desc =&gt; "Print the current working directory",
                  maxargs =&gt; 0, proc =&gt; sub { system('pwd'); },
              },
              "quit" =&gt; {
                  desc =&gt; "Quit this program", maxargs =&gt; 0,
                  method =&gt; sub { shift-&gt;exit_requested(1); },
              }},
          history_file =&gt; '~/.shellui-synopsis-history',
      );
  print 'Using '.$term-&gt;{term}-&gt;ReadLine."\n";
  $term-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Term::ShellUI uses the history and autocompletion features of Term::ReadLine to present a sophisticated command-line interface to the user. It tries to make every feature that one would expect to see in a fully interactive shell trivial to implement. You simply declare your command set and let ShellUI take care of the heavy lifting.</p>
<p>This module was previously called Term::GDBUI.</p> <h2>COMMAND SET</h2>
<p>A command set is the data structure that describes your application's entire user interface. It's easiest to illustrate with a working example. We shall implement the following 6 &quot;COMMAND&quot;s:</p>
<dl> 
<dt>help</dt> 
<dd>Prints the help for the given command. With no arguments, prints a list and short summary of all available commands.</dd> 
<dt>h</dt> 
<dd>This is just a synonym for &quot;help&quot;. We don't want to list it in the possible completions. Of course, pressing &quot;h&lt;tab&gt;&lt;return&gt;&quot; will autocomplete to &quot;help&quot; and then execute the help command. Including this command allows you to simply type &quot;h&lt;return&gt;&quot;. <p>The 'alias' directive used to be called 'syn' (for synonym). Either term works.</p> </dd> 
<dt>exists</dt> 
<dd>This command shows how to use the &quot;complete_files&quot; routines to complete on file names, and how to provide more comprehensive help.</dd> 
<dt>show</dt> 
<dd>Demonstrates subcommands (like GDB's show command). This makes it easy to implement commands like &quot;show warranty&quot; and &quot;show args&quot;.</dd> 
<dt>show args</dt> 
<dd>This shows more advanced argument processing. First, it uses cusom argument completion: a static completion for the first argument (either &quot;create&quot; or &quot;delete&quot;) and the standard file completion for the second. When executed, it echoes its own command name followed by its arguments.</dd> 
<dt>quit</dt> 
<dd>How to nicely quit. Term::ShellUI also follows Term::ReadLine's default of quitting when Control-D is pressed.</dd>
</dl>
<p>This code is fairly comprehensive because it attempts to demonstrate most of Term::ShellUI's many features. You can find a working version of this exact code titled &quot;synopsis&quot; in the examples directory. For a more real-world example, see the fileman-example in the same directory.</p>

<pre> sub get_commands
 {
     return {
         &quot;help&quot; =&gt; {
             desc =&gt; &quot;Print helpful information&quot;,
             args =&gt; sub { shift-&gt;help_args(undef, @_); },
             method =&gt; sub { shift-&gt;help_call(undef, @_); }
         },
         &quot;h&quot; =&gt;      { alias =&gt; &quot;help&quot;, exclude_from_completion=&gt;1},
         &quot;exists&quot; =&gt; {
             desc =&gt; &quot;List whether files exist&quot;,
             args =&gt; sub { shift-&gt;complete_files(@_); },
             proc =&gt; sub {
                 print &quot;exists: &quot; .
                     join(&quot;, &quot;, map {-e($_) ? &quot;&lt;$_&gt;&quot;:$_} @_) .
                     &quot;\n&quot;;
             },
             doc =&gt; &lt;&lt;EOL,
 Comprehensive documentation for our ls command.
 If a file exists, it is printed in &lt;angle brackets&gt;.
 The help can\nspan\nmany\nlines
 EOL
         },
         &quot;show&quot; =&gt; {
             desc =&gt; &quot;An example of using subcommands&quot;,
             cmds =&gt; {
                 &quot;warranty&quot; =&gt; { proc =&gt; &quot;You have no warranty!\n&quot; },
                 &quot;args&quot; =&gt; {
                     minargs =&gt; 2, maxargs =&gt; 2,
                     args =&gt; [ sub {qw(create delete)},
                               \&amp;Term::ShellUI::complete_files ],
                     desc =&gt; &quot;Demonstrate method calling&quot;,
                     method =&gt; sub {
                         my $self = shift;
                         my $parms = shift;
                         print $self-&gt;get_cname($parms-&gt;{cname}) .
                             &quot;: &quot; . join(&quot; &quot;,@_), &quot;\n&quot;;
                     },
                 },
             },
         },
         &quot;quit&quot; =&gt; {
             desc =&gt; &quot;Quit using Fileman&quot;,
             maxargs =&gt; 0,
             method =&gt; sub { shift-&gt;exit_requested(1); }
         },
         &quot;q&quot; =&gt; { alias =&gt; 'quit', exclude_from_completion =&gt; 1 },
     };
 }
</pre> <h2>COMMAND</h2>
<p>This data structure describes a single command implemented by your application. &quot;help&quot;, &quot;exit&quot;, etc. All fields are optional. Commands are passed to Term::ShellUI using a &quot;COMMAND SET&quot;.</p>
<dl> 
<dt>desc</dt> 
<dd>A short, one-line description for the command. Normally this is a simple string, but it may also be a subroutine that will be called every time the description is printed. The subroutine takes two arguments, $self (the Term::ShellUI object), and $cmd (the command hash for the command), and returns the command's description as a string.</dd> 
<dt>doc</dt> 
<dd>A comprehensive, many-line description for the command. Like desc, this is normally a string but if you store a reference to a subroutine in this field, it will be called to calculate the documentation. Your subroutine should accept three arguments: self (the Term::ShellUI object), cmd (the command hash for the command), and the command's name. It should return a string containing the command's documentation. See examples/xmlexer to see how to read the doc for a command out of the pod.</dd> 
<dt>minargs</dt> 
 
<dt>maxargs</dt> 
<dd>These set the minimum and maximum number of arguments that this command will accept.</dd> 
<dt>proc</dt> 
<dd>This contains a reference to the subroutine that should be executed when this command is called. Arguments are those passed on the command line and the return value is the value returned by call_cmd and process_a_cmd (i.e. it is ignored unless your application makes use of it). <p>If this field is a string instead of a subroutine ref, the string is printed when the command is executed (good for things like &quot;Not implemented yet&quot;). Examples of both subroutine and string procs can be seen in the example above.</p> </dd> 
<dt>method</dt> 
<dd>Similar to proc, but passes more arguments. Where proc simply passes the arguments for the command, method also passes the Term::ShellUI object and the command's parms object (see &quot;call_cmd&quot; for more on parms). Most commands can be implemented entirely using a simple proc procedure, but sometimes they require additional information supplied to the method. Like proc, method may also be a string.</dd> 
<dt>args</dt> 
<dd>This tells how to complete the command's arguments. It is usually a subroutine. See &quot;complete_files&quot; for an reasonably simple example, and the &quot;complete&quot; routine for a description of the arguments and cmpl data structure. <p>Args can also be an arrayref. Each position in the array will be used as the corresponding argument. See &quot;show args&quot; in get_commands above for an example. The last argument is repeated indefinitely (see &quot;maxargs&quot; for how to limit this).</p> <p>Finally, args can also be a string. The string is intended to be a reminder and is printed whenever the user types tab twice (i.e. &quot;a number between 0 and 65536&quot;). It does not affect completion at all.</p> </dd> 
<dt>cmds</dt> 
<dd>Command sets can be recursive. This allows a command to have subcommands (like GDB's info and show commands, and the show command in the example above). A command that has subcommands should only have two fields: cmds (of course), and desc (briefly describe this collection of subcommands). It may also implement doc, but ShellUI's default behavior of printing a summary of the command's subcommands is usually sufficient. Any other fields (args, method, maxargs, etc) will be taken from the subcommand.</dd> 
<dt>exclude_from_completion</dt> 
<dd>If this field exists, then the command will be excluded from command-line completion. This is useful for one-letter abbreviations, such as &quot;h&quot;-&gt;&quot;help&quot;: including &quot;h&quot; in the completions just clutters up the screen.</dd> 
<dt>exclude_from_history</dt> 
<dd>If this field exists, the command will never be stored in history. This is useful for commands like help and quit.</dd>
</dl> <h3>Default Command</h3>
<p>If your command set includes a command named '' (the empty string), this pseudo-command will be called any time the actual command cannot be found. Here's an example:</p>

<pre>  '' =&gt; {
    proc =&gt; &quot;HA ha.  No command here by that name\n&quot;,
    desc =&gt; &quot;HA ha.  No help for unknown commands.&quot;,
    doc =&gt; &quot;Yet more taunting...\n&quot;,
  },
</pre>
<p>Note that minargs and maxargs for the default command are ignored. method and proc will be called no matter how many arguments the user entered.</p> <h2>CATEGORIES</h2>
<p>Normally, when the user types 'help', she receives a short summary of all the commands in the command set. However, if your application has 30 or more commands, this can result in information overload. To manage this, you can organize your commands into help categories</p>
<p>All help categories are assembled into a hash and passed to the the default help_call and &quot;help_args&quot; methods. If you don't want to use help categories, simply pass undef for the categories.</p>
<p>Here is an example of how to declare a collection of help categories:</p>

<pre>  my $helpcats = {
      breakpoints =&gt; {
          desc =&gt; &quot;Commands to halt the program&quot;,
          cmds =&gt; qw(break tbreak delete disable enable),
      },
      data =&gt; {
          desc =&gt; &quot;Commands to examine data&quot;,
          cmds =&gt; ['info', 'show warranty', 'show args'],
      }
  };
</pre>
<p>&quot;show warranty&quot; and &quot;show args&quot; on the last line above are examples of how to include subcommands in a help category: separate the command and subcommands with whitespace.</p> <h2>CALLBACKS</h2>
<p>Callbacks are functions supplied by ShellUI but intended to be called by your application. They implement common functions like 'help' and 'history'.</p>
<dl> 
<dt>help_call(cats, parms, topic)</dt> 
<dd>Call this routine to implement your help routine. Pass the help categories or undef, followed by the command-line arguments:  <pre>  &quot;help&quot; =&gt;   { desc =&gt; &quot;Print helpful information&quot;,
                args =&gt; sub { shift-&gt;help_args($helpcats, @_); },
                method =&gt; sub { shift-&gt;help_call($helpcats, @_); } },
    </pre> </dd> 
<dt>help_args</dt> 
<dd>This provides argument completion for help commands. See the example above for how to call it.</dd> 
<dt>complete_files</dt> 
<dd>Completes on filesystem objects (files, directories, etc). Use either  <pre>  args =&gt; sub { shift-&gt;complete_files(@_) },
    </pre> <p>or</p>  <pre>  args =&gt; \&amp;complete_files,
    </pre> <p>Starts in the current directory.</p> </dd> 
<dt>complete_onlyfiles</dt> 
<dd>Like &quot;complete_files&quot;&quot; but excludes directories, device nodes, etc. It returns regular files only.</dd> 
<dt>complete_onlydirs</dt> 
<dd>Like &quot;complete_files&quot;&quot;, but excludes files, device nodes, etc. It returns only directories. It <i>does</i> return the . and .. special directories so you'll need to remove those manually if you don't want to see them:  <pre>  args = sub { grep { !/^\.?\.$/ } complete_onlydirs(@_) },
    </pre> </dd> 
<dt>history_call</dt> 
<dd>You can use this callback to implement the standard bash history command. This command supports:  <pre>    NUM       display last N history items
              (displays all history if N is omitted)
    -c        clear all history
    -d NUM    delete an item from the history
    </pre> <p>Add it to your command set using something like this:</p>  <pre>  &quot;history&quot; =&gt; { desc =&gt; &quot;Prints the command history&quot;,
     doc =&gt; &quot;Specify a number to list the last N lines of history&quot; .
            &quot;Pass -c to clear the command history, &quot; .
            &quot;-d NUM to delete a single item\n&quot;,
     args =&gt; &quot;[-c] [-d] [number]&quot;,
     method =&gt; sub { shift-&gt;history_call(@_) },
  },
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>These are the routines that your application calls to create and use a Term::ShellUI object. Usually you simply call <b>new()</b> and then <b>run()</b> -- everything else is handled automatically. You only need to read this section if you wanted to do something out of the ordinary.</p>
<dl> 
<dt>new Term::ShellUI(<i></i><i>&quot;named args...&quot;</i><i></i>)</dt> 
<dd>Creates a new ShellUI object. <p>It accepts the following named parameters:</p> </dd>
</dl> <dl> 
<dt>app</dt> 
<dd>The name of this application (will be passed to &quot;new&quot; in Term::ReadLine). Defaults to $0, the name of the current executable.</dd> 
<dt>term</dt> 
<dd>Usually Term::ShellUI uses its own Term::ReadLine object (created with &quot;new Term::ReadLine $args{'app'}&quot;). However, if you can create a new Term::ReadLine object yourself and supply it using the term argument.</dd> 
<dt>blank_repeats_cmd</dt> 
<dd>This tells Term::ShellUI what to do when the user enters a blank line. Pass 0 (the default) to have it do nothing (like Bash), or 1 to have it repeat the last command (like GDB).</dd> 
<dt>commands</dt> 
<dd>A hashref containing all the commands that ShellUI will respond to. The format of this data structure can be found below in the command set documentation. If you do not supply any commands to the constructor, you must call the &quot;commands&quot; method to provide at least a minimal command set before using many of the following calls. You may add or delete commands or even change the entire command set at any time.</dd> 
<dt>history_file</dt> 
<dd>If defined then the command history is saved to this file on exit. It should probably specify a dotfile in the user's home directory. Tilde expansion is performed, so something like &quot;~/.myprog-history&quot; is perfectly acceptable.</dd> 
<dt>history_max = 500</dt> 
<dd>This tells how many items to save to the history file. The default is 500. <p>Note that this parameter does not affect in-memory history. Term::ShellUI makes no attempt to cull history so you're at the mercy of the default of whatever ReadLine library you are using. See &quot;StifleHistory&quot; in Term::ReadLine::Gnu for one way to change this.</p> </dd> 
<dt>keep_quotes</dt> 
<dd>Normally all unescaped, unnecessary quote marks are stripped. If you specify &quot;keep_quotes=&gt;1&quot;, however, they are preserved. This is useful if your application uses quotes to delimit, say, Perl-style strings.</dd> 
<dt>backslash_continues_command</dt> 
<dd>Normally commands don't respect backslash continuation. If you pass backslash_continues_command=&gt;1 to &quot;new&quot;, then whenever a line ends with a backslash, Term::ShellUI will continue reading. The backslash is replaced with a space, so <br/> $ abc \ <br/> &gt; def <p>Will produce the command string 'abc def'.</p> </dd> 
<dt>prompt</dt> 
<dd>This is the prompt that should be displayed for every request. It can be changed at any time using the &quot;prompt&quot; method. The default is &lt;&quot;$0 &quot;&gt;&gt; (see app above). <p>If you specify a code reference, then the coderef is executed and its return value is set as the prompt. Two arguments are passed to the coderef: the Term::ShellUI object, and the raw command. The raw command is always &quot;&quot; unless you're using command completion, where the raw command is the command line entered so far.</p> <p>For example, the following line sets the prompt to &quot;## &gt; &quot; where ## is the current number of history items.</p>  <pre>    $term-&gt;prompt(sub { $term-&gt;{term}-&gt;GetHistory() . &quot; &gt; &quot; });
    </pre> <p>If you specify an arrayref, then the first item is the normal prompt and the second item is the prompt when the command is being continued. For instance, this would emulate Bash's behavior ($ is the normal prompt, but &gt; is the prompt when continuing).</p>  <pre>    $term-&gt;prompt(['$', '&gt;']);
    </pre> <p>Of course, you specify backslash_continues_command=&gt;1 to &quot;new&quot; to cause commands to continue.</p> <p>And, of course, you can use an array of procs too.</p>  <pre>    $term-&gt;prompt([sub {'$'}, sub {'&lt;'}]);
    </pre> </dd> 
<dt>token_chars</dt> 
<dd>This argument specifies the characters that should be considered tokens all by themselves. For instance, if I pass token_chars=&gt;'=', then 'ab=123' would be parsed to ('ab', '=', '123'). Without token_chars, 'ab=123' remains a single string. <p>NOTE: you cannot change token_chars after the constructor has been called! The regexps that use it are compiled once (m//o).</p> </dd> 
<dt>display_summary_in_help</dt> 
<dd>Usually it's easier to have the command's summary (desc) printed first, then follow it with the documentation (doc). However, if the doc already contains its description (for instance, if you're reading it from a podfile), you don't want the summary up there too. Pass 0 to prevent printing the desc above the doc. Defaults to 1.</dd>
</dl> 
<dl> 
<dt>process_a_cmd([cmd])</dt> 
<dd>Runs the specified command or prompts for it if no arguments are supplied. Returns the result or undef if no command was called.</dd> 
<dt><b>run()</b></dt> 
<dd>The main loop. Processes all commands until someone calls &quot;exit_requested(true)&quot;. <p>If you pass arguments, they are joined and run once. For instance, $term-&gt;run(@ARGV) allows your program to be run interactively or noninteractively:</p> </dd>
</dl> <dl> 
<dt>myshell help</dt> 
<dd>Runs the help command and exits.</dd> 
<dt>myshell</dt> 
<dd>Invokes an interactive Term::ShellUI.</dd>
</dl> 
<dl> 
<dt>prompt(newprompt)</dt> 
<dd>If supplied with an argument, this method sets the command-line prompt. Returns the old prompt.</dd> 
<dt>commands(newcmds)</dt> 
<dd>If supplied with an argument, it sets the current command set. This can be used to change the command set at any time. Returns the old command set.</dd> 
<dt>add_commands(newcmds)</dt> 
<dd>Takes a command set as its first argument. Adds all the commands in it the current command set. It silently replaces any commands that have the same name.</dd> 
<dt>exit_requested(exitflag)</dt> 
<dd>If supplied with an argument, sets Term::ShellUI's finished flag to the argument (1=exit, 0=don't exit). So, to get the interpreter to exit at the end of processing the current command, call &quot;$self-&gt;exit_requested(1)&quot;. To cancel an exit request before the command is finished, &quot;$self-&gt;exit_requested(0)&quot;. Returns the old state of the flag.</dd> 
<dt>add_eof_exit_hook(subroutine_reference)</dt> 
<dd>Call this method to add a subroutine as a hook into Term::ShellUI's &quot;exit on EOF&quot; (Ctrl-D) functionality. When a user enters Ctrl-D, Term::ShellUI will call each function in this hook list, in order, and will exit only if all of them return 0. The first function to return a non-zero value will stop further processing of these hooks and prevent the program from exiting. <p>The return value of this method is the placement of the hook routine in the hook list (1 is first) or 0 (zero) on failure.</p> </dd> 
<dt>get_cname(cname)</dt> 
<dd>This is a tiny utility function that turns the cname (array ref of names for this command as returned by &quot;get_deep_command&quot;) into a human-readable string. This function exists only to ensure that we do this consistently.</dd>
</dl> <h2>OVERRIDES</h2>
<p>These are routines that probably already do the right thing. If not, however, they are designed to be overridden.</p>
<dl> 
<dt><b>blank_line()</b></dt> 
<dd>This routine is called when the user inputs a blank line. It returns a string specifying the command to run or undef if nothing should happen. <p>By default, ShellUI simply presents another command line. Pass &quot;blank_repeats_cmd=&gt;1&quot; to the constructor to get ShellUI to repeat the previous command. Override this method to supply your own behavior.</p> </dd> 
<dt>error(msg)</dt> 
<dd>Called when an error occurrs. By default, the routine simply prints the msg to stderr. Override it to change this behavior. It takes any number of arguments, cocatenates them together and prints them to stderr.</dd>
</dl> <h2>WRITING A COMPLETION ROUTINE</h2>
<p>Term::ReadLine makes writing a completion routine a notoriously difficult task. Term::ShellUI goes out of its way to make it as easy as possible. The best way to write a completion routine is to start with one that already does something similar to what you want (see the &quot;CALLBACKS&quot; section for the completion routines that come with ShellUI).</p>
<p>Your routine returns an arrayref of possible completions, a string containing a short but helpful note, or undef if an error prevented any completions from being generated. Return an empty array if there are simply no applicable completions. Be careful; the distinction between no completions and an error can be significant.</p>
<p>Your routine takes two arguments: a reference to the ShellUI object and cmpl, a data structure that contains all the information you need to calculate the completions. Set $term-&gt;{debug_complete}=5 to see the contents of cmpl:</p>
<dl> 
<dt>str</dt> 
<dd>The exact string that needs completion. Often, for simple completions, you don't need anything more than this. <p>NOTE: str does <i>not</i> respect token_chars! It is supplied unchanged from Readline and so uses whatever tokenizing it implements. Unfortunately, if you've changed token_chars, this will often be different from how Term::ShellUI would tokenize the same string.</p> </dd> 
<dt>cset</dt> 
<dd>Command set for the deepest command found (see &quot;get_deep_command&quot;). If no command was found then cset is set to the topmost command set ($self-&gt;<b>commands()</b>).</dd> 
<dt>cmd</dt> 
<dd>The command hash for deepest command found or undef if no command was found (see &quot;get_deep_command&quot;). cset is the command set that contains cmd.</dd> 
<dt>cname</dt> 
<dd>The full name of deepest command found as an array of tokens (see &quot;get_deep_command&quot;). Use &quot;get_cname&quot; to convert this into a human-readable string.</dd> 
<dt>args</dt> 
<dd>The arguments (as a list of tokens) that should be passed to the command (see &quot;get_deep_command&quot;). Valid only if cmd is non-null. Undef if no args were passed.</dd> 
<dt>argno</dt> 
<dd>The index of the argument (in args) containing the cursor. If the user is trying to complete on the command name, then argno is negative (because the cursor comes before the arguments).</dd> 
<dt>tokens</dt> 
<dd>The tokenized command-line.</dd> 
<dt>tokno</dt> 
<dd>The index of the token containing the cursor.</dd> 
<dt>tokoff</dt> 
<dd>The character offset of the cursor in the token. <p>For instance, if the cursor is on the first character of the third token, tokno will be 2 and tokoff will be 0.</p> </dd> 
<dt>twice</dt> 
<dd>True if user has hit tab twice in a row. This usually means that you should print a message explaining the possible completions. <p>If you return your completions as a list, then $twice is handled for you automatically. You could use it, for instance, to display an error message (using completemsg) telling why no completions could be found.</p> </dd> 
<dt>rawline</dt> 
<dd>The command line as a string, exactly as entered by the user.</dd> 
<dt>rawstart</dt> 
<dd>The character position of the cursor in rawline.</dd>
</dl>
<p>The following are utility routines that your completion function can call.</p>
<dl> 
<dt>completemsg(msg)</dt> 
<dd>Allows your completion routine to print to the screen while completing (i.e. to offer suggestions or print debugging info -- see debug_complete). If it just blindly calls print, the prompt will be corrupted and things will be confusing until the user redraws the screen (probably by hitting Control-L).  <pre>    $self-&gt;completemsg(&quot;You cannot complete here!\n&quot;);
    </pre> <p>Note that Term::ReadLine::Perl doesn't support this so the user will always have to hit Control-L after printing. If your completion routine returns a string rather than calling <b>completemsg()</b> then it should work everywhere.</p> </dd> 
<dt><b>suppress_completion_append_character()</b></dt> 
<dd>When the ReadLine library finds a unique match among the list that you returned, it automatically appends a space. Normally this is what you want (i.e. when completing a command name, in help, etc.) However, if you're navigating the filesystem, this is definitely not desirable (picture having to hit backspace after completing each directory). <p>Your completion function needs to call this routine every time it runs if it doesn't want a space automatically appended to the completions that it returns.</p> </dd> 
<dt><b>suppress_completion_escape()</b></dt> 
<dd>Normally everything returned by your completion routine is escaped so that it doesn't get destroyed by shell metacharacter interpretation (quotes, backslashes, etc). To avoid escaping twice (disastrous), a completion routine that does its own escaping (perhaps using Text::Shellwords::Cursorparse_escape) must call suppress_completion_escape every time is called.</dd> 
<dt>force_to_string(cmpl, commmpletions, default_quote)</dt> 
<dd>If all the completions returned by your completion routine should be enclosed in single or double quotes, call force_to_string on them. You will most likely need this routine if keep_quotes is 1. This is useful when completing a construct that you know must always be quoted. <p>force_to_string surrounds all completions with the quotes supplied by the user or, if the user didn't supply any quotes, the quote passed in default_quote. If the programmer didn't supply a default_quote and the user didn't start the token with an open quote, then force_to_string won't change anything.</p> <p>Here's how to use it to force strings on two possible completions, aaa and bbb. If the user doesn't supply any quotes, the completions will be surrounded by double quotes.</p>  <pre>     args =&gt; sub { shift-&gt;force_to_string(@_,['aaa','bbb'],'&quot;') },
    </pre> <p>Calling force_to_string escapes your completions (unless your callback calls suppress_completion_escape itself), then calls suppress_completion_escape to ensure the final quote isn't mangled.</p> </dd>
</dl> <h2>INTERNALS</h2>
<p>These commands are internal to ShellUI. They are documented here only for completeness -- you should never need to call them.</p>
<dl> 
<dt>get_deep_command</dt> 
<dd>Looks up the supplied command line in a command hash. Follows all synonyms and subcommands. Returns undef if the command could not be found.  <pre>    my($cset, $cmd, $cname, $args) =
        $self-&gt;get_deep_command($self-&gt;commands(), $tokens);
    </pre> <p>This call takes two arguments:</p> </dd>
</dl> <dl> 
<dt>cset</dt> 
<dd>This is the command set to use. Pass $self-&gt;<b>commands()</b> unless you know exactly what you're doing.</dd> 
<dt>tokens</dt> 
<dd>This is the command line that the command should be read from. It is a reference to an array that has already been split on whitespace using Text::Shellwords::Cursor::parse_line.</dd>
</dl> <p>and it returns a list of 4 values:</p>
<dl> 
<dt>1.</dt> 
<dd>cset: the deepest command set found. Always returned.</dd> 
<dt>2.</dt> 
<dd>cmd: the command hash for the command. Undef if no command was found.</dd> 
<dt>3.</dt> 
<dd>cname: the full name of the command. This is an array of tokens, i.e. ('show', 'info'). Returns as deep as it could find commands even if the final command was not found.</dd> 
<dt>4.</dt> 
<dd>args: the command's arguments (all remaining tokens after the command is found).</dd>
</dl> 
<dl> 
<dt>get_cset_completions(cset)</dt> 
<dd>Returns a list of commands from the passed command set that are suitable for completing.</dd> 
<dt>call_args</dt> 
<dd>Given a command set, does the correct thing at this stage in the completion (a surprisingly nontrivial task thanks to ShellUI's flexibility). Called by <b>complete()</b>.</dd> 
<dt>complete</dt> 
<dd>This routine figures out the command set of the completion routine that needs to be called, then calls <b>call_args()</b>. It is called by completion_function. <p>You should override this routine if your application has custom completion needs (like non-trivial tokenizing, where you'll need to modify the cmpl data structure). If you override this routine, you will probably need to override call_cmd as well.</p> </dd> 
<dt>completion_function</dt> 
<dd>This is the entrypoint to the ReadLine completion callback. It sets up a bunch of data, then calls complete to calculate the actual completion. <p>To watch and debug the completion process, you can set $self-&gt;{debug_complete} to 2 (print tokenizing), 3 (print tokenizing and results) or 4 (print everything including the cmpl data structure).</p> <p>Youu should never need to call or override this function. If you do (but, trust me, you don't), set $self-&gt;{term}-&gt;Attribs-&gt;{completion_function} to point to your own routine.</p> <p>See the Term::ReadLine documentation for a description of the arguments.</p> </dd> 
<dt>get_cmd_summary(tokens, cset)</dt> 
<dd>Prints a one-line summary for the given command. Uses self-&gt;<b>commands()</b> if cset is not specified.</dd> 
<dt>get_cmd_help(tokens, cset)</dt> 
<dd>Prints the full help text for the given command. Uses self-&gt;<b>commands()</b> if cset is not specified.</dd> 
<dt>get_category_summary(name, cats)</dt> 
<dd>Prints a one-line summary for the named category in the category hash specified in cats.</dd> 
<dt>get_category_help(cat, cset)</dt> 
<dd>Returns a summary of the commands listed in cat. You must pass the command set that contains those commands in cset.</dd> 
<dt>get_all_cmd_summaries(cset)</dt> 
<dd>Pass it a command set, and it will return a string containing the summaries for each command in the set.</dd> 
<dt><b>load_history()</b></dt> 
<dd>If $self-&gt;{history_file} is set (see &quot;new&quot;), this will load all history from that file. Called by run on startup. If you don't use run, you will need to call this command manually.</dd> 
<dt><b>save_history()</b></dt> 
<dd>If $self-&gt;{history_file} is set (see &quot;new&quot;), this will save all history to that file. Called by run on shutdown. If you don't use run, you will need to call this command manually. <p>The history routines don't use ReadHistory and WriteHistory so they can be used even if other ReadLine libs are being used. save_history requires that the ReadLine lib supply a GetHistory call.</p> </dd> 
<dt>call_command(parms)</dt> 
<dd>Executes a command and returns the result. It takes a single argument: the parms data structure. <p>parms is a subset of the cmpl data structure (see the &quot;complete(cmpl)&quot; in complete routine for more). Briefly, it contains: cset, cmd, cname, args (see &quot;get_deep_command&quot;), tokens and rawline (the tokenized and untokenized command lines). See complete for full descriptions of these fields.</p> <p>This call should be overridden if you have exotic command processing needs. If you override this routine, you will probably need to override the complete routine too.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (c) 2003-2011 Scott Bronson, all rights reserved. This program is free software released under the MIT license.</p> <h2>AUTHORS</h2>
<p>Scott Bronson &lt;bronson@rinspin.com&gt; Lester Hightower &lt;hightowe@cpan.org&gt; Ryan Gies &lt;ryan@livesite.net&gt; Martin Kluge &lt;mk@elxsi.de&gt;</p>
