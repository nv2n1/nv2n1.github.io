---
title: "Commandable::Finder(3)"
name: "commandable-finder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-finder/"
description: "\"Commandable::Finder\" – an interface for discovery of Commandable::Commands"
---

<p>&quot;Commandable::Finder&quot; – an interface for discovery of Commandable::Commands</p> <h2>SYNOPSIS</h2>
<pre><code>   use Commandable::Finder::...;
   my $finder = Commandable::Finder::...-&gt;new(
      ...
   );
   $finder-&gt;find_and_invoke( Commandable::Invocation-&gt;new( $text ) );</code></pre><h2>DESCRIPTION</h2>
<p>This base class is common to the various finder subclasses:</p>
<ul> <li>Commandable::Finder::SubAttributes</li> <li>Commandable::Finder::MethodAttributes</li> <li>Commandable::Finder::Packages</li>
</ul> <h2>METHODS</h2> <h3>configure</h3>
<pre>   $finder = $finder-&gt;configure( %conf );
</pre>
<p>Sets configuration options on the finder instance. Returns the finder instance itself, to permit easy chaining.</p>
<p>The following configuration options are recognised:</p>
<p><i>allow_multiple_commands</i></p>
<p>If enabled, the &quot;find_and_invoke&quot; method will permit multiple command invocations within a single call.</p>
<p><i>require_order</i></p>
<p>If enabled, stop processing options when the first non-option argument is seen.</p>
<p><i>bundling</i></p>
<p>If enabled, short (single-letter) options of simple boolean type can be combined into a single &quot;-abc...&quot; argument. Incrementable options can be specified multiple times (as common with things like &quot;-vvv&quot; for &quot;--verbose 3&quot;).</p> <h3>add_global_options</h3>
<pre>   $finder-&gt;add_global_options( @optspecs );
</pre>
<p><i>Since version 0.13.</i></p>
<p>Adds additional global options to the stored set.</p>
<p>Each is specified as a HASH reference containing keys to specify one option, in the same style as the per-command options used by Commandable::Finder::Packages.</p>
<p>In addition, each should also provide a key named &quot;into&quot;, whose value should be a SCALAR or CODE reference to be used for applying the value for the option when it is parsed. SCALAR references will be assigned to directly; CODE references will be invoked with the option's name and value as positional arguments:</p>

<pre>   $$into = $value;
   $into-&gt;( $name, $value );
</pre>
<p>This style permits a relatively easy upgrade from such modules as Getopt::Long, to handle global options.</p>

<pre>   GetOptions(
      'verbose|v+' =&gt; \my $VERBOSE,
      'silent|s'   =&gt; \my $SILENT,
   ) or exit 1;
</pre>
<p>Can now become</p>

<pre>   $finder-&gt;add_global_options(
      { name =&gt; &quot;verbose|v&quot;, mode =&gt; &quot;inc&quot;, into =&gt; \my $VERBOSE,
         description =&gt; &quot;Increase verbosity of output&quot; },
      { name =&gt; &quot;silent|s&quot;, into =&gt; \my $SILENT,
         description =&gt; &quot;Silence output entirely&quot; },
   );
</pre>
<p>with the added benefit of automated integration with the global &quot;help&quot; command, more consistent option parsing along with other command handling, and so on.</p> <h3>handle_global_options</h3>
<pre>   $finder-&gt;handle_global_options( $cinv );
</pre>
<p><i>Since version 0.13.</i></p>
<p>Extracts global options from the command invocation and process them into the &quot;into&quot; references previously supplied.</p>
<p>Normally it would not be necessary to invoke this directly, because the main &quot;find_and_invoke&quot; method does this anyway. It is provided in case the implementing program performs its own command handling or changes the logic in some other way.</p> <h3>find_commands</h3>
<pre>   @commands = $finder-&gt;find_commands;
</pre>
<p>Returns a list of command instances, in no particular order. Each will be an instance of Commandable::Command.</p> <h3>find_command</h3>
<pre>   $command = $finder-&gt;find_command( $cmdname );
</pre>
<p>Returns a command instance of the given name as an instance of Commandable::Command, or &quot;undef&quot; if there is none.</p> <h3>parse_invocation</h3>
<pre>   @vals = $finder-&gt;parse_invocation( $command, $cinv );
</pre>
<p><i>Since version 0.12.</i></p>
<p>Parses values out of a Commandable::Invocation instance according to the specification for the command's arguments. Returns a list of perl values suitable to pass into the function implementing the command.</p>
<p>This method will throw an exception if mandatory arguments are missing.</p> <h3>find_and_invoke</h3>
<pre>   $result = $finder-&gt;find_and_invoke( $cinv );
</pre>
<p>A convenient wrapper around the common steps of finding a command named after the initial token in a Commandable::Invocation, parsing arguments from it, and invoking the underlying implementation function.</p>
<p>If the &quot;allow_multiple_commands&quot; configuration option is set, it will repeatedly attempt to parse a command name followed by arguments and options while the invocation string is non-empty.</p> <h3>find_and_invoke_list</h3>
<pre>   $result = $finder-&gt;find_and_invoke_list( @tokens );
</pre>
<p>A further convenience around creating a Commandable::Invocation from the given list of values and using that to invoke a command.</p> <h3>find_and_invoke_ARGV</h3>
<pre>   $result = $finder-&gt;find_and_invoke_ARGV();
</pre>
<p>A further convenience around creating a Commandable::Invocation from the @ARGV array and using that to invoke a command. Often this allows an entire wrapper script to be created in a single line of code:</p>

<pre>   exit Commandable::Finder::SOMESUBCLASS-&gt;new( ... )
      -&gt;find_and_invoke_ARGV();
</pre> <h2>BUILTIN COMMANDS</h2>
<p>The following built-in commands are automatically provided.</p> <h3>help</h3>
<pre>   help
   help $commandname
</pre>
<p>With no arguments, prints a summary table of known command names and their descriptive text. If any global options have been registered, these are described as well.</p>
<p>With a command name argument, prints more descriptive text about that command, additionally detailing the arguments and options.</p>
<p>The package that implements a particular command can provide more output by implementing a method called &quot;commandable_more_help&quot;, which will take as a single argument the name of the command being printed. It should make use of the various printing methods in Commandable::Output to generate whatever extra output it wishes.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
