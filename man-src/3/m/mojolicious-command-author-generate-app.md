---
title: "Mojolicious::Command::Author::generate::app(3)"
name: "mojolicious-command-author-generate-app"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-author-generate-app/"
description: "Mojolicious::Command::Author::generate::app – App generator command"
---

<p>Mojolicious::Command::Author::generate::app – App generator command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION generate app [OPTIONS] [NAME]
    mojo generate app
    mojo generate app TestApp
    mojo generate app My::TestApp
  Options:
    -h, --help   Show this summary of available options</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::Author::generate::app generates application directory structures for fully functional Mojolicious applications.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::Author::generate::app inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $app-&gt;description;
  $app            = $app-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $app-&gt;usage;
  $app      = $app-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::Author::generate::app inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $app-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
