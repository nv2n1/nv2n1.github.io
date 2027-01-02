---
title: "CLI::Framework::Tutorial(3)"
name: "cli-framework-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework-tutorial/"
description: "CLI::Framework::Tutorial – \"HOWTO\" develop CLIF applications using best practices"
---

<p>CLI::Framework::Tutorial – &quot;HOWTO&quot; develop CLIF applications using best practices</p> <h2>CLIF DOCUMENTATION</h2>
<p>This is a guide to developing CLIF applications. It is a supplement to the documentation in CLI::Framework, CLI::Framework::Application and CLI::Framework::Command, which have more thorough coverage of some finer points.</p>
<p>It is suggested that new users start by reading this document, then use the other documentation for reference as necessary.</p> <h2>INTRODUCTION</h2>
<p>Developers have been reluctantly writing ad-hoc, disposable scripts for too long or struggling to decide how not to do so. There is a better alternative.</p>
<p>The CLI::Framework documentation enumerates many advantages to using CLIF instead of writing yet-another-getopt-based-script. CLIF comes with a lot of documentation, but don't take that to mean that using CLIF is complicated. CLIF apps with simple needs are very easy to build. Apps with complex needs are a bit more work, but much easier to build (and far easier to test and maintain) than doing that work from scratch.</p>
<p>This document will first demonstrate a very simple CLIF application. Next, a complete application will be shown to demonstrate more advanced CLIF features.</p>
<p>Think of a typical command-line script. It needs to parse command-line options and arguments, check that any required external resources (files, databases, etc.) are available, fail nicely if something is missing or inconsistent, then do something application-specific that depends on the options, arguments, and external resources.</p>
<p>What happens when new scripts are created to do something similar? All too often, they end up with different option names for conceptually the same purpose. It is common for functionality needed by several scripts to be duplicated in each similar script. This rapidly gets out of hand, becoming a maintenance frustration. Your team members are not &quot;on the same page&quot; and new people learning your tools must have lengthy, verbal, one-on-one code tours.</p>
<p>Instead, a set of related scripts could be combined into a CLIF application. Consistent naming conventions and sharing of common code is naturally encouraged. The commands are easy to test. New commands can be added with ease.</p> <h2>FROM P.O.S. TO CLIF IN A FEW EASY STEPS</h2>
<p>A &quot;P.O.S.&quot; is a &quot;Plain Old Script.&quot; This section shows you how to reform an old P.O.S., creating a shiny new CLIF application!</p>
<p>Please see working code for this example included with the &quot;CLI::Framework&quot; distribution (<i>examples/demo-simple.pl</i>).</p>
<p>This example demonstrates the following features:</p>
<ul> <li>inline application definition</li> <li>basics (app, commands, command options and args)</li> <li>the relationship between plain scripts and CLIF applications (including how to convert between them)</li>
</ul>
<p>To understand CLIF commands, imagine converting a legacy script to a CLIF application. First, create a Perl class that inherits from CLI::Framework::Command. Place the main body of the script in a &quot;run()&quot; method. Add the functions that the script defines, if any.</p>

<pre>    # Your Command subclass...
    package Converted::Script::Command::LegacyScript;
    use base qw( CLI::Framework::Command );
    # main body of former script goes inside run():
    sub run { ... }
</pre>
<p>Next, create a Perl class (creating a separate package file for the class is totally optional) that inherits from CLI::Framework::Application (or you can use &quot;CLI::Framework&quot; as a shorthand) and define a method, &quot;command_map()&quot;, that links command names with classes that implement the commands:</p>

<pre>    # Your Application class...
    package Converted::Script;
    use base qw( CLI::Framework );
    sub command_map {
        'legacy-script' =&gt; 'Converted::Script::Command::LegacyScript',
    }
</pre>
<p>The code that provides a friendly usage message (if the legacy script provided one) can be replaced by defining the &quot;usage_text&quot; method:</p>

<pre>    sub usage_text {
        qq{
        $0 [--verbose|v] [--help|h]: how to use this application...
        }
    }
</pre>
<p>Back in your Command subclass, the option/argument processing code will be replaced with a method defining what options will be recognized (the data structure to be returned is exactly as documented in Getopt::Long::Descriptive):</p>

<pre>    sub option_spec {
        [ 'help|h'      =&gt; 'show help' ],
        [ 'verbose|v'   =&gt; 'be verbose' ],
    }
</pre>
<p>...and that's all it takes to convert a simple script to a CLIF app. This contrived example demonstrates the mechanics, but let me point out a few advantages (see DESIGN GOALS AND FEATURES for the long list):</p>
<dl> 
<dt>Clear division of responsibilities</dt> 
<dd>Using packages, subroutines, and separate files (if desired), CLIF apps follow established convention and provide a new pattern for creating tools.</dd> 
<dt>Easy to test</dt> 
<dd>Now that functional units of code are subroutines in packages, you can unit test each component independently.</dd> 
<dt>Easy to maintain</dt> 
<dd>Instead of puzzling over a several-thousand-line script, maintaining a CLIF application is like maintaining any other well-engineered application code.</dd> 
<dt>Easy to extend</dt> 
<dd>Related tools frequently occur in groups. Instead of awkwardly forcing loosely-related behaviors into the same script, CLIF makes it easy to add additional commands in a modular way.</dd>
</dl> <h2>WHEN <b>NOT</b> TO USE CLIF</h2>
<p>CLIF could be used for the simplest of needs, but it may be overkill in very simple situations.</p>
<p>You may want to avoid CLIF for very basic scripts that have a single behavior and are completely independent from other such tools. However, if there's a chance that the scripts might grow to become more complex or if you would simply like a pattern to follow, it may still be worth considering.</p> <h2>CONCEPTS AND DEFINITIONS</h2>
<p>See CONCEPTS AND DEFINITIONS.</p> <h2>UNDERSTANDING THE APPLICATION RUN SEQUENCE</h2>
<p>See APPLICATION RUN SEQUENCE.</p>
<p><b>Understanding this is important to building more complex apps</b>. You need, at the least, to understand how CLIF differentiates between options and arguments that are meant for the application itself and those options and arguments that are meant for individual commands.</p>
<p>The following examples demonstrate the alternative command request forms. Note that in all cases, any number of (sub)command options and arguments can be passed (these examples show only one of each for brevity).</p>
<p>FORM #1 (without subcommands) -- command requests that involve NO subcommands take the following form:</p>

<pre>    &lt;app&gt; [--app-opt] &lt;cmd&gt; [--cmd-opt] [cmd-arg] ...
</pre>
<p>(notice how the position of options and arguments determines whether they are meant for the application as a whole or for the specific command).</p>
<p>FORM #2 (with subcommands) -- Command requests that involve A SINGLE subcommand take this form:</p>

<pre>    &lt;app&gt; [--app-opt] &lt;cmd&gt; [--cmd-opt] &lt;subcmd&gt; [--subcmd-opt] [subcmd-arg] ...
</pre>
<p>Command requests that involve MULTIPLE subcommands follow the same form:</p>

<pre>    &lt;app&gt; [--app-opt] &lt;cmd&gt; [--cmd-opt] &lt;subcmd1&gt; [--subcmd1-opt] &lt;subcmd2&gt; [--subcmd2-opt] [subcmd2-arg] ...
</pre>
<p>(notice that the final arguments apply to the final subcommand. The only command that can receive arguments is the final subcommand).</p> <h2>A MORE INVOLVED EXAMPLE</h2>
<p>Please see working code for this example included with the &quot;CLI::Framework&quot; distribution (<i>examples/queue</i>).</p>
<p>The next example demonstrates the following features:</p>
<ul> <li>inline application definition</li> <li>basics (app, commands, command options and args)</li> <li>subcommands</li> <li>validation of application and command arguments</li> <li>interactive mode and non-interactive mode</li>
</ul>
<p>Suppose we need to write a command-line application that provides an interface to a queue. Strings can be added to or removed from the queue, queue contents can be displayed, and queue &quot;properties&quot; can be set to restrict the contents added to the queue. The interface should work interactively.</p>
<p>The following usage demonstrates the desired behavior:</p>

<pre>    [somebody@somewhere]$ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile console
    # ---- interactive mode ----
    1) dequeue
    2) cmd-list
    3) enqueue
    4) print
    5) alias
    6) property
    &gt; help enqueue
    enqueue [--tag=&lt;tag1&gt; [--tag=&lt;tag2&gt; [...] ] ] &lt;item1&gt; [&lt;item2&gt; ...  &lt;itemN&gt;]: add item(s) to queue
    &gt; enqueue --tag=x &quot;something&quot;
    &gt; property set --evens
    &gt; e 1 21 514 937 18
</pre>
<p>The working example in <i>examples/queue</i> accomplishes this goal in a single inline application containing the Application class and multiple Command Classes.</p>
<p>This application is created in fundamentally the same way as the simple one presented earlier. It uses more commands, more Application class/Command Class hooks, and subcommands. The code is much longer but almost all of it is for business logic -- very little additional CLIF-specific code is needed.</p>
<p>The example code shows how various commands can be managed by an Application subclass. The code is commented thoroughly to explain the various hooks that are available for Application class and Command Classes.</p>
<p>Of course, CLIF applications can always be used in non-interactive mode:</p>

<pre>    # ---- non-interactive mode ----
    $ examples/queue --qout=/tmp/qfile enqueue 'first'
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile enqueue --tag=x --tag=y 'second'
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile property list
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile property set --evens
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile property list
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile enqueue 17
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile enqueue 4
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile enqueue 2
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile dequeue
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile dequeue
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile dequeue
    $ examples/queue --qin=/tmp/qfile --qout=/tmp/qfile enqueue 3
    $ examples/queue --qin=/tmp/qfile print
</pre> <h2>PLANNING A COMPLEX CLIF APPLICATION</h2>
<p>Little additional thought (beyond that needed for business logic) is required to create a basic CLIF app -- the strategy explained in &quot;FROM P.O.S. TO CLIF IN A FEW EASY STEPS&quot; demonstrates how CLIF differs from a &quot;Plain Old Script&quot;.</p>
<p>A more sophisticated command line application will benefit from a wider variety of the features CLIF provides. The extra features are easy to use, but the additional complexity warrants careful planning.</p>
<p>After the initial learning curve, applying interface design principles and implementing business rules will become the only challenging aspects to developing your CLIF applications. This is as it should be -- the framework handles application-independent aspects, leaving you to focus on the unique features of your application.</p>
<p>Here are some considerations:</p>
<dl> 
<dt>Basic interface</dt> 

</dl> <dl> 
<dt>What commands and subcommands should be available?</dt> 
 
<dt>What options and arguments will they support?</dt> 
 
<dt>What kind of validation should be done on the provided command requests?</dt> 
 
<dt>Which built-in commands will be used?</dt> 
 
<dt>Will an interactive mode be provided?</dt> 
 
<dt>If so, will a custom menu be created?</dt> 
 
<dt>Do any commands need to directly access or modify the application itself or the other commands (these will be metacommands)?</dt> 

</dl> 
<dl> 
<dt>High-level code layout</dt> 
<dd>Which components of the application will be defined in their own package files? Which will be defined inline?</dd> 
<dt>Separation of concerns using MVC strategy</dt> 
<dd>How will the model be separated from the rest of the application? What about the view?</dd> 
<dt>Data sharing between application and commands</dt> 
<dd>What data will data be shared between the application and the commands? Will this be arranged by using the cache, using a Command superclass (a generic command class that all of your commands inherit from), or by some other means?</dd>
</dl>
<p>Read on for possible answers to some of these questions.</p> <h2>HOW CAN I ...?</h2>
<p>This section briefly highlights how CLIF could be used to support various common goals. Even if your particular situation does not appear here, reading this short section will give you an understanding of how CLIF could be set up to support novel cases.</p> <h3>How can I quickly create a very simple application?</h3>
<p>For a demonstration of how to create a very simple CLIF app, see &quot;FROM P.O.S. TO CLIF IN A FEW EASY STEPS&quot;. CLIF applications require, at the minimum:</p>
<ul> <li>An Application class that inherits from CLI::Framework::Application (or &quot;CLI::Framework&quot;). For anything useful to happen, it should override the &quot;command_map()&quot; hook and include a new command.</li> <li>A Command Class that inherits from CLI::Framework::Command. It should override the &quot;run()&quot; hook (or have a subcommand that overrides &quot;run()&quot;).</li> <li>An Application Script that calls the &quot;run()&quot; method in your application.</li>
</ul>
<p>These can all be defined in one file or each class can be placed in a separate file. Do whatever works best for your particular needs.</p> <h3>How can I add an interactive mode to my application?</h3>
<p>The built-in console command can be used to enable your application to run interactively. To do this, simply add the built-in command CLI::Framework::Command::Console to the command_map in your Application class.</p> <h3>How can I include logging in my application?</h3>
<p>In your Application class, define &quot;init()&quot; to initialize your logging object and save the resulting object in the cache, where the object will be available to your application and command objects.</p> <h3>How can I include database connectivity in my application?</h3>
<p>In your Application class, define &quot;init()&quot; to connect to your database and save the resulting object or database handle in the cache, where the object/handle will be available to your application and command objects.</p>
<p>Of course, for proper Separation of Concerns, you should not simply store a connected database handle in the cache and use it directly in your Command classes. You should instead store an object of another class that encapsulates your data model layer code. An example of this is the model class for the demo journal application included with CLIF tests: <i>t/lib/My/Journal/Model.pm</i>.</p> <h3>How can I support an application configuration file?</h3>
<p>In your Application class, define &quot;init()&quot; to load your configuration file and save the resulting configuration object in the cache using the cache, where the object will be available to your application and command objects.</p> <h3>How can I use templates for more flexible output?</h3>
<p>In your Application class, override the &quot;render()&quot; method.</p>
<p>For instance, you could write an application where all commands return a data structure to be used in processing a template. Your &quot;render()&quot; method could determine which template file to process (e.g. based on which command is being run) and then process it using the received data structure.</p> <h3>How can I create an application-aware command?</h3>
<p>In exceptional cases, you may need to create a command that &quot;knows about&quot; the application and needs access to some of its data (which may include the data of other commands in the application).</p>
<p>To create an application-aware command, inherit from CLI::Framework::Command::Meta. The command will then have an accessor that will provide access to the application object.</p>
<p>You should generally not need to do this -- your commands should usually be decoupled from your application. This will occur by default when you inherit from CLI::Framework::Command.</p> <h3>How can I use alternative CLI prompting techniques and terminal I/O convenience functions?</h3>
<p>You may, for example, want to present a menu of options from a variety of choices based on content from a database. Or perhaps you want to prompt the user for a list of numbers and you want to support a comma-separated list with ranges, etc.</p>
<p>Create a CLI::Framework::Command subclass (say, &quot;Your::Command&quot;) that implements your convenience functions or uses a CPAN module such as Term::Prompt. Then all of your commands can inherit from &quot;Your::Command&quot; and will all have access to the functions.</p>
<p>You may also want to override read_cmd.</p> <h3>How can I create an app without a &quot;help&quot; command?</h3>
<p>The 'help' command is fundamental to most applications. If you really want to build an application without a 'help' command, simply create a custom Help command with an empty &quot;run&quot; method.</p> <h3>How can I dynamically determine whether or not to run interactively based on command-line options?</h3>
<p>You may wish to provide an application option (&quot;--interactive&quot;) to start interactive mode. One way to do this is to use your application's &quot;init&quot; method to determine whether or not to invoke the built-in console command. For example:</p>

<pre>    sub init {
        my ($app, $opts) = @_;
        # imagine fancy logic to determine whether or not to run interactively...
        if( $opts-&gt;{interactive} ) {
            $app-&gt;set_current_command('console');
        }
        return 1;
    }
</pre>
<p>This will cause the interactive console to be launched during initialization. This technique could be used to launch the built-in console command or a custom interactive command.</p>
<p>This was considered in greater detail on the discussion forum: &lt;http://cpanforum.com/posts/12426&gt;.</p> <h2>TROUBLESHOOTING</h2>
<p>The following solutions may be helpful when working with CLIF.</p>
<ul> <li>Don't forget to inherit from CLI::Framework::Application in your Application class and CLI::Framework::Command in your command class</li> <li>Don't forget to override <b>command_map()</b> in your Application class</li> <li>Don't forget to override <b>run()</b> in your Command class</li> <li>If in doubt, run &quot;perl -wc &lt;your command class file&gt;&quot; <p>If a user-defined command class does not compile, your CLIF application will fail silently. Running &quot;perl -wc Class.pm&quot; will report compilation problems for <i>Class.pm</i>.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009 Karl Erisman (kerisman@cpan.org). All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Karl Erisman (kerisman@cpan.org)</p>
