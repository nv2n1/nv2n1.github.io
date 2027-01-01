---
title: "App::Cmd::Command(3)"
name: "app-cmd-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-command/"
description: "App::Cmd::Command – a base class for App::Cmd commands"
---

<p>App::Cmd::Command – a base class for App::Cmd commands</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>prepare</h3>
<pre>  my ($cmd, $opt, $args) = $class-&gt;prepare($app, @args);
</pre>
<p>This method is the primary way in which App::Cmd::Command objects are built. Given the remaining command line arguments meant for the command, it returns the Command object, parsed options (as a hashref), and remaining arguments (as an arrayref).</p>
<p>In the usage above, $app is the App::Cmd object that is invoking the command.</p> <h3>new</h3>
<p>This returns a new instance of the command plugin. Probably only &quot;prepare&quot; should use this.</p> <h3>execute</h3>
<pre>  $command_plugin-&gt;execute(\%opt, \@args);
</pre>
<p>This method does whatever it is the command should do! It is passed a hash reference of the parsed command-line options and an array reference of left over arguments.</p>
<p>If no &quot;execute&quot; method is defined, it will try to call &quot;run&quot; -- but it will warn about this behavior during testing, to remind you to fix the method name!</p> <h3>app</h3>
<p>This method returns the App::Cmd object into which this command is plugged.</p> <h3>usage</h3>
<p>This method returns the usage object for this command. (See Getopt::Long::Descriptive).</p> <h3>command_names</h3>
<p>This method returns a list of command names handled by this plugin. The first item returned is the 'canonical' name of the command.</p>
<p>If this method is not overridden by an App::Cmd::Command subclass, it will return the last part of the plugin's package name, converted to lowercase. For example, YourApp::Cmd::Command::Init will, by default, handle the command &quot;init&quot;.</p>
<p>Subclasses should generally get the superclass value of &quot;command_names&quot; and then append aliases.</p> <h3>usage_desc</h3>
<p>This method should be overridden to provide a usage string. (This is the first argument passed to &quot;describe_options&quot; from Getopt::Long::Descriptive.)</p>
<p>If not overridden, it returns &quot;%c COMMAND %o&quot;; COMMAND is the first item in the result of the &quot;command_names&quot; method.</p> <h3>opt_spec</h3>
<p>This method should be overridden to provide option specifications. (This is list of arguments passed to &quot;describe_options&quot; from Getopt::Long::Descriptive, after the first.)</p>
<p>If not overridden, it returns an empty list.</p> <h3>validate_args</h3>
<pre>  $command_plugin-&gt;validate_args(\%opt, \@args);
</pre>
<p>This method is passed a hashref of command line options (as processed by Getopt::Long::Descriptive) and an arrayref of leftover arguments. It may throw an exception (preferably by calling &quot;usage_error&quot;, below) if they are invalid, or it may do nothing to allow processing to continue.</p> <h3>usage_error</h3>
<pre>  $self-&gt;usage_error(&quot;This command must not be run by root!&quot;);
</pre>
<p>This method should be called to die with human-friendly usage output, during &quot;validate_args&quot;.</p> <h3>abstract</h3>
<p>This method returns a short description of the command's purpose. If this method is not overridden, it will return the abstract from the module's Pod. If it can't find the abstract, it will look for a comment starting with &quot;ABSTRACT:&quot; like the ones used by Pod::Weaver::Section::Name.</p> <h3>description</h3>
<p>This method can be overridden to provide full option description. It is used by the built-in help command.</p>
<p>If not overridden, it uses Pod::Usage to extract the description from the module's Pod DESCRIPTION section or the empty string.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
