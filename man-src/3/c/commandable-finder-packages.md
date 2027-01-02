---
title: "Commandable::Finder::Packages(3)"
name: "commandable-finder-packages"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-finder-packages/"
description: "\"Commandable::Finder::Packages\" – find commands stored per package"
---

<p>&quot;Commandable::Finder::Packages&quot; – find commands stored per package</p> <h2>SYNOPSIS</h2>
<pre><code>   use Commandable::Finder::Packages;
   my $finder = Commandable::Finder::Packages-&gt;new(
      base =&gt; "MyApp::Command",
   );
   my $help_command = $finder-&gt;find_command( "help" );
   foreach my $command ( $finder-&gt;find_commands ) {
      ...
   }</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of Commandable::Finder looks for implementations of commands, where each command is implemented by a different package somewhere in the symbol table.</p>
<p>This class uses Module::Pluggable to load packages from the filesystem. As commands are located per package (and not per file), the application can provide special-purpose internal commands by implementing more packages in the given namespace, regardless of which files they come from.</p> <h2>CONSTANTS</h2>
<pre>   package My::App::Commands::example;
   use constant COMMAND_NAME =&gt; &quot;example&quot;;
   use constant COMMAND_DESC =&gt; &quot;an example of a command&quot;;
   ...
</pre>
<p>Properties about each command are stored as methods (usually constant methods) within each package. Often the constant pragma module is used to create them.</p>
<p>The following constant names are used by default:</p> <h3>COMMAND_NAME</h3>
<pre>   use constant COMMAND_NAME =&gt; &quot;name&quot;;
</pre>
<p>Gives a string name for the command.</p> <h3>COMMAND_DESC</h3>
<pre>   use constant COMMAND_DESC =&gt; &quot;description&quot;;
</pre>
<p>Gives a string description for the command.</p> <h3>COMMAND_ARGS</h3>
<pre>   use constant COMMAND_ARGS =&gt; (
      { name =&gt; &quot;argname&quot;, description =&gt; &quot;description&quot; },
   );
</pre>
<p>Gives a list of command argument specifications. Each specification is a HASH reference corresponding to one positional argument, and should contain keys named &quot;name&quot;, &quot;description&quot;, and optionally &quot;optional&quot;.</p> <h3>COMMAND_OPTS</h3>
<pre>   use constant COMMAND_OPTS =&gt; (
      { name =&gt; &quot;optname&quot;, description =&gt; &quot;description&quot; },
   );
</pre>
<p>Gives a list of command option specifications. Each specification is a HASH reference giving one named option, in no particular order, and should contain keys named &quot;name&quot;, &quot;description&quot; and optionally &quot;mode&quot;, &quot;multi&quot; and &quot;default&quot;.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $finder = Commandable::Finder::Packages-&gt;new( %args )
</pre>
<p>Constructs a new instance of &quot;Commandable::Finder::Packages&quot;.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>base =&gt; STR</dt> 
<dd>The base of the package namespace to look inside for packages that implement commands.</dd> 
<dt>name_method =&gt; STR</dt> 
<dd>Optional. Gives the name of the method inside each command package to invoke to generate the name of the command. Default &quot;COMMAND_NAME&quot;.</dd> 
<dt>description_method =&gt; STR</dt> 
<dd>Optional. Gives the name of the method inside each command package to invoke to generate the description text of the command. Default &quot;COMMAND_DESC&quot;.</dd> 
<dt>arguments_method =&gt; STR</dt> 
<dd>Optional. Gives the name of the method inside each command package to invoke to generate a list of argument specifications. Default &quot;COMMAND_ARGS&quot;.</dd> 
<dt>options_method =&gt; STR</dt> 
<dd>Optional. Gives the name of the method inside each command package to invoke to generate a list of option specifications. Default &quot;COMMAND_OPTS&quot;.</dd> 
<dt>code_method =&gt; STR</dt> 
<dd>Optional. Gives the name of the method inside each command package which implements the actual command behaviour. Default &quot;run&quot;.</dd> 
<dt>named_by_package =&gt; BOOL</dt> 
<dd>Optional. If true, the name of each command will be taken from its package name. with the leading &quot;base&quot; string removed. If absent or false, the &quot;name_method&quot; will be used instead.</dd>
</dl>
<p>If either name or description method are missing from a package, that package is silently ignored.</p>
<p>Any additional arguments are passed to the &quot;configure&quot; method to be used as configuration options.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
