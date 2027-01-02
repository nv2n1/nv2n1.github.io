---
title: "CLI::Framework(3)"
name: "cli-framework"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework/"
description: "CLI::Framework – Build standardized, flexible, testable command-line applications"
---

<p>CLI::Framework – Build standardized, flexible, testable command-line applications</p> <h2>OVERVIEW</h2>
<p>CLI::Framework (&quot;CLIF&quot;) provides a framework and conceptual pattern for building full-featured command line applications. It intends to make this process simple and consistent. It assumes the responsibility of implementing details that are common to all command-line applications, making it possible for new applications adhering to well-defined conventions to be built without the need to repeatedly write the same command-line interface code.</p>
<p>For instance, a complete application supporting commands and subcommands, with options and arguments for the application itself as well as its commands, can be built by writing concise, understandable code in packages that are easy to test and maintain. The classes can focus on implementation of unique aspects essential to the command's purpose without being concerned with the many details involved in building an interface around those commands. This methodology for building command-line applications also establishes a valuable standard for an organization (or an individual developer).</p> <h2>LEARNING CLIF: RECOMMENDATIONS</h2>
<p>CLIF has a rich set of features and offers many alternative approaches to building applications, but if you are new to using it, you may want a succinct introduction. For this reason, the CLI::Framework::Tutorial is provided and is the recommended starting point.</p>
<p>After you gain a basic understanding, the other documents can be used as references.</p> <h2>MOTIVATION</h2>
<p>There are a few other distributions on CPAN intended to simplify building modular command line applications. I have not found any that meet my requirements, which are documented in DESIGN GOALS AND FEATURES.</p> <h2>DESIGN GOALS AND FEATURES</h2>
<p>CLIF was designed to offer the following features...</p>
<ul> <li>A clear conceptual pattern for creating command-line applications</li> <li>Guiding documentation and examples</li> <li>Convenience for simple cases, flexibility for complex cases</li> <li>Support for both non-interactive and interactive modes (with almost no additional work -- define the necessary hooks and both modes will be supported)</li> <li>A design that naturally encourages MVC applications: decouple data model, control flow, and presentation</li> <li>Commands that can be shared between applications (and uploaded to CPAN)</li> <li>The possibility to share some components with MVC web applications</li> <li>Validation of application options</li> <li>Validation of command options and arguments</li> <li>A model that encourages easily-testable applications</li> <li>A flexible means to provide usage/help information for the application as a whole and for individual commands</li> <li>Support for subcommands that can be added as a natural extension to commands</li> <li>Support for recursively-defined subcommands (sub-sub-...commands to any level of depth)</li> <li>Support for aliases to commands and subcommands</li> <li>Allow Application and [sub]commands to be defined inline (some or all packages involved may be defined in the same file) or split across multiple files</li> <li>Support the concept of a default command for the application</li> <li>Exception handling that allows individual applications to define custom exception handlers</li> <li>Performance. Core framework code should load as quickly as a simple script; individual commands should be initialized only when invoked.</li>
</ul> <h2>CONCEPTS AND DEFINITIONS</h2>
<ul> <li>Application Script - The wrapper program that invokes the CLIF Application's run method. The file it is defined in may or may not also contain the definition of Application or Command packages.</li> <li>Metacommand - An application-aware command. Metacommands are subclasses of CLI::Framework::Command::Meta. They are identical to regular commands except they hold a reference to the application within which they are running. This means they are able to &quot;know about&quot; and affect the application. For example, the built-in command &quot;Menu&quot; is a Metacommand because it needs to produce a list of the other commands in its application. <p>In general, your commands should be designed to operate independently of the application, so they should simply inherit from CLI::Framework::Command. This encourages looser coupling. However, in exceptional cases, the use of Metacommands is warranted (For an example, see the built-in &quot;Menu&quot; command).</p> </li> <li>Non-interactive Command - In interactive mode, some commands need to be disabled. For instance, the built-in &quot;console&quot; command (which is used to start interactive mode, presenting a command menu and responding to user selections) should not be presented as a menu option in interactive mode because it is already running. You can designate which commands are non-interactive by overriding the noninteractive_commands method.</li> <li>Registration of commands - Each CLIF application defines the commands it will support. These may be built-in CLIF commands or custom CLIF commands. These commands are lazily &quot;registered&quot; as they are called upon for use.</li>
</ul> <h2>APPLICATION RUN SEQUENCE</h2>
<p>When a command of the form:</p>

<pre>    $ app [app-opts] &lt;cmd&gt; [cmd-opts] { &lt;cmd&gt; [cmd-opts] {...} } [cmd-args]
    examples:
            app      |             [app-opts]            { &lt;cmd&gt;       |   [cmd-opts]    } [cmd-args]
    `````````````````|```````````````````````````````````|`````````````|`````````````````|``````````````
    $ examples/queue |--qin=/tmp/qfile --qout=/tmp/qfile | enqueue     | --tag=x --tag=y | 'item'
    `````````````````|```````````````````````````````````|`````````````|`````````````````|``````````````
    $ gen-report     |              --html               | stats       |  --role=admin   |
                     |                                   | usage       |   --time='2d'   | '/tmp/stats.html'
    ````````````````````````````````````````````````````````````````````````````````````````````````````
</pre>
<p>...causes your application script, &lt;app&gt;, to invoke the run method in your application class, CLI::Framework::Application performs the following actions:</p>
<dl> 
<dt>1.</dt> 
<dd>Parse the command request</dd> 
<dt>2.</dt> 
<dd>Validate application options</dd> 
<dt>3.</dt> 
<dd>Initialize application</dd> 
<dt>4.</dt> 
<dd>Prepare command</dd> 
<dt>5.</dt> 
<dd>Invoke command pre-dispatch hook</dd> 
<dt>6.</dt> 
<dd>Dispatch command</dd>
</dl>
<p>These steps are explained in more detail below...</p> <h3>Request parsing</h3>
<p>Parse the application options &quot;[app-opts]&quot;, command name &quot;&lt;cmd&gt;&quot;, command options &quot;[cmd-opts]&quot;, and the remaining part of the command line, which includes command arguments &quot;[cmd-args]&quot; for the last command and may include multiple subcommands. Everything between the inner brackets (&quot;{ ... }&quot;) represents recursive subcommand processing -- the &quot;&quot;...&quot;&quot; represents another string of &quot;&quot;&lt;cmd&gt; [cmd-opts] {...}&quot;&quot;.</p>
<p>The second example above shows a command request that requires recursive subcommand processing. The command might cause an HTML report to be generated with usage statistics for admin users (of some application) for the past two days, writing the report to a file. In one line, it would look like this:</p>

<pre>    $ gen-report --html stats --role=admin usage --time='2d' '/tmp/stats.html'
</pre>
<p>This fictional gen-report application could be designed with such an interface because it could offer various types of reports (as opposed to the statistics report). There might be other statistics reports (as opposed to 'usage'). The stats might be available for users with other roles. The usage report might need to accept custom time frames.</p>
<p>CLIF allows you to choose whether various parts of your data should be supplied as options or as arguments -- these interface decisions are left to your discretion. CLIF also makes it easy to validate command requests and to provide usage information so users know what to change if a command request fails validation.</p>
<p>In general, if a command request is not well-formed, it is replaced with the default command and any arguments present are ignored. The default command prints a help or usage message (you may change this behavior if desired).</p> <h3>Validation of application options</h3>
<p>Your application class can optionally define the validate_options method.</p>
<p>If your application class does not override this method, validation is skipped -- any received options are considered to be valid.</p> <h3>Application initialization</h3>
<p>Your application class can optionally override the init method. This is a hook that can be used to perform any application-wide initialization that needs to be done independent of individual commands. For example, your application may use the init method to connect to a database and store a connection handle which may be needed by some or all of the commands in your application.</p> <h3>Preparing the command</h3>
<p>The requested command is now loaded (if not already done). The command's cache is set (using a reference to the same cache object used by the application).</p> <h3>Command pre-dispatch</h3>
<p>Your application class can optionally have a pre_dispatch method that is called with one parameter: the Command object that is about to be dispatched.</p> <h3>Dispatching the command</h3>
<p>CLIF uses the dispatch method to actually dispatch a specific command. That method is responsible for running the command or delegating responsibility to a subcommand, if applicable.</p> <h2>INTERACTIVITY</h2>
<p>After building your CLIF application, in addition to basic non-interactive functionality, you will instantly benefit from the ability to (optionally) run your application in interactive mode. A readline-enabled application command console with an event loop, a command menu, and built-in debugging commands is provided by default.</p>
<p>Inside interactive mode, only steps 4, 5, and 6 above (APPLICATION RUN SEQUENCE) are performed for each command request.</p>
<p>Supporting interactivity in your application is as simple as adding the built-in command CLI::Framework::Command::Console to your command_map.</p> <h2>BUILT-IN COMMANDS INCLUDED IN THIS DISTRIBUTION</h2>
<p>This distribution comes with some default built-in commands, and more CLIF built-ins can be installed as they become available on CPAN.</p>
<p>Use of the built-ins is optional in most cases, but certain features require specific built-in commands (e.g. the Help command is a fundamental feature of all applications and the Menu command is required in interactive mode). You can override any of the built-ins.</p>
<p>A new application that does not override the command_map hook will include all of the built-ins listed below.</p>
<p>The existing built-ins and their corresponding packages are as follows:</p>
<dl> 
<dt>help: Print application or command-specific usage messages</dt> 
<dd>CLI::Framework::Command::Help <p><b>Note</b>: This command is registered automatically. All CLIF applications must have the &quot;help&quot; command defined (though this built-in can replaced by your subclass to change the &quot;help&quot; command behavior or to do nothing if you specifically do not want a help command).</p> </dd> 
<dt>list: Print a list of commands available to the running application</dt> 
<dd>CLI::Framework::Command::List</dd> 
<dt>dump: Show the internal state of a running application</dt> 
<dd>CLI::Framework::Command::Dump</dd> 
<dt>tree: Display a tree representation of the commands that are currently registered with the running application</dt> 
<dd>CLI::Framework::Command::Tree</dd> 
<dt>alias: Display the command aliases that are in effect for the running application and its commands</dt> 
<dd>CLI::Framework::Command::Alias</dd> 
<dt>console: Invoke CLIF's interactive mode</dt> 
<dd>CLI::Framework::Command::Console</dd> 
<dt>menu: Show a command menu including the commands that are available to the running application</dt> 
<dd>CLI::Framework::Command::Menu <p><b>Note</b>: This command is registered automatically when an application runs in interactive mode. This built-in may be replaced by a user-defined &quot;menu&quot; command, but any command class to be used for the &quot;menu&quot; command MUST be a subclass of this one.</p> </dd>
</dl> <h2>CLIF ARCHITECTURE AT A GLANCE</h2>
<p>The class diagram below shows the relationships of the major classes of CLI Framework, including some of their methods. This is not intended to be a comprehensive diagram, only an aid to understanding CLIF at a glance.</p> <h2>SEE ALSO</h2>
<p>CLI::Framework::Application</p>
<p>CLI::Framework::Command</p>
<p>CLI::Framework::Tutorial</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009 Karl Erisman (kerisman@cpan.org). All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Karl Erisman (kerisman@cpan.org)</p>
