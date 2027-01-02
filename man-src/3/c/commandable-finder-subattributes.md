---
title: "Commandable::Finder::SubAttributes(3)"
name: "commandable-finder-subattributes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-finder-subattributes/"
description: "\"Commandable::Finder::SubAttributes\" – find commands stored as subs with attributes"
---

<p>&quot;Commandable::Finder::SubAttributes&quot; – find commands stored as subs with attributes</p> <h2>SYNOPSIS</h2>
<pre><code>   use Commandable::Finder::SubAttributes;
   my $finder = Commandable::Finder::SubAttributes-&gt;new(
      package =&gt; "MyApp::Commands",
   );
   my $help_command = $finder-&gt;find_command( "help" );
   foreach my $command ( $finder-&gt;find_commands ) {
      ...
   }</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of Commandable::Finder looks for functions that define commands, where each command is provided by an individual sub in a given package.</p> <h2>ATTRIBUTES</h2>
<pre>   use Commandable::Finder::SubAttributes ':attrs';
   sub command_example
      :Command_description(&quot;An example of a command&quot;)
   {
      ...
   }
</pre>
<p>Properties about each command are stored as attributes on the named function, using Attribute::Storage.</p>
<p>The following attributes are available on the calling package when imported with the &quot;:attrs&quot; symbol:</p> <h3>Command_description</h3>
<pre>   :Command_description(&quot;description text&quot;)
</pre>
<p>Gives a plain string description text for the command.</p> <h3>Command_arg</h3>
<pre>   :Command_arg(&quot;argname&quot;, &quot;description&quot;)
</pre>
<p>Gives a named argument for the command and its description.</p>
<p>If the name is suffixed by a &quot;?&quot;, this argument is optional. (The &quot;?&quot; itself will be removed from the name).</p>
<p>If the name is suffixed by &quot;...&quot;, this argument is slurpy. (The &quot;...&quot; itself will be removed from the name).</p> <h3>Command_opt</h3>
<pre>   :Command_opt(&quot;optname&quot;, &quot;description&quot;)
   :Command_opt(&quot;optname&quot;, &quot;description&quot;, &quot;default&quot;)
</pre>
<p>Gives a named option for the command and its description.</p>
<p>If the name contains &quot;|&quot; characters it provides multiple name aliases for the same option.</p>
<p>If the name field ends in a &quot;=&quot; character, a value is expected for the option. It can either be parsed from the next input token, or after an &quot;=&quot; sign of the same token:</p>

<pre>   --optname VALUE
   --optname=VALUE
</pre>
<p>If the name field ends in a &quot;@&quot; character, a value is expected for the option and can be specified multiple times. All the values will be collected into an ARRAY reference.</p>
<p>If the name field ends in a &quot;+&quot; character, the option can be specified multiple times and the total count will be used as the value.</p>
<p>If the name field ends in a &quot;!&quot; character, the option is negatable. An option name of &quot;--no-OPTNAME&quot; is recognised and will reset the value to &quot;undef&quot;. By setting a default of some true value (e.g. 1) you can detect if this has happened.</p>
<p>An optional third argument may be present to specify a default value, if not provided by the invocation.</p> <h2>GLOBAL OPTION ATTRIBUTES</h2>
<p><i>Since version 0.14</i> this module also allows attaching attributes to package variables in the package that stores the subroutines (often &quot;main&quot;), which will then be handled automatically as global options by the finder.</p>
<p>Remember that these have to be <i>package</i> variables (i.e. declared with &quot;our&quot;); lexical variables (declared with &quot;my&quot;) will not work.</p>

<pre>   our $VERBOSE
      :GlobalOption(&quot;verbose|v+&quot;, &quot;Increase the verbosity of status output&quot;);
</pre>
<p>This often serves as a convenient alternative to modules like Getopt::Long, because it integrates with the &quot;help&quot; command automatically.</p> <h3>GlobalOption</h3>
<pre>   :GlobalOption(&quot;optname&quot;, &quot;description&quot;)
</pre>
<p>Gives the name for this global option and its description. These are handled in the same way as for &quot;Command_opt&quot; given above, except that no default is handled here. Instead, if the variable already has a value that will be taken as its default.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $finder = Commandable::Finder::SubAttributes-&gt;new( %args )
</pre>
<p>Constructs a new instance of &quot;Commandable::Finder::SubAttributes&quot;.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>package =&gt; STR</dt> 
<dd>The name of the package to look in for command subs.</dd> 
<dt>name_prefix =&gt; STR</dt> 
<dd>Optional. Gives the name prefix to use to filter for subs that actually provide a command, and to strip off to find the name of the command. Default &quot;command_&quot;.</dd> 
<dt>underscore_to_hyphen =&gt; BOOL</dt> 
<dd>Optional. If true, sub names that contain underscores will be converted into hyphens. This is often useful in CLI systems, allowing commands to be typed with hyphenated names (e.g. &quot;get-thing&quot;) while the Perl sub that implements it is named with an underscores (e.g. &quot;command_get_thing&quot;). Defaults true, but can be disabled by passing a defined-but-false value such as 0 or ''.</dd>
</dl>
<p>Any additional arguments are passed to the &quot;configure&quot; method to be used as configuration options.</p> <h3>new_for_caller</h3> <h3>new_for_main</h3>
<pre>   $finder = Commandable::Finder::SubAttributes-&gt;new_for_caller( %args )
   $finder = Commandable::Finder::SubAttributes-&gt;new_for_main( %args )
</pre>
<p>Convenient wrapper constructors that pass either the caller's package name or &quot;main&quot; as the package name. Combined with the &quot;find_and_invoke_ARGV&quot; method these are particularly convenient for wrapper scripts:</p>

<pre>   #!/usr/bin/perl
   use v5.14;
   use warnings;
   use Commandable::Finder::SubAttributes ':attrs';
   exit Commandable::Finder::SubAttributes-&gt;new_for_main
      -&gt;find_and_invoke_ARGV;
   # command subs go here...
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
