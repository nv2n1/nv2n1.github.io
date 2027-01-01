---
title: "Mojolicious::Command::Author::cpanify(3)"
name: "mojolicious-command-author-cpanify"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-author-cpanify/"
description: "Mojolicious::Command::Author::cpanify – CPAN-ify command"
---

<p>Mojolicious::Command::Author::cpanify – CPAN-ify command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION cpanify [OPTIONS] [FILE]
    mojo cpanify -u sri -p secr3t Mojolicious-Plugin-MyPlugin-0.01.tar.gz
  Options:
    -h, --help                  Show this summary of available options
    -p, --password &lt;password&gt;   PAUSE password
    -u, --user &lt;name&gt;           PAUSE username</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::Author::cpanify uploads files to CPAN.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::Author::cpanify inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $cpanify-&gt;description;
  $cpanify        = $cpanify-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $cpanify-&gt;usage;
  $cpanify  = $cpanify-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::Author::cpanify inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $cpanify-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
