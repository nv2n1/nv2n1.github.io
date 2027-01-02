---
title: "Commandable::Finder::MethodAttributes(3)"
name: "commandable-finder-methodattributes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-finder-methodattributes/"
description: "\"Commandable::Finder::MethodAttributes\" – find commands stored as methods with attributes"
---

<p>&quot;Commandable::Finder::MethodAttributes&quot; – find commands stored as methods with attributes</p> <h2>SYNOPSIS</h2>
<pre><code>   use Commandable::Finder::MethodAttributes;
   my $object = SomeClass-&gt;new( ... );
   my $finder = Commandable::Finder::MethodAttributes-&gt;new(
      object =&gt; $object,
   );
   my $help_command = $finder-&gt;find_command( "help" );
   foreach my $command ( $finder-&gt;find_commands ) {
      ...
   }</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Commandable::Finder::SubAttributes looks for methods that define commands, where each command is provided by an individual method in a given class. It stores the object instance and arranges that each discovered command method will capture it, passing it as the first argument when invoked.</p>
<p>The attributes on each method are those given by &quot;Commandable::Finder::SubAttributes&quot; and are used in the same way here.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $finder = Commandable::Finder::MethodAttributes-&gt;new( %args )
</pre>
<p>Constructs a new instance of &quot;Commandable::Finder::MethodAttributes&quot;.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>object =&gt; OBJ</dt> 
<dd>An object reference. Its class will be used for searching for command methods. The instance itself is stored by the finder object and used to wrap each command method.</dd>
</dl>
<p>Any additional arguments are passed to the superclass constructor.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
