---
title: "Minion::Command::minion(3)"
name: "minion-command-minion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-command-minion/"
description: "Minion::Command::minion – Minion command"
---

<p>Minion::Command::minion – Minion command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION minion COMMAND [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Command::minion lists available Minion commands.</p> <h2>ATTRIBUTES</h2>
<p>Minion::Command::minion inherits all attributes from Mojolicious::Commands and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $minion-&gt;description;
  $minion         = $minion-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>hint</h3>
<pre>  my $hint = $minion-&gt;hint;
  $minion  = $minion-&gt;hint('Foo');
</pre>
<p>Short hint shown after listing available Minion commands.</p> <h3>message</h3>
<pre>  my $msg = $minion-&gt;message;
  $minion = $minion-&gt;message('Bar');
</pre>
<p>Short usage message shown before listing available Minion commands.</p> <h3>namespaces</h3>
<pre>  my $namespaces = $minion-&gt;namespaces;
  $minion        = $minion-&gt;namespaces(['MyApp::Command::minion']);
</pre>
<p>Namespaces to search for available Minion commands, defaults to Minion::Command::minion.</p> <h2>METHODS</h2>
<p>Minion::Command::minion inherits all methods from Mojolicious::Commands and implements the following new ones.</p> <h3>help</h3>
<pre>  $minion-&gt;help('app');
</pre>
<p>Print usage information for Minion command.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
