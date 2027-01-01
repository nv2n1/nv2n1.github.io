---
title: "Mojolicious::Command::Author::generate::makefile(3)"
name: "mojolicious-command-author-generate-makefile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-author-generate-makefile/"
description: "Mojolicious::Command::Author::generate::makefile – Makefile generator command"
---

<p>Mojolicious::Command::Author::generate::makefile – Makefile generator command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION generate makefile [OPTIONS]
    ./myapp.pl generate makefile
    mojo generate makefile
  Options:
    -h, --help   Show this summary of available options</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::Author::generate::makefile generates &quot;Makefile.PL&quot; files for applications.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::Author::generate::makefile inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $makefile-&gt;description;
  $makefile       = $makefile-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $makefile-&gt;usage;
  $makefile = $makefile-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::Author::generate::makefile inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $makefile-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
