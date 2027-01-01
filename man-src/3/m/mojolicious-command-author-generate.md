---
title: "Mojolicious::Command::Author::generate(3)"
name: "mojolicious-command-author-generate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-author-generate/"
description: "Mojolicious::Command::Author::generate – Generator command"
---

<p>Mojolicious::Command::Author::generate – Generator command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION generate GENERATOR [OPTIONS]
    mojo generate app
    mojo generate lite-app</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::Author::generate lists available generators.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::Author::generate inherits all attributes from Mojolicious::Commands and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $generator-&gt;description;
  $generator      = $generator-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>hint</h3>
<pre>  my $hint   = $generator-&gt;hint;
  $generator = $generator-&gt;hint('Foo');
</pre>
<p>Short hint shown after listing available generator commands.</p> <h3>message</h3>
<pre>  my $msg    = $generator-&gt;message;
  $generator = $generator-&gt;message('Bar');
</pre>
<p>Short usage message shown before listing available generator commands.</p> <h3>namespaces</h3>
<pre>  my $namespaces = $generator-&gt;namespaces;
  $generator     = $generator-&gt;namespaces(['MyApp::Command::generate']);
</pre>
<p>Namespaces to search for available generator commands, defaults to Mojolicious::Command::Author::generate.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::Author::generate inherits all methods from Mojolicious::Commands and implements the following new ones.</p> <h3>help</h3>
<pre>  $generator-&gt;help('app');
</pre>
<p>Print usage information for generator command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
