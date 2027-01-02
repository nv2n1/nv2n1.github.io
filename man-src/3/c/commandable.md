---
title: "Commandable(3)"
name: "commandable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable/"
description: "\"Commandable\" – utilities for commandline-based programs"
---

<p>&quot;Commandable&quot; – utilities for commandline-based programs</p> <h2>DESCRIPTION</h2>
<p>This distribution contains a collection of utilities extracted from various commandline-based programs I have written, in the hope of trying to find a standard base to build these from in future.</p>
<p>Note that &quot;commandline&quot; does not necessarily mean &quot;plain-text running in a terminal&quot;; simply that the mode of operation is that the user types a textual representation of some action, and the program parses this text in order to perform it. This could equally apply to a command input text area in a GUI program.</p> <h2>PROGRAM STRUCTURE</h2>
<p>A typical program using this distribution would have a single instance of a &quot;finder&quot;, whose job is to work out the set of commands offered by the program. Various subclasses of finder are provided that use different techniques to locate the individual commands, depending on the structure provided by the program.</p>
<ul> <li>Commandable::Finder::SubAttributes - expects to find each command implemented as a subroutine within a single package. These subroutines should all have attributes that provide description text, and specifications of argument and option parsing. The code body of the subroutine is then used to implement the actual command.</li> <li>Commandable::Finder::MethodAttributes - a variant of the above which expects that commands are implemented as methods on an object instance.</li> <li>Commandable::Finder::Packages - expects to find each command implemented as an entire package, with (constant) subroutines to give the description text and argument and option parsing specifications. Another subroutine within the package actually implements the command.</li>
</ul>
<p>As the user requests that commands be executed, the text of each request is then wrapped in an instance of Commandable::Invocation. This is then passed to the finder instance to actually invoke a command by parsing its name, options and arguments, and run the actual code body.</p>

<pre>   my $finder = Commandable::Finder::...-&gt;new( ... );
   my $cinv = Commandable::Invocation-&gt;new( $text );
   $finder-&gt;find_and_invoke( $cinv );
</pre>
<p>The finder instance is not modified by individual invocations, and can be reused if the program wishes to provide some sort of multiple invocation ability; perhaps in the form of a REPL-like shell:</p>

<pre>   my $finder = ...
   while( my $text = &lt;STDIN&gt; ) {
      $finder-&gt;find_and_invoke( Commandable::Invocation-&gt;new( $text ) );
   }
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
