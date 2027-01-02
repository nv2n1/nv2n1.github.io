---
title: "Commandable::Command(3)"
name: "commandable-command"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-command/"
description: "\"Commandable::Command\" – represent metadata for an invokable command"
---

<p>&quot;Commandable::Command&quot; – represent metadata for an invokable command</p> <h2>DESCRIPTION</h2>
<p>Objects in this class are returned by a Commandable::Finder instance to represent individual commands that exist.</p> <h2>ACCESSORS</h2>
<p>The following simple methods return metadata fields about the command</p> <h3>name</h3> <h3>description</h3>
<pre>   $name = $command-&gt;name;
   $desc = $command-&gt;description;
</pre>
<p>Strings giving the short name (to be used on a commandline), and descriptive text for the command.</p> <h3>arguments</h3>
<pre>   @args = $command-&gt;arguments;
</pre>
<p>A (possibly-empty) list of argument metadata structures.</p> <h3>options</h3>
<pre>   %opts = $command-&gt;options;
</pre>
<p>A (possibly-empty) kvlist of option metadata structures.</p> <h3>package</h3>
<pre>   $pkg = $command-&gt;package;
</pre>
<p>The package name as a plain string.</p> <h3>code</h3>
<pre>   $sub = $command-&gt;code;
</pre>
<p>A CODE reference to the code actually implementing the command.</p> <h2>METHODS</h2> <h3>parse_invocation</h3>
<p><i>Since version 0.12</i> this method has been moved to Commandable::Finder.</p> <h2>ARGUMENT SPECIFICATIONS</h2>
<p>Each argument specification is given by an object having the following structure:</p> <h3>name</h3> <h3>description</h3>
<pre>   $name = $argspec-&gt;name;
   $desc = $argspec-&gt;description;
</pre>
<p>Text strings for the user, used to generate the help text.</p> <h3>optional</h3>
<pre>   $bool = $argspec-&gt;optional;
</pre>
<p>If false, the option is mandatory and an error is raised if no value is provided for it. If true, it is optional and if absent an &quot;undef&quot; will passed instead.</p> <h3>slurpy</h3>
<pre>   $bool = $argspec-&gt;slurpy;
</pre>
<p>If true, the argument will be passed as an ARRAY reference containing the entire remaining list of tokens provided by the user.</p> <h2>OPTION SPECIFICATIONS</h2>
<p>Each option specification is given by an object having the following structure:</p> <h3>name</h3>
<pre>   $name = $optspec-&gt;name;
</pre>
<p>A string giving the primary human-readable name of the option.</p> <h3>keyname</h3>
<pre>   $keyname = $optspec-&gt;keyname;
</pre>
<p>A string giving the name this option will be given in the options hash provided to the command subroutine. This is generated from the human-readable name, but hyphens are converted to underscores, to make it simpler to use as a hash key in Perl code.</p> <h3>names</h3>
<pre>   @names = $optspec-&gt;names;
</pre>
<p>A list containing the name plus all the aliases this option is known by.</p> <h3>description</h3>
<pre>   $desc = $optspec-&gt;description;
</pre>
<p>A text string containing information for the user, used to generate the help text.</p> <h3>mode</h3>
<pre>   $mode = $optspec-&gt;mode;
</pre>
<p>A string that describes the behaviour of the option.</p>
<p>&quot;set&quot; options do not expect a value to be suppled by the user, and will store a true value in the options hash if present.</p>
<p>&quot;value&quot; options take a value from the rest of the token, or the next token.</p>

<pre>   --opt=value
   --opt value
</pre>
<p>&quot;multi_value&quot; options can be supplied more than once; values are pushed into an ARRAY reference which is passed in the options hash.</p>
<p>&quot;inc&quot; options may be supplied more than once; each occurance will increment the stored value by one.</p> <h3>default</h3>
<pre>   $val = $optspec-&gt;default;
</pre>
<p>A value to provide in the options hash if the user did not specify a different one.</p> <h3>negatable</h3>
<pre>   $bool = $optspec-&gt;negatable;
</pre>
<p>If true, also accept a &quot;--no-OPT&quot; option to reset the value of the option to &quot;undef&quot;.</p> <h3>typespec</h3>
<p><i>Since version 0.13</i> no longer supported.</p> <h3>matches</h3>
<pre>   $re = $optspec-&gt;matches;
</pre>
<p>If defined, gives a precompiled regexp that any user-supplied value must conform to.</p>
<p>A few shortcuts are provided, which are used if the provided name ends in &quot;=i&quot; (for &quot;integer&quot;), &quot;=u&quot; (for &quot;unsigned integer&quot;, i.e. non-negative) or &quot;=f&quot; (for &quot;float&quot;).</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
