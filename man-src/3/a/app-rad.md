---
title: "App::Rad(3)"
name: "app-rad"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-rad/"
description: "App::Rad – Rapid (and easy!) creation of command line applications"
---

<p>App::Rad – Rapid (and easy!) creation of command line applications</p> <h2>VERSION</h2>
<p>Version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>This is your smallest working application (let's call it myapp.pl)
    use App::Rad;
    App::Rad-&gt;run();
That's it, your program already works and you can use it directly via the command line (try it!)
    [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    
    Available Commands:
        help    show syntax and available commands</code></pre><p>Next, start creating your own functions (e.g.) inside myapp.pl:</p><pre><code>    sub hello {
        return "Hello, World!";
    }</code></pre><p>And now your simple command line program myapp.pl has a 'hello' command!</p><pre><code>    [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    
    Available Commands:
        hello
        help    show syntax and available commands
   [user@host]$ ./myapp.pl hello
   Hello, World!</code></pre><p>You could easily add a customized help message for your command through the 'Help()' attribute:</p><pre><code>    sub hello 
    :Help(give a nice compliment)
    {
        return "Hello, World!";
    }</code></pre><p>And then, as expected:</p><pre><code>    [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    
    Available Commands:
        hello   give a nice compliment
        help    show syntax and available commands</code></pre><p>App::Rad also lets you expand your applications, providing a lot of flexibility for every command, with embedded help, argument and options parsing, configuration file, default behavior, and much more:</p><pre><code>    use App::Rad;
    App::Rad-&gt;run();
    sub setup {
        my $c = shift;
        $c-&gt;register_commands( {
                foo =&gt; 'expand your foo!',
                bar =&gt; 'have a drink! arguments: --drink=DRINK',
            });
    }
    sub foo {
        my $c = shift;
        $c-&gt;load_config('myapp.conf');
        return 'foo expanded to ' . baz() * $c-&gt;config-&gt;{'myfoo'};
    }
    # note that 'baz' was not registered as a command,
    # so it can't be called from the outside.
    sub baz { rand(10) }
    sub bar {
        my $c = shift;
        if ( $c-&gt;options-&gt;{'drink'} ) {
            return 'you asked for a ' . $c-&gt;options-&gt;{'drink'};
        }
        else {
            return 'you need to ask for a drink';
        }
    }</code></pre><p>You can try on the command line:</p><pre><code>   [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    
    Available Commands:
        bar     have a drink! arguments: --drink=DRINK
        foo     expand your foo!
        help    show syntax and available commands
   [user@host]$ ./myapp.pl bar --drink=martini
    you asked for a martini</code></pre><h2>WARNING</h2>
<p>This module is very young, likely to change in strange ways and to have some bugs (please report if you find any!). I will try to keep the API stable, but even that is subject to change (let me know if you find anything annoying or have a wishlist). You have been warned!</p> <h2>DESCRIPTION</h2>
<p>App::Rad aims to be a simple yet powerful framework for developing your command-line applications. It can easily transform your Perl <i>one-liners</i> into reusable subroutines than can be called directly by the user of your program.</p>
<p>It also tries to provide a handy interface for your common command-line tasks. <b>If you have a feature request to easen out your tasks even more, please drop me an email or a RT feature request.</b></p> <h3>Extending App::Rad - Plugins!</h3>
<p>App::Rad plugins can be loaded by naming them as arguments to the &quot;use App::Rad&quot; statement. Just ommit the &quot;App::Rad::Plugin&quot; prefix from the plugin name. For example:</p>

<pre>   use App::Rad  qw(My::Module);
</pre>
<p>will load the &quot;App::Rad::Plugin::My::Module&quot; plugin for you!</p>
<p>Developers are <b>strongly</b> encouraged to publish their App::Rad plugins under the &quot;App::Rad::Plugin&quot; namespace. But, if your plugin start with a name other than that, you can fully qualify the name by using an unary plus sign:</p>

<pre>  use App::Rad  qw(
          My::Module
          +Fully::Qualified::Plugin::Name
  );
</pre>
<p>Note that plugins are loaded in the order in which they appear.</p>
<p><b>Please refer to the actual plugin documentation for specific usage</b>. And check out App::Rad::Plugin if you want to create your own plugins.</p> <h2>INSTANTIATION</h2>
<p>These are the main execution calls for the application. In your App::Rad programs, the <b>*ONLY*</b> thing your script needs to actually (and actively) call is one of the instantiation (or dispatcher) methods. Leave all the rest to your subs. Currently, the only available dispatcher is <b>run()</b>:</p> <h3><b>run()</b></h3>
<p>You'll be able to access all of your program's commands directly through the command line, as shown in the synopsis.</p> <h2>BUILT-IN COMMANDS</h2>
<p>This module comes with the following default commands. You are free to override them as you see fit.</p> <h3>help</h3>
<p>Shows help information for your program. This built-in function displays the program name and all available commands (including the ones you added yourself) if a user types the 'help' command, or no command at all, or any command that does not exist (as they'd fall into the 'default' control function which (by default) calls 'help').</p>
<p>You can also display specific embedded help for your commands, either explicitly registering them with &quot;$c-&gt;register()&quot; or &quot;$c-&gt;register_commands()&quot; inside &quot;$c-&gt;setup()&quot; (see respective sections below) or with the <b>Help()</b> attribute:</p>

<pre>    use App::Rad;
    App::Rad-&gt;run();
    
    sub mycmd 
    :Help(display a nice welcome message) 
    {
        return &quot;Welcome!&quot;;
    }
</pre>
<p>the associated help text would go like this:</p>

<pre>    [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    Available Commands:
        help    show syntax and available commands
        mycmd   display a nice welcome message
</pre> <h2>OTHER BUILT IN COMMANDS (OPT-IN)</h2>
<p>The 'include' and 'exclude' commands below let the user include and exclude commands to your program and, as this might be dangerous when the user is not yourself, you have to opt-in on them:</p>

<pre>   use App::Rad qw(include);  # add the 'include' command
   use App::Rad qw(exclude);  # add the 'exclude' command
</pre>
<p>though you'll probably want to set them both:</p>

<pre>   use App::Rad qw(include exclude);
</pre> <h3>include <i>[command_name]</i> <i>-perl_params</i> <i>'your subroutine code'</i></h3>
<p>Includes the given subroutine into your program on-the-fly, just as you would writing it directly into your program.</p>
<p>Let's say you have your simple <i>'myapp.pl'</i> program that uses App::Rad sitting on your system quietly. One day, perhaps during your sysadmin's tasks, you create a really amazing one-liner to solve a really hairy problem, and want to keep it for posterity (reusability is always a good thing!).</p>
<p>For instance, to change a CSV file in place, adding a column on position #2 containing the line number, you might do something like this (this is merely illustrative, it's not actually the best way to do it):</p>

<pre>    $ perl -i -paF, -le 'splice @F,1,0,$.; $_=join &quot;,&quot;,@F' somesheet.csv
</pre>
<p>And you just found out that you might use this other times. What do you do? App::Rad to the rescue!</p>
<p>In the one-liner above, just switch <i>'perl'</i> to <i>'myapp.pl include SUBNAME'</i> and remove the trailing parameters (<i>somesheet.csv</i>):</p>

<pre>    $ myapp.pl include addcsvcol -i -paF, -le 'splice @F,1,0,$.; $_=join &quot;,&quot;,@F'
</pre>
<p>That's it! Now myapp.pl has the 'addcsvcol' command (granted, not the best name) and you can call it directly whenever you want:</p>

<pre>    $ myapp.pl addcsvcol somesheet.csv
</pre>
<p>App::Rad not only transforms and adjusts your one-liner so it can be used inside your program, but also automatically formats it with Perl::Tidy (if you have it). This is what the one-liner above would look like inside your program:</p>

<pre>    sub addcsvcol {
        my $c = shift;
    
        local ($^I) = &quot;&quot;;
        local ($/)  = &quot;\n&quot;;
        local ($\)  = &quot;\n&quot;;
      LINE: while ( defined( $_ = &lt;ARGV&gt; ) ) {
            chomp $_;
            our (@F) = split( /,/, $_, 0 );
            splice @F, 1, 0, $.;
            $_ = join( ',', @F );
        }
        continue {
            die &quot;-p destination: $!\n&quot; unless print $_;
        }
    }
</pre>
<p>With so many arguments (-i, -p, -a -F,, -l -e), this is about as bad as it gets. And still one might find this way easier to document and mantain than a crude one-liner stored in your ~/.bash_history or similar.</p>
<p><b>Note:</b> If you don't supply a name for your command, App::Rad will make one up for you (cmd1, cmd2, ...). But don't do that, as you'll have a hard time figuring out what that specific command does.</p>
<p><b>Another Note: App::Rad tries to adjust the command to its interface, but please keep in mind this module is still in its early stages so it's not guaranteed to work every time. *PLEASE* let me know via email or RT bug request if your one-liner was not correctly translated into an App::Rad command. Thanks!</b></p> <h3>exclude <i>command_name</i></h3>
<p>Removes the requested function from your program. Note that this will delete the actual code from your program, so be *extra* careful. It is strongly recommended that you do not use this command and either remove the subroutine yourself or add the function to your excluded list inside <i></i><b><i>setup()</i></b><i></i>.</p>
<p>Note that built-in commands such as 'help' cannot be removed via <i>exclude</i>. They have to be added to your excluded list inside <i></i><b><i>setup()</i></b><i></i>.</p> <h2>ROLLING YOUR OWN COMMANDS</h2>
<p>Creating a new command is as easy as writing any sub inside your program. Some names (&quot;setup&quot;, &quot;default&quot;, &quot;invalid&quot;, &quot;pre_process&quot;, &quot;post_process&quot; and &quot;teardown&quot;) are reserved for special purposes (see the <i>Control Functions</i> section of this document). App::Rad provides a nice interface for reading command line input and writing formatted output:</p> <h3>The Controller</h3>
<p>Every command (sub) you create receives the controller object &quot;$c&quot; (sometimes referred as &quot;$self&quot; in other projects) as an argument. The controller is the main interface to App::Rad and has several methods to easen your command manipulation and execution tasks.</p> <h3>Reading arguments</h3>
<p>When someone types in a command, she may pass some arguments to it. Those arguments can be accessed in four different ways, depending on what you want. This way it's up to you to control which and how many arguments (if at all) you want to receive and/or use. They are:</p>
<p><i></i><i>@ARGV</i><i></i></p>
<p>Perl's @ARGV array has all the arguments passed to your command, without the command name (use &quot;$c-&gt;cmd&quot; for this) and without any processing (even if you explicitly use &quot;$c-&gt;getopt&quot;, which will change $c-&gt;argv instead, see below). Since the command itself won't be in the @ARGV parameters, you can use it in each command as if they were stand-alone programs.</p>
<p><i></i><i>$c</i><i>-&gt;options</i></p>
<p>App::Rad lets you automatically retrieve any POSIX syntax command line options (<i>getopt-style</i>) passed to your command via the $c-&gt;options method. This method returns a hash reference with keys as given parameters and values as... well... values. The 'options' method automatically supports two simple argument structures:</p>
<p>Extended (long) option. Translates &quot;--parameter or --parameter=value&quot; into &quot;$c-&gt;options-&gt;{parameter}&quot;. If no value is supplied, it will be set to 1.</p>
<p>Single-letter option. Translates &quot;-p&quot; into &quot;$c-&gt;options-&gt;{p}&quot;.</p>
<p>Single-letter options can be nested together, so &quot;-abc&quot; will be parsed into &quot;$c-&gt;options-&gt;{a}&quot;, &quot;$c-&gt;options-&gt;{b}&quot; and &quot;$c-&gt;options{c}&quot;, while &quot;--abc&quot; will be parsed into &quot;$c-&gt;options-&gt;{abc}&quot;. We could, for instance, create a dice-rolling command like this:</p>

<pre>    sub roll {
        my $c = shift;
        my $value = 0;
        for ( 1..$c-&gt;options-&gt;{'times'} ) {
            $value += ( int(rand ($c-&gt;options-&gt;{'faces'}) + 1));
        }
        return $value;
    }
</pre>
<p>And now you can call your 'roll' command like:</p>

<pre>    [user@host]$ ./myapp.pl roll --faces=6 --times=2
</pre>
<p>Note that App::Rad does not control which arguments can or cannot be passed: they are all parsed into &quot;$c-&gt;options&quot; and it's up to you to use whichever you want. For a more advanced use and control, see the &quot;$c-&gt;getopt&quot; method below.</p>
<p>Also note that single-letter options will be set to 1. However, if a user types them more than once, the value will be incremented accordingly. For example, if a user calls your program like so:</p>

<pre>   [user@host]$ ./myapp.pl some_command -vvv
</pre>
<p>or</p>

<pre>   [user@host]$ ./myapp.pl some_command -v -v -v
</pre>
<p>then, in both cases, &quot;$c-&gt;options-&gt;{v}&quot; will be set to 3. This will let you easily keep track of how many times any given option was chosen, and still let you just check for definedness if you don't care about that.</p>
<p><i></i><i>$c</i><i>-&gt;argv</i></p>
<p>The array reference &quot;$c-&gt;argv&quot; contains every argument passed to your command that have <b>not</b> been parsed into &quot;$c-&gt;options&quot;. This is usually a list of every provided argument that didn't start with a dash (-), unless you've called &quot;$c-&gt;getopt&quot; and used something like 'param=s' (again, see below).</p>
<p><i></i><i>$c</i><i>-&gt;getopt (Advanced Getopt usage)</i></p>
<p>App::Rad is also smoothly integrated with Getopt::Long, so you can have even more flexibility and power while parsing your command's arguments, such as aliases and types. Call the &quot;$c-&gt;getopt()&quot; method anytime inside your commands (or just once in your &quot;pre_process&quot; function to always have the same interface) passing a simple array with your options, and refer back to $c-&gt;options to see them. For instance:</p>

<pre>    sub roll {
        my $c = shift;
        $c-&gt;getopt( 'faces|f=i', 'times|t=i' )
            or $c-&gt;execute('usage') and return undef;
        # and now you have $c-&gt;options-&gt;{'faces'} 
        # and $c-&gt;options-&gt;{'times'} just like above.
    }
</pre>
<p>This becomes very handy for complex or feature-rich commands. Please refer to the Getopt::Long module for more usage examples.</p>
<p><b>So, in order to manipulate and use any arguments, remember:</b></p>
<ul> <li>The given command name does not appear in the argument list;</li> <li>All given arguments are in @ARGV</li> <li>Automatically processed arguments are in &quot;$c-&gt;options&quot;</li> <li>Non-processed arguments (the ones &quot;$c-&gt;options&quot; didn't catch) are in $c-&gt;argv</li> <li>You can use &quot;$c-&gt;getopt&quot; to have &quot;Getopt::Long&quot; parse your arguments (it will <b>not</b> change @ARGV)</li>
</ul> <h3>Sharing Data: &quot;$c-&gt;stash&quot;</h3>
<p>The &quot;stash&quot; is a universal hash for storing data among your Commands:</p>

<pre>    $c-&gt;stash-&gt;{foo} = 'bar';
    $c-&gt;stash-&gt;{herculoids} = [ qw(igoo tundro zok gloop gleep) ];
    $c-&gt;stash-&gt;{application} = { name =&gt; 'My Application' };
</pre>
<p>You can use it for more granularity and control over your program. For instance, you can email the output of a command if (and only if) something happened:</p>

<pre>    sub command {
        my $c = shift;
        my $ret = do_something();
        if ( $ret =~ /critical error/ ) {
            $c-&gt;stash-&gt;{mail} = 1;
        }
        return $ret;
    }
    sub post_process {
        my $c = shift;
        if ( $c-&gt;stash-&gt;{mail} ) {
            # send email alert...
        }
        else {
            print $c-&gt;output . &quot;\n&quot;;
        }
    }
</pre> <h3>Returning output</h3>
<p>Once you're through, return whatever you want to give as output for your command:</p>

<pre>    my $ret = &quot;Here's the list: &quot;;
    $ret .= join ', ', 1..5;
    return $ret;
    
    # this prints &quot;Here's the list: 1, 2, 3, 4, 5&quot;
</pre>
<p>App::Rad lets you post-process the returned value of every command, so refrain from printing to STDOUT directly whenever possible as it will give much more power to your programs. See the <i></i><b><i>post_process()</i></b><i></i> control function further below in this document.</p> <h2>HELPER METHODS</h2>
<p>App::Rad's controller comes with several methods to help you manage your application easily. <b>If you can think of any other useful command that is not here, please drop me a line or RT request</b>.</p> <h3>$c-&gt;execute( <i>COMMAND_NAME</i> )</h3>
<p>Runs the given command. If no command is given, runs the one stored in &quot;$c-&gt;cmd&quot;. If the command does not exist, the 'default' command is ran instead. Each <i></i><b><i>execute()</i></b><i></i> call also invokes pre_process and post_process, so you can easily manipulate income and outcome of every command.</p> <h3>$c-&gt;cmd</h3>
<p>Returns a string containing the name of the command (that is, the first argument of your program), that will be called right after pre_process.</p>
<p><i></i><i>$c</i><i>-&gt;command</i></p>
<p>Alias for &quot;$c-&gt;cmd&quot;. This longer form is discouraged and may be removed in future versions, as one may confuse it with the &quot;$c-&gt;commands()&quot; method, explained below. You have been warned.</p> <h3>$c-&gt;<b>commands()</b></h3>
<p>Returns a list of available commands (<i>functions</i>) inside your program</p> <h3>$c-&gt;is_command ( <i>COMMAND_NAME</i> )</h3>
<p>Returns 1 (true) if the given <i>COMMAND_NAME</i> is available, 0 (false) otherwise.</p> <h3>$c-&gt;<b>create_command_name()</b></h3>
<p>Returns a valid name for a command (i.e. a name slot that's not been used by your program). This goes in the form of 'cmd1', 'cmd2', etc., so don't use unless you absolutely have to. App::Rad, for instance, uses this whenever you try to <i>include</i> (see below) a new command but do not supply a name for it.</p> <h3>$c-&gt;load_config( <i>FILE (FILE2, FILE3, ...)</i> )</h3>
<p>This method lets you easily load into your program one or more configuration files written like this:</p>

<pre>    # comments and blank lines are discarded
    key1 value1
    key2:value2
    key3=value3
    key5           # stand-alone attribute (and inline-comment)
</pre> <h3>$c-&gt;config</h3>
<p>Returns a hash reference with any loaded config values (see &quot;$c-&gt;load_config()&quot; above).</p> <h3>$c-&gt;register ( <i>NAME</i>, <i>CODEREF</i> [, <i>INLINE_HELP</i> ])</h3>
<p>Registers a coderef as a callable command. Note that you don't have to call this in order to register a sub inside your program as a command, <b>run()</b> will already do this for you - and if you don't want some subroutines to be issued as commands you can always use &quot;$c-&gt;register_commands()&quot; (note the plural) inside <b>setup()</b>. This is just an interface to dinamically include commands in your programs. The function returns the command name in case of success, undef otherwise.</p>
<p>It is also very useful for creating aliases for your commands:</p>

<pre>    sub setup {
        my $c = shift;
        $c-&gt;register_commands();
        $c-&gt;register('myalias', \&amp;command);
    }
    sub command { return &quot;Hi!&quot; }
</pre>
<p>and, on the command line:</p>

<pre>    [user@host]$ ./myapp.pl command
    Hi!
    [user@host]@ ./myapp.pl myalias
    Hi!
</pre>
<p>The last parameter is optional and lets you add inline help to your command:</p>

<pre>    $c-&gt;register('cmd_name', \&amp;cmd_func, 'display secret of life');
</pre>
<p><i></i><i>$c</i><i>-&gt;register_command ( </i><i>NAME</i><i>, </i><i>CODEREF</i><i> [, </i><i>INLINE_HELP</i><i> ] )</i></p>
<p>Longer alias for &quot;$c-&gt;register()&quot;. It's use is disencouraged as one may confuse it with &quot;register_commands&quot; (note the plural) below. Plus you type more :) As such, this method may be removed in future versions. You have been warned!</p> <h3>$c-&gt;<b>register_commands()</b></h3>
<p>This method, usually called during <b>setup()</b>, tells App::Rad to register subroutines as valid commands. If called without any parameters, it will register <b>all</b> subroutines in your main program as valid commands (note that the default behavior of App::Rad is to ignore subroutines starting with an underscore '_'). You can easily change this behavior using some of the options below:</p>
<p><i>Adding single commands</i></p>

<pre>    $c-&gt;register_commands( qw/foo bar baz/ );
</pre>
<p>The code above will register <b>only</b> the subs &quot;foo&quot;, &quot;bar&quot; and &quot;baz&quot; as commands. Other subroutines will <b>not</b> be valid commands, so they can be used as internal subs for your program. You can change this behavior with the bundled options - see 'Adding several commands' and 'Putting it all together' below.</p>
<p><i>Adding single commands (with inline help)</i></p>

<pre>    $c-&gt;register_commands(
            {
                dos2unix =&gt; 'convert text files from DOS to Unix format',
                unix2dos =&gt; 'convert text files from Unix to DOS format',
            }
    );
</pre>
<p>You can pass a hash reference containing commands as keys and a small help string as their values. The code above will register <b>only</b> the subs &quot;dos2unix&quot; and &quot;unix2dos&quot;, and the default help for your program will become something like this:</p>

<pre>    [user@host]$ ./myapp.pl
    Usage: myapp.pl command [arguments]
    
    Available Commands:
        dos2unix    convert text files from DOS to Unix format
        help        show syntax and available commands
        unix2dos    convert text files from Unix to DOS format
</pre>
<p><i>Adding several commands</i></p>
<p>You can pass a hash reference as an argument, letting you choose which subroutines to add as commands. The following keys may be used (note the dash preceding each key):</p>
<ul> <li>&quot;-ignore_prefix&quot;: subroutine names starting with the given string won't be added as commands</li> <li>&quot;-ignore_suffix&quot;: subroutine names ending with the given string won't be added as commands</li> <li>&quot;-ignore_regexp&quot;: subroutine names matching the given regular expression (as a string) won't be added as commands</li>
</ul>
<p>For example:</p>

<pre>    use App::Rad;
    App::Rad-&gt;run();
    sub setup { 
        my $c = shift; 
        $c-&gt;register_commands( { -ignore_prefix =&gt; '_' } );
    }
    sub foo  {}  # will become a command
    sub bar  {}  # will become a command
    sub _baz {}  # will *NOT* become a command
</pre>
<p>This way you can easily segregate between commands and helper functions, making your code even more reusable without jeopardizing the command line interface (As of version 1.04, ignoring commands with underscore '_' prefixes is also the default App::Rad behavior).</p>
<p><i>Putting it all together</i></p>
<p>You can combine some of the options above to have even more flexibility:</p>

<pre>    $c-&gt;register_commands(
            'foo',
            { -ignore_suffix =&gt; 'foo' },
            { bar =&gt; 'all your command line are belong to us' },
    );
</pre>
<p>The code above will register as commands all subs with names <b>not</b> ending in 'foo', but it <b>will</b> register the 'foo' sub as well. It will also give the 'bar' command the help string. This behavior is handy for registering several commands and having a few exceptions, or to add your commands and only have inline help for a few of them (as you see fit).</p>
<p>You don't have to worry about the order of your elements passed, App::Rad will figure them out for you in a DWIM fashion.</p>

<pre>    # this does the same as the code above
    $c-&gt;register_commands(
            { bar =&gt; 'all your command line are belong to us' },
            'foo',
            { -ignore_suffix =&gt; 'foo' },
    );
</pre>
<p>You can even bundle the hash reference to include your &quot;cmd =&gt; help&quot; and special keys:</p>

<pre>    # this behaves the same way as the code above:
    $c-&gt;register_commands(
        'foo',
        { 
            -ignore_suffix =&gt; 'foo',
            bar =&gt; 'all your command line are belong to us',
        }
    );
</pre> <h3>$c-&gt;unregister_command ( <i>NAME</i> )</h3>
<p>Longer alias for &quot;$c-&gt;unregister()&quot;. The use of the shorter form is encouraged, and this alias may be removed in future versions. You have been warned.</p>
<p><i></i><i>$c</i><i>-&gt;unregister ( </i><i>NAME</i><i> )</i></p>
<p>Unregisters a given command name so it's not available anymore. Note that the subroutine will still be there to be called from inside your program - it just won't be accessible via command line anymore.</p> <h3>$c-&gt;debug( <i>MESSAGE</i> )</h3>
<p>Will print the given message on screen only if the debug flag is enabled:</p>

<pre>    use App::Rad  qw( debug );
</pre>
<p>Note that, if debug is enabled, App::Rad itself will print several debug messages stating its current flow, so you can easily find out where everything is happening.</p> <h3>$c-&gt;<b>plugins()</b></h3>
<p>Returns a list of all loaded plugins, in the order in which they were loaded.</p> <h3>$c-&gt;load_plugin( <i>PLUGIN NAME</i> )</h3>
<p>This method will dinamically load the given plugin. The plugin needs to be under the &quot;App::Rad::Plugin&quot; namespace, and the name should be relative to this path (i.e. $c-&gt;load_plugin('MyPlugin') will try to load 'App::Rad::Plugin::MyPlugin'). If you want to load a plugin by its fully qualified name, you need to prepend a plus sign to the name ('+Fully::Qualified::Plugin::Name'). <b>This is an internal method</b> and you really should refrain from using it. Instead, plugins should be loaded as parameters to the &quot;use App::Rad&quot; statement, as explained above.</p> <h2>CONTROL FUNCTIONS (to possibly override)</h2>
<p>App::Rad implements some control functions which are expected to be overridden by implementing them in your program. They are as follows:</p> <h3><b>setup()</b></h3>
<p>This function is responsible for setting up what your program can and cannot do, plus everything you need to set before actually running any command (connecting to a database or host, check and validate things, download a document, whatever). Note that, if you override <b>setup()</b>, you <b>*must*</b> call &quot;$c-&gt;register_commands()&quot; or at least &quot;$c-&gt;register()&quot; so your subs are classified as valid commands (check $c-&gt;<b>register_commands()</b> above for more information).</p>
<p>Another interesting thing you can do with setup is to manipulate the command list. For instance, you may want to be able to use the &quot;include&quot; and &quot;exclude&quot; commands, but not let them available for all users. So instead of writing:</p>

<pre>    use App::Rad qw(include exclude);
    App::Rad-&gt;run();
</pre>
<p>you can write something like this:</p>

<pre>    use App::Rad;
    App::Rad-&gt;run();
    sub setup {
        my $c = shift;
        $c-&gt;register_commands();
        # EUID is 'root'
        if ( $&gt; == 0 ) {
            $c-&gt;register('include', \&amp;App::Rad::include);
            $c-&gt;register('exclude', \&amp;App::Rad::exclude);
        }
    }
</pre>
<p>to get something like this:</p>

<pre>    [user@host]$ myapp.pl help
    Usage: myapp.pl command [arguments]
    Available Commands:
       help
    [user@host]$ sudo myapp.pl help
    Usage: myapp.pl command [arguments]
    Available Commands:
       exclude
       help
       include
</pre> <h3><b>default()</b></h3>
<p>If no command is given to your application, it will fall in here. Please note that invalid (non-existant) command will fall here too, but you can change this behavior with the <b>invalid()</b> function below (although usually you don't want to).</p>
<p>Default's default (grin) is just an alias for the help command.</p>

<pre>    sub default {
        my $c = shift;
        # will fall here if the given
        # command isn't valid.
    }
</pre>
<p>You are free (and encouraged) to change the default behavior to whatever you want. This is rather useful for when your program will only do one thing, and as such it receives only parameters instead of command names. In those cases, use the &quot;&quot;default()&quot;&quot; sub as your main program's sub and parse the parameters with &quot;$c-&gt;argv&quot; and &quot;$c-&gt;getopt&quot; as you would in any other command.</p> <h3><b>invalid()</b></h3>
<p>This is a special function to provide even more flexibility while creating your command line applications. This is called when the user requests a command that does not exist. The built-in &quot;invalid()&quot; will simply redirect itself to &quot;default()&quot; (see above), so usually you just have to worry about this when you want to differentiate between &quot;no command given&quot; (with or without getopt-like arguments) and &quot;invalid command given&quot; (with or without getopt-like arguments).</p> <h3><b>teardown()</b></h3>
<p>If implemented, this function is called automatically after your application runs. It can be used to clean up after your operations, removing temporary files, disconnecting a database connection established in the setup function, logging, sending data over a network, or even storing state information via Storable or whatever.</p> <h3><b>pre_process()</b></h3>
<p>If implemented, this function is called automatically right before the actual wanted command is called. This way you have an optional pre-run hook, which permits functionality to be added, such as preventing some commands to be run from a specific uid (e.g. <i>root</i>):</p>

<pre>    sub pre_process {
        my $c = shift;
        if ( $c-&gt;cmd eq 'some_command' and $&gt; != 0 ) {
            $c-&gt;cmd = 'default'; # or some standard error message
        }
    }
</pre> <h3><b>post_process()</b></h3>
<p>If implemented, this function is called automatically right after the requested function returned. It receives the Controller object right after a given command has been executed (and hopefully with some output returned), so you can manipulate it at will. In fact, the default &quot;post_process&quot; function is as goes:</p>

<pre>    sub post_process {
        my $c = shift;
        if ( $c-&gt;output() ) {
            print $c-&gt;output() . &quot;\n&quot;;
        }
    }
</pre>
<p>You can override this function to include a default header/footer for your programs (either a label or perhaps a &quot;Content-type: &quot; string), parse the output in any ways you see fit (CPAN is your friend, as usual), etc.</p> <h2>IMPORTANT NOTE ON PRINTING INSIDE YOUR COMMANDS</h2>
<p><b>The </b><b>post_process()</b><b> function above is why your application should *NEVER* print to STDOUT</b>. Using <i>print</i> (or <i>say</i>, in 5.10) to send output to STDOUT is exclusively the domain of the <b>post_process()</b> function. Breaking this rule is a common source of errors. If you want your functions to be interactive (for instance) and print everything themselves, you should disable post-processing in <b>setup()</b>, or create an empty post_process function or make your functions return <i>undef</i> (so <i></i><b><i>post_process()</i></b><i></i> will only add a blank line to the output).</p> <h2>DIAGNOSTICS</h2>
<p>If you see a '1' printed on the screen after a command is issued, it's probably because that command is returning a &quot;true&quot; value instead of an output string. If you don't want to return the command output for post processing(you'll loose some nice features, though) you can return undef or make <b>post_process()</b> empty.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>App::Rad requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>App::Rad depends only on 5.8 core modules (Carp for errors, Getopt::Long for &quot;$c-&gt;getopt&quot;, Attribute::Handlers for &quot;help&quot; and O/B::Deparse for the &quot;include&quot; command).</p>
<p>If you have Perl::Tidy installed, the &quot;include&quot; command will tidy up your code before inclusion.</p>
<p>The test suite depends on Test::More, FindBin and File::Temp, also core modules.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-app-easy at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/garu/ReportBug.html?Queue=App-Rad&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc App::Rad
</pre>
<p>Although this Module comes without any warraties whatsoever (see DISCLAIMER below), I try really hard to provide some quality assurance for the users. This means I not only try to close all reported bugs in the minimum amount of time but I also try to find some on my own.</p>
<p>This version of App::Rad comes with 183 tests and I keep my eye constantly on CPAN Testers &lt;http://www.cpantesters.org/show/App-Rad.html&gt; to ensure it passes all of them, in all platforms. You can send me your own App::Rad tests if you feel I'm missing something and I'll hapilly add them to the distribution.</p>
<p>Since I take user's feedback very seriously, I really hope you send me any wishlist/TODO you'd like App::Rad to have (please try to send them via RT so other people can give their own suggestions).</p>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/garu/Bugs.html?Dist=App-Rad&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/App-Rad&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/App-Rad&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/App-Rad&gt;</p> </li>
</ul> <h3>IRC</h3>
<pre>   #app-rad  on irc.perl.org
</pre> <h2>TODO</h2>
<p>This is a small list of features I plan to add in the near future (in no particular order). Feel free to contribute with your wishlist and comentaries!</p>
<ul> <li>Shell-like environment</li> <li>Loadable commands (in an external container file)</li> <li>Modularized commands (similar to App::Cmd::Commands ?)</li> <li>app-starter</li> <li>command inclusion by prefix, suffix and regexp (feature request by fco)</li> <li>command inclusion and exclusion also by attributes</li> <li>some extra integration, maybe IPC::Cmd and IO::Prompt</li>
</ul> <h2>AUTHOR</h2>
<p>Breno G. de Oliveira, &quot;&lt;garu at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>(in alphabetical order)</p>
<p>Ben Hengst</p>
<p>Fernando Correa</p>
<p>Flavio Glock</p>
<p>Thanks to everyone for contributing! Please let me know if I've skipped your name by accident.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was inspired by Kenichi Ishigaki's presentation <i>&quot;Web is not the only one that requires frameworks&quot;</i> during YAPC::Asia::2008 and the modules it exposed (mainly App::Cmd and App::CLI).</p>
<p>Also, many thanks to CGI::App(now Titanium)'s Mark Stosberg and all the Catalyst developers, as some of App::Rad's functionality was taken from those (web) frameworks.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Breno G. de Oliveira &quot;&lt;garu at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
