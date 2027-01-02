---
title: "CLI::Framework::Application(3)"
name: "cli-framework-application"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework-application/"
description: "CLI::Framework::Application – CLIF Application superclass"
---

<p>CLI::Framework::Application – CLIF Application superclass</p> <h2>SYNOPSIS</h2>
<pre><code>    # The code below shows a few of the methods your application class is likely
    # to override...
    package My::Journal;
    use base qw( CLI::Framework );
    sub usage_text { q{
        $0 [--verbose|v]
        OPTIONS
            --db [path]  : path to SQLite database file
            -v --verbose : be verbose
            -h --help    : show help
        COMMANDS
            help        - show application or command-specific help
            menu        - print command menu
            entry       - work with journal entries
            publish     - publish a journal
            console     - start a command console for the application
    } }
    sub option_spec {
        [ 'help|h'      =&gt; 'show help' ],
        [ 'verbose|v'   =&gt; 'be verbose' ],
        [ 'db=s'        =&gt; 'path to SQLite database file' ],
    }
    sub command_map {
        help    =&gt; 'CLI::Framework::Command::Help',
        menu    =&gt; 'My::Journal::Command::Menu',
        entry   =&gt; 'My::Journal::Command::Entry',
        publish =&gt; 'My::Journal::Command::Publish',
        console =&gt; 'CLI::Framework::Command::Console',
    }
    sub command_alias {
        h   =&gt; 'help',
        m   =&gt; 'menu',
        e   =&gt; 'entry',
        p   =&gt; 'publish',
        sh  =&gt; 'console',
        c   =&gt; 'console',
    }
    sub init {
        my ($self, $opts) = @_;
        my $db = DBI-&gt;connect( ... );
        $self-&gt;cache-&gt;set( db =&gt; $db );
        return 1;
    }
    1;</code></pre><h2>OBJECT CONSTRUCTION</h2> <h3>new( [interactive =&gt; 1] )</h3>
<pre>    $app = My::Application-&gt;new( interactive =&gt; 1 );
</pre>
<p>&quot;interactive&quot;: Optional parameter. Set this to a true value if the application is to be run interactively (or call &quot;set_interactivity_mode&quot; later)</p>
<p>Constructs and returns a new CLIF Application object. As part of this process, some validation is performed on SUBCLASS HOOKS defined in the application class. If validation fails, an exception is thrown.</p> <h2>COMMAND INTROSPECTION &amp; REGISTRATION</h2>
<p>The methods in this section are responsible for providing access to the commands in an application.</p> <h3><b>command_map_hashref()</b></h3>
<pre>    $h = $app-&gt;command_map_hashref();
</pre>
<p>Returns a HASH ref built from the command_map for an Application (by direct conversion from the command map array).</p>
<p>If the list returned by the definition of command_map in the application is not hash-worthy, an exception is thrown.</p> <h3>is_valid_command_pkg( $package_name )</h3>
<pre>    $app-&gt;is_valid_command_pkg( 'My::Command::Swim' );
</pre>
<p>Returns a true value if the specified command class (package name) is valid within the application. Returns a false value otherwise.</p>
<p>A command class is &quot;valid&quot; if it is included in command_map or if it is a built-in command that was included automatically in the application.</p> <h3>is_valid_command_name( $command_name )</h3>
<pre>    $app-&gt;is_valid_command_name( 'swim' );
</pre>
<p>Returns a true value if the specified command name is valid within the application. Returns a false value otherwise.</p>
<p>A command name is &quot;valid&quot; if it is included in command_map or if it is a built-in command that was included automatically in the application.</p> <h3><b>registered_command_names()</b></h3>
<pre>    @registered_commands = $app-&gt;registered_command_names();
</pre>
<p>Returns a list of the names of all registered commands. These are the names that each command was given in command_map (plus any auto-registered built-ins).</p> <h3>registered_command_object( $command_name )</h3>
<pre>    $command_object = $app-&gt;registered_command_object( 'fly' );
</pre>
<p>Given the name of a registered command, returns the CLI::Framework::Command object that is registered in the application under that name. If the command is not registered, returns &quot;undef&quot;.</p> <h3>register_command( $cmd )</h3>
<pre>    # Register by name...
    $command_object = $app-&gt;register_command( $command_name );
    # ...or register by object reference...
    $command_object = CLI::Framework::Command-&gt;new( ... );
    $app-&gt;register_command( $command_object );
</pre>
<p>Register a command to be recognized by the application. This method accepts either the name of a command or a reference to a CLI::Framework::Command object.</p>
<p>If $cmd is a CLI::Framework::Command object and it is one of the command types specified in command_map to be valid, the command object is registered and returned.</p>
<p>If $cmd is the name of a valid command specified in command_map, an object of the corresponding command class is registered and returned.</p>
<p>If $cmd is not recognized, an exception is thrown.</p> <h3><b>get_default_command()</b> / set_default_command( $default_cmd )</h3>
<p>&quot;get_defualt_command()&quot; retrieves the name of the command that is currently set as the default command for the application.</p>

<pre>    my $default_command = $app-&gt;get_default_command();
</pre>
<p>Given a command name, &quot;set_default_command&quot; makes it the default command for the application.</p>

<pre>    $app-&gt;set_default_command( 'jump' );
</pre> <h3><b>get_current_command()</b> / set_current_command( $current )</h3>
<p>&quot;get_current_command&quot; returns the name of the current command (or the one that was most recently run).</p>

<pre>    $status = $app-&gt;run();
    print 'The command named: ', $app-&gt;get_current_command(), ' was just run';
</pre>
<p>Given a command name, &quot;set_current_command&quot; forwards execution to that command. This might be useful (for instance) to &quot;redirect&quot; to another command.</p>

<pre>    $app-&gt;set_current_command( 'fly' );
</pre> <h3><b>get_default_usage()</b> / set_default_usage( $default_usage )</h3>
<p>The &quot;default usage&quot; message is used as a last resort when usage information is unavailable by other means. See usage.</p>
<p>&quot;get_default_usage&quot; gets the default usage message for the application.</p>

<pre>    $usage_msg = $app-&gt;get_default_usage();
</pre>
<p>&quot;set_default_usage&quot; sets the default usage message for the application.</p>

<pre>    $app-&gt;set_default_usage( $usage_message );
</pre> <h2>PARSING &amp; RUNNING COMMANDS</h2> <h3>usage( $command_name, @subcommand_chain )</h3>
<pre>    # Application usage...
    print $app-&gt;usage();
    # Command-specific usage...
    $command_name = 'task';
    @subcommand_chain = qw( list completed );
    print $app-&gt;usage( $command_name, @subcommand_chain );
</pre>
<p>Returns a usage message for the application or a specific (sub)command.</p>
<p>If a command name is given (optionally with subcommands), returns a usage message string for that (sub)command. If no command name is given or if no usage message is defined for the specified (sub)command, returns a general usage message for the application.</p>
<p>Here is how the usage message is produced:</p>
<ul> <li>If a valid command name (or alias) is given, attempt to get a usage message from the command (this step takes into account @subcommand_chain so that a subcommand usage message will be shown if applicable); if no usage message is defined for the command, use the application usage message instead.</li> <li>If the application object has defined usage_text, use its return value as the usage message.</li> <li>Finally, fall back to using the default usage message returned by get_default_usage. <p><b>Note</b>: It is advisable to define usage_text because the default usage message, produced via Getopt::Long::Descriptive, is terse and is not context-specific to the command request.</p> </li>
</ul> <h3><b>cache()</b></h3>
<p>CLIF Applications may have the need to share data between individual CLIF Commands and the Application object itself. &quot;cache()&quot; provides a way for this data to be stored, retrieved, and shared between components.</p>

<pre>    $cache_object = $app-&gt;cache();
</pre>
<p>&quot;cache()&quot; returns a cache object. The following methods demonstrate usage of the resulting object:</p>

<pre>    $cache_object-&gt;get( 'key' );
    $cache_object-&gt;set( 'key' =&gt; $value );
</pre>
<p><b>Note</b>: The underlying cache class is currently limited to these rudimentary features. In the future, the object returned by &quot;cache()&quot; may be changed to an instance of a real caching class, such as CHI (which would maintain backwards compatibility but offer expiration, serialization, multiple caching backends, etc.).</p> <h3><b>run()</b></h3>
<pre>    # as class method:
    My::App-&gt;run();
    # as object method (when having an object reference to call other methods
    # is desirable):
    my $app = My::App-&gt;new();
    $app-&gt;run();
    ...
    # Explicitly specify whether or not initialization should be done:
    $app-&gt;run( initialize =&gt; 0 );
</pre>
<p>This method controls the request processing and dispatching of a single command. It takes its input from @ARGV (which may be populated by a script running non-interactively on the command line) and dispatches the indicated command, capturing its return value. The command's return value represents the output produced by the command. This value is passed to render for final display.</p>
<p>If errors occur, they result in exceptions that are handled by handle_exception.</p>
<p>The following parameters are accepted:</p>
<p>&quot;initialize&quot;: This controls whether or not application initialization (via init) should be performed. If not specified, initialization is performed upon the first call to &quot;run&quot;. Should there be subsequent calls, initialization is not repeated. Passing &quot;initialize&quot; explicitly can modify this behavior.</p> <h2>INTERACTIVITY</h2> <h3><b>get_interactivity_mode()</b> / set_interactivity_mode( $is_interactive )</h3>
<p>&quot;get_interactivity_mode&quot; returns a true value if the application is in an interactive state and a false value otherwise.</p>

<pre>    print &quot;running interactively&quot; if $app-&gt;get_interactivity_mode();
</pre>
<p>&quot;set_interactivity_mode&quot; sets the interactivity state of the application. One parameter is recognized: a true or false value to indicate whether the application state should be interactive or non-interactive, respectively.</p>

<pre>    $app-&gt;set_interactivity_mode(1);
</pre> <h3>is_interactive_command( $command_name )</h3>
<pre>    $help_command_is_interactive = $app-&gt;is_interactive_command( 'help' );
</pre>
<p>Returns a true value if there is a valid command with the specified name that is an interactive command (i.e. a command that is enabled for this application in interactive mode). Returns a false value otherwise.</p> <h3><b>get_interactive_commands()</b></h3>
<pre>    my @interactive_commands = $app-&gt;get_interactive_commands();
</pre>
<p>Return a list of all commands that are to be available in interactive mode (&quot;interactive commands&quot;).</p> <h3>run_interactive( [%param] )</h3>
<pre>    MyApp-&gt;run_interactive();
    # ...or as an object method:
    $app-&gt;run_interactive();
</pre>
<p>Start an event processing loop to prompt for and run commands in sequence. The &quot;menu&quot; command is used to display available command selections (the built-in &quot;menu&quot; command, CLI::Framework::Command::Menu, will be used unless the application defines its own &quot;menu&quot; command).</p>
<p>Within this loop, valid input is the same as in non-interactive mode except that application options are not accepted (any application options should be handled upon application initialization and before the interactive <b>command</b> loop is entered -- see the description of the &quot;initialize&quot; parameter below).</p>
<p>The following parameters are recognized:</p>
<p>&quot;initialize&quot;: causes any application options that are present in @ARGV to be procesed/validated and causes init to be invoked prior to entering the interactive event loop to recognize commands. If &quot;run_interactive()&quot; is called after application options have already been handled, this parameter can be omitted.</p>
<p>&quot;invalid_request_threshold&quot;: the number of unrecognized command requests the user can enter before the menu is re-displayed.</p> <h3><b>read_cmd()</b></h3>
<pre>    $app-&gt;read_cmd();
</pre>
<p>This method is responsible for retrieving a command request and placing the user input into @ARGV. It is called in void context.</p>
<p>The default implementation uses Term::ReadLine to prompt the user and read a command request, supporting command history.</p>
<p>Subclasses are free to override this method if a different means of accepting user input is desired. This makes it possible to read command selections without assuming that the console is being used for I/O.</p> <h3><b>is_quit_signal()</b></h3>
<pre>    until( $app-&gt;is_quit_signal(read_string_from_user()) ) { ... }
</pre>
<p>Given a string, return a true value if it is a quit signal (indicating that the application should exit) and a false value otherwise. quit_signals is an application subclass hook that defines what strings signify that the interactive session should exit.</p> <h2>SUBCLASS HOOKS</h2>
<p>There are several hooks that allow CLIF applications to influence the command execution process. This makes customizing the critical aspects of an application as easy as overriding methods.</p>
<p>Except where noted, all hooks are optional -- subclasses may choose not to override them (in fact, runnable CLIF applications can be created with very minimal subclasses).</p> <h3>init( $options_hash )</h3>
<p>This hook is called in void context with one parameter:</p>
<p>$options_hash is a hash of pre-validated application options received and parsed from the command line. The options hash has already been checked against the options defined to be accepted by the application in option_spec.</p>
<p>This method allows CLIF applications to perform any common initialization tasks that are necessary regardless of which command is to be run. Some examples of this include connecting to a database and storing a connection handle in the shared cache slot for use by individual commands, setting up a logging facility that can be used by each command by storing a logging object in the cache, or initializing settings from a configuration file.</p> <h3>pre_dispatch( $command_object )</h3>
<p>This hook is called in void context. It allows applications to perform actions after each command object has been prepared for dispatch but before the command dispatch actually takes place. Its purpose is to allow applications to do whatever may be necessary to prepare for running the command. For example, a log entry could be inserted in a database to store a record of every command that is run.</p> <h3><b>option_spec()</b></h3>
<p>An example definition of this hook is as follows:</p>

<pre>    sub option_spec {
        [ 'verbose|v'   =&gt; 'be verbose'         ],
        [ 'logfile=s'   =&gt; 'path to log file'   ],
    }
</pre>
<p>This method should return an option specification as expected by Getopt::Long::Descriptive. The option specification defines what options are allowed and recognized by the application.</p> <h3>validate_options( $options_hash )</h3>
<p>This hook is called in void context. It is provided so that applications can perform validation of received options.</p>
<p>$options_hash is an options hash parsed from the command-line.</p>
<p>This method should throw an exception if the options are invalid (throwing the exception using &quot;die()&quot; is sufficient).</p>
<p><b>Note</b> that Getopt::Long::Descriptive, which is used internally for part of the options processing, will perform some validation of its own based on the option_spec. However, the &quot;validate_options&quot; hook allows for additional flexibility in validating application options.</p> <h3><b>command_map()</b></h3>
<p>Return a mapping between command names and Command classes (classes that inherit from CLI::Framework::Command). The mapping is a list of key-value pairs. The list should be &quot;hash-worthy&quot;, meaning that it can be directly converted to a hash.</p>
<p>Note that the order of the commands in this list determines the order that the commands are displayed in the built-in interactive menu.</p>
<p>The keys are names that should be used to install the commands in the application. The values are the names of the packages that implement the corresponding commands, as in this example:</p>

<pre>    sub command_map {
        # custom commands:
        fly     =&gt; 'My::Command::Fly',
        run     =&gt; 'My::Command::Run',
        # overridden built-in commands:
        menu    =&gt; 'My::Command::Menu',
        # built-in commands:
        help    =&gt; 'CLI::Framework::Command::Help',
        list    =&gt; 'CLI::Framework::Command::List',
        tree    =&gt; 'CLI::Framework::Command::Tree',
        'dump'  =&gt; 'CLI::Framework::Command::Dump',
        console =&gt; 'CLI::Framework::Command::Console',
        alias   =&gt; 'CLI::Framework::Command::Alias',
    }
</pre> <h3><b>command_alias()</b></h3>
<p>This hook allows aliases for commands to be specified. The aliases will be recognized in place of the actual command names. This is useful for setting up shortcuts to longer command names.</p>
<p>&quot;command_alias&quot; should return a &quot;hash-worthy&quot; list where the keys are aliases and the values are command names.</p>
<p>An example of its definition:</p>

<pre>    sub command_alias {
        h   =&gt; 'help',
        l   =&gt; 'list',
        ls  =&gt; 'list',
        sh  =&gt; 'console',
        c   =&gt; 'console',
    }
</pre> <h3><b>noninteractive_commands()</b></h3>
<pre>    sub noninteractive_commands { qw( console menu ) }
</pre>
<p>Certain commands do not make sense to run interactively (e.g. the &quot;console&quot; command, which itself puts the application into interactive mode). This method should return a list of their names. These commands will be disabled during interactive mode. By default, all commands are interactive commands except for &quot;console&quot; and &quot;menu&quot;.</p> <h3><b>quit_signals()</b></h3>
<pre>    sub quit_signals { qw( q quit exit ) }
</pre>
<p>An application can specify exactly what input represents a request to end an interactive session. By default, the example definition above is used.</p> <h3>handle_exception( $e )</h3>
<pre>    sub handle_exception {
        my ($app, $e) = @_;
        # Handle the exception represented by object $e...
        $app-&gt;my_error_logger( error =&gt; $e-&gt;error, pid =&gt; $e-&gt;pid, gid =&gt; $e-&gt;gid, ... );
        warn &quot;caught error &quot;, $e-&gt;error, &quot;, continuing...&quot;;
        return;
    }
</pre>
<p>Error conditions are caught by CLIF and forwarded to this exception handler. It receives an exception object (see Exception::Class::Base for methods that can be called on the object).</p>
<p>If not overridden, the default implementation extracts the error message from the exception object and processes it through the render method.</p> <h3>render( $output )</h3>
<pre>    $app-&gt;render( $output );
</pre>
<p>This method is responsible for presentation of the result from a command. The default implementation simply attempts to print the $output scalar, assuming that it is a string.</p>
<p>Subclasses are free to override this method to provide more sophisticated behavior such as processing the $output scalar through a templating system.</p> <h3><b>usage_text()</b></h3>
<pre>    sub usage_text {
        q{
        OPTIONS
            -v --verbose : be verbose
            -h --help    : show help
    
        COMMANDS
            tree        - print a tree of only those commands that are currently-registered in your application
            menu        - print command menu
            help        - show application or command-specific help
            console     - start a command console for the application
            list        - list all commands available to the application
        }
    }
</pre>
<p>To provide application usage information, this method may be overridden. It accepts no parameters and should return a string containing a useful help message for the overall application.</p>
<p>Overriding this method is encouraged in order to provide a better usage message than the default. See usage.</p> <h2>ERROR HANDLING IN CLIF</h2>
<p>Internally, CLIF handles errors by throwing exceptions.</p>
<p>The handle_exception method provides an opportunity for customizing the way errors are treated in a CLIF application.</p>
<p>Application and Command class hooks such as validate_options and validate are expected to indicate success or failure by throwing exceptions (via &quot;die()&quot; or something more elaborate, such as exception objects).</p> <h2>CONFIGURATION &amp; ENVIRONMENT</h2>
<p>For interactive usage, Term::ReadLine is used by default. Depending on which readline libraries are available on your system, your interactive experience will vary (for example, systems with GNU readline can benefit from a command history buffer).</p> <h2>DEPENDENCIES</h2>
<p>Exception::Class::TryCatch</p>
<p>Getopt::Long::Descriptive</p>
<p>Text::ParseWords (only for interactive use)</p>
<p>Term::ReadLine (only for interactive use)</p>
<p>CLI::Framework::Exceptions</p>
<p>CLI::Framework::Command</p> <h2>DEFECTS AND LIMITATIONS</h2>
<p>No known bugs.</p> <h2>PLANS FOR FUTURE VERSIONS</h2>
<ul> <li>Command-line completion of commands in interactive mode</li> <li>Features to make it simpler to use templates for output</li> <li>Features to instantly web-enable your CLIF Applications, making them accessible via a &quot;web console&quot;</li> <li>Better automatic usage message generation</li> <li>An optional inline automatic class generation interface similar to that of Exception::Class that will make the simple &quot;inline&quot; form of usage even more compact</li>
</ul> <h2>SEE ALSO</h2>
<p>CLI::Framework</p>
<p>CLI::Framework::Command</p>
<p>CLI::Framework::Tutorial</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009 Karl Erisman (kerisman@cpan.org). All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Karl Erisman (kerisman@cpan.org)</p>
