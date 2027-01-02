---
title: "CLI::Framework::Command(3)"
name: "cli-framework-command"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework-command/"
description: "CLI::Framework::Command – CLIF Command superclass"
---

<p>CLI::Framework::Command – CLIF Command superclass</p> <h2>SYNOPSIS</h2>
<pre><code>    # The code below shows a few of the methods your command classes are likely
    # to override...
    package My::Journal::Command::Search;
    use base qw( CLI::Framework::Command );
    sub usage_text { q{
        search [--titles-only] &lt;search regex&gt;: search a journal
    } }
    sub option_spec { (
        [ 'titles-only' =&gt; 'search only journal titles' ],
    ) }
    sub validate {
        my $self, $opts, @args) = @_;
        die "exactly one argument required (search regex)" unless @args == 1;
    }
    sub run {
        my ($self, $opts, @args) = @_;
        my $db = $self-&gt;cache-&gt;get( 'db' )
        # perform search against $db...
        # $search_results = ...
        return $search_results;
    }</code></pre><h2>DESCRIPTION</h2>
<p>CLI::Framework::Command (command class for use with CLI::Framework::Application) is the base class for CLIF commands. All CLIF commands inherit from this class.</p> <h2>CONCEPTS</h2>
<dl> 
<dt>Subcommands</dt> 
<dd>Commands can have &quot;subcommands,&quot; which are also objects of CLI::Framework::Command. Subcommands can, in turn, have their own subcommands, and this pattern may repeat indefinitely. <p><b>Note</b> that in this documentation, the term &quot;command&quot; may be used to refer to both commands and subcommands.</p> </dd> 
<dt>Registration of subcommands</dt> 
<dd>Subcommands are &quot;registered&quot; with their parent commands. The parent commands can then forward subcommand responsibilities as appropriate.</dd> 
<dt>File-based commands vs. inline commands</dt> 
<dd>Command classes (which inherit from CLI::Framework::Command) can be defined in their own package files or they may be declared inline in another package (e.g. a command package file could include the declaration of a subcommand package or command packages could be declared inline in the package file where the application is declared). As long as the classes have been loaded (making their way into the symbol table), CLIF can use the commands.</dd>
</dl> <h2>OBJECT CONSTRUCTION</h2> <h3>manufacture( $command_package )</h3>
<pre>    # (manufacture MyApp::Command::Go and any subcommand trees beneath it)
    my $go = CLI::Framework::Command-&gt;manufacture( 'MyApp::Command::Go' );
</pre>
<p>CLI::Framework::Command is an abstract factory; &quot;manufacture()&quot; is the factory method that constructs and returns an object of the specific command class that is requested.</p>
<p>After instantiating an object of the requested command package, &quot;manufacture()&quot; attempts to load subcommands in the following 2 steps:</p>
<dl> 
<dt>1.</dt> 
<dd>Attempt to find package <b>files</b> representing subcommands. For every subcommand S, S is registered as a child of the parent command. Next, steps 1 and 2 repeat, this time being invoked on S (i.e. with S as the parent in an attempt to find subcommands of S).</dd> 
<dt>2.</dt> 
<dd>Attempt to find and register pre-compiled subcommands defined <b>inline</b>. Only pre-compiled subcommands are considered for registration (i.e. package files are not considered in this step). For every subcommand S, any pre-compiled subcommands that inherit <b>directly</b> from S are found and step 2 repeats for those classes.</dd>
</dl>
<p>Note the following rules about command class definition:</p>
<ul> <li>If a command class is defined inline, its subcommand classes must be defined inline as well.</li> <li>If a command class is file-based, each of its subcommand classes can be either file-based or inline. Furthermore, it is not necessary for all of these subcommand classes to be defined in the same way -- a mixture of file-based and inline styles can be used for the subcommands of a given command.</li>
</ul> <h3><b>new()</b></h3>
<pre>    $object = $cli_framework_command_subclass-&gt;new();
</pre>
<p>Basic constructor.</p> <h2>SHARED CACHE DATA</h2>
<p>CLIF commands may need to share data with other commands and with their associated application. These methods support those needs.</p> <h3>set_cache( $cache_object )</h3>
<p>Set the internal cache object for this instance.</p>
<p>See cache.</p> <h3><b>cache()</b></h3>
<p>Retrieve the internal cache object for this instance.</p>
<p>See cache for an explanation of how to use this simple cache object.</p> <h2>COMMAND DISPATCHING</h2> <h3><b>get_default_usage()</b> / set_default_usage( $default_usage_text )</h3>
<p>Get or set the default usage message for the command. This message is used by usage.</p>
<p><b>Note</b>: &quot;get_default_usage()&quot; merely retrieves the usage data that has already been set. CLIF only sets the default usage message for a command when processing a run request for the command. Therefore, the default usage message for a command may be empty (if a run request for the command has not been given and you have not otherwise set the default usage message).</p>

<pre>    $cmd-&gt;set_default_usage( ... );
    $usage_msg = $cmd-&gt;get_default_usage();
</pre> <h3>usage( $subcommand_name, @subcommand_chain )</h3>
<pre>    # Command usage...
    print $cmd-&gt;usage();
    # Subcommand usage (to any level of depth)...
    $subcommand_name = 'list';
    @subcommand_chain = qw( completed );
    print $cmd-&gt;usage( $subcommand_name, @subcommand_chain );
</pre>
<p>Attempts to find and return a usage message for a command or subcommand.</p>
<p>If a subcommand is given, returns a usage message for that subcommand. If no subcommand is given or if the subcommand cannot produce a usage message, returns a general usage message for the command.</p>
<p>Logically, here is how the usage message is produced:</p>
<ul> <li>If registered subcommand(s) are given, attempt to get usage message from a subcommand (<b>Note</b> that a sequence of subcommands could be given, e.g. &quot;$cmd-&gt;usage('list' 'completed')&quot;, which would result in the usage message for the final subcommand, 'completed'). If no usage message is defined for the subcommand, the usage message for the command is used instead.</li> <li>If the command has implemented usage_text, its return value is used as the usage message.</li> <li>Finally, if no usage message has been found, the default usage message produced by get_default_usage is returned.</li>
</ul> <h3>dispatch( $cmd_opts, @args )</h3>
<p>For the given command request, &quot;dispatch&quot; performs any applicable validation and initialization with respect to supplied options $cmd_opts and arguments @args, then runs the command.</p>
<p>@args may indicate the request for a subcommand:</p>

<pre>    { &lt;subcmd&gt; [subcmd-opts] {...} } [subcmd-args]
</pre>
<p>...as in the following command (where &quot;usage&quot; is the &lt;subcmd&gt;):</p>

<pre>    $ gen-report --html stats --role=admin usage --time='2d' '/tmp/stats.html'
</pre>
<p>If a subcommand registered under the indicated command is requested, the subcommand is initialized and dispatched with its options &quot;[subcmd-opts]&quot; and arguments. Otherwise, the command itself is run.</p>
<p>This means that a request for a subcommand will result in the &quot;run&quot; method of only the deepest-nested subcommand (because &quot;dispatch&quot; will keep forwarding to successive subcommands until the args no longer indicate that a subcommand is requested). Furthermore, the only command that can receive args is the final subcommand in the chain (but all commands in the chain can receive options). However, <b>Note</b> that each command in the chain can affect the execution process through its notify_of_subcommand_dispatch method.</p> <h2>COMMAND REGISTRATION</h2> <h3><b>registered_subcommand_names()</b></h3>
<pre>    @registered_subcommands = $cmd-&gt;registered_subcommand_names();
</pre>
<p>Return a list of the currently-registered subcommands.</p> <h3>registered_subcommand_object( $subcommand_name )</h3>
<pre>    $subcmd_obj = $cmd-&gt;get_registered_subcommand( 'lock' );
</pre>
<p>Given the name of a registered subcommand, return a reference to the subcommand object. If the subcommand is not registered, returns undef.</p> <h3>register_subcommand( $subcmd_obj )</h3>
<pre>    $cmd-&gt;register_subcommand( $subcmd_obj );
</pre>
<p>Register $subcmd_obj as a subcommand under master command $cmd.</p>
<p>If $subcmd_obj is not a CLI::Framework::Command, returns undef. Otherwise, returns $subcmd_obj.</p> <h3>package_is_registered( $package_name )</h3>
<p>Return a true value if the named class is registered as a subcommand. Returns a false value otherwise.</p> <h3><b>name()</b></h3>
<pre>    $s = My::Command::Squeak-&gt;new();
    $s-&gt;name();    # =&gt; 'squeak'
</pre>
<p>&quot;name()&quot; takes no arguments and returns the name of the command. This method uses the normalized base name of the package as the command name, e.g. the command defined by the package My::Application::Command::Xyz would be named 'xyz'.</p> <h2>COMMAND SUBCLASS HOOKS</h2>
<p>Just as CLIF Applications have hooks that subclasses can use, CLIF Commands are able to influence the command dispatch process via several hooks. Except where noted, all hooks are optional -- subclasses may choose whether or not to override them.</p> <h3><b>option_spec()</b></h3>
<p>This method should return an option specification as expected by Getopt::Long::Descriptive (see Getopt::Long::Descriptive). The option specification is a list of arrayrefs that defines recognized options, types, multiplicities, etc. and specifies textual strings that are used as descriptions of each option:</p>

<pre>    sub option_spec {
        [ &quot;verbose|v&quot;   =&gt; &quot;be verbose&quot;         ],
        [ &quot;logfile=s&quot;   =&gt; &quot;path to log file&quot;   ],
    }
</pre>
<p>Subclasses should override this method if commands accept options (otherwise, the command will not recognize any options).</p> <h3><b>subcommand_alias()</b></h3>
<pre>    sub subcommand_alias {
        rm  =&gt; 'remove',
        new =&gt; 'create',
        j   =&gt; 'jump',
        r   =&gt; 'run',
    }
</pre>
<p>Subcommands can have aliases to support shorthand versions of subcommand names.</p>
<p>Subclasses should override this method if subcommand aliases are desired. Otherwise, the subcommands will only be recognized by their full command names.</p> <h3>validate( $cmd_opts, @args )</h3>
<p>To provide strict validation of a command request, a subclass may override this method. Otherwise, validation is skipped.</p>
<p>$cmd_opts is an options hash with the received command options as keys and their values as hash values.</p>
<p>@args is a list of the received command arguments.</p>
<p>&quot;validate()&quot; is called in void context. It is expected to throw an exception if validation fails. This allows your validation routine to provide a context-specific failure message.</p>
<p><b>Note</b> that Getop::Long::Descriptive performs some validation of its own based on the option_spec. However, &quot;validate()&quot; allows more flexibility in validating command options and also allows validation of arguments.</p> <h3>notify_of_subcommand_dispatch( $subcommand, $cmd_opts, @args )</h3>
<p>If a request for a subcommand is received, the master command itself does not &quot;run()&quot;. Instead, its &quot;notify_of_subcommand_dispatch()&quot; method is called. This gives the master command a chance to act before the subcommand is run.</p>
<p>For example, suppose some (admittedly contrived) application, 'queue', has a command hierarchy with multiple commands:</p>

<pre>    enqueue
    dequeue
    print
    property
        constraint
            maxlen
        behavior
    ...
</pre>
<p>In this case, &quot;$ queue property constraint maxlen&quot; might set the max length property for a queue. If the command hierarchy was built this way, &quot;maxlen&quot; would be the only command to &quot;run&quot; in response to that request. If &quot;constraint&quot;, the master command of &quot;maxlen&quot;, needs to hook into this execution path, &quot;notify_of_subcommand_dispatch()&quot; could be overridden in the command class that implements &quot;constraint&quot;. &quot;notify_of_subcommand_dispatch()&quot; would then be called just before &quot;dispatch&quot;ing &quot;maxlen&quot;.</p>
<p>The &quot;notify_of_subcommand_dispatch()&quot; method is called in void context.</p>
<p>$subcommand is the subcommand object.</p>
<p>$cmd_opts is the options hash for the subcommand.</p>
<p>@args is the argument list for the subcommand.</p> <h3><b>usage_text()</b></h3>
<pre>    sub usage_text {
        q{
        dequeue: remove item from queue
        }
    }
</pre>
<p>If implemented, this method should simply return a string containing usage information for the command. It is used automatically to provide context-specific help.</p>
<p>Implementing this method is optional. See usage for details on how usage information is generated within the context of a CLIF application.</p>
<p>Users are encouraged to override this method.</p> <h3>run( $cmd_opts, @args )</h3>
<p>This method is responsible for the main execution of a command. It is called with the following parameters:</p>
<p>$cmd_opts is a pre-validated options hash with command options as keys and their user-provided values as hash values.</p>
<p>@args is a list of the command arguments.</p>
<p>The default implementation of this method simply calls usage to show help information for the command. Therefore, subclasses will usually override &quot;run()&quot; (Occasionally, it is useful to have a command that does little or nothing on its own but has subcommands that define the real behavior. In such occasional cases, it may not be necessary to override &quot;run()&quot;).</p>
<p>If an error occurs during the execution of a command via its &quot;run()&quot; method, the &quot;run()&quot; method code should throw an exception. The exception will be caught and handled appropriately by CLIF.</p>
<p>The return value of &quot;run()&quot; is treated as data to be processed by the render method in your CLIF Application class. <b>Note that nothing should be printed directly in your implementation of</b> <b></b><b>&quot;run&quot;</b><b></b>. If no output is to be produced, your &quot;run()&quot; method should return &quot;undef&quot; or empty string.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Error: failed to instantiate command package '&lt;command pkg&gt;' via new()&quot;</dt> 
<dd>manufacture was asked to manufacture an object of class &lt;command pkg&gt;, but failed while trying to invoke its constructor.</dd> 
<dt>&quot;Error: failed to instantiate subcommand '&lt;class&gt;' via method new()&quot;</dt> 
<dd>Object construction for the subcommand &lt;class&gt; (whose package has already been &quot;require()d&quot;) was unsuccessful.</dd> 
<dt>&quot;cannot opendir &lt;dir&gt;&quot;</dt> 
<dd>While trying to manufacture subcommands in a directory tree, calling &quot;opendir()&quot; on the subdirectory with the name of the parent command failed.</dd>
</dl> <h2>CONFIGURATION &amp; ENVIRONMENT</h2>
<p>No special configuration requirements.</p> <h2>DEPENDENCIES</h2>
<p>Carp</p>
<p>Getopt::Long::Descriptive</p>
<p>Exception::Class::TryCatch</p>
<p>Class::Inspector</p>
<p>CLI::Framework::Exceptions</p> <h2>SEE ALSO</h2>
<p>CLI::Framework</p>
<p>CLI::Framework::Application</p>
<p>CLI::Framework::Tutorial</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009 Karl Erisman (kerisman@cpan.org). All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Karl Erisman (kerisman@cpan.org)</p>
