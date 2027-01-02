---
title: "Mojolicious::Command::fastcgi(3)"
name: "mojolicious-command-fastcgi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-fastcgi/"
description: "Mojolicious::Command::fastcgi – FastCGI Command"
---

<p>Mojolicious::Command::fastcgi – FastCGI Command</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Command::fastcgi;
  my $fastcgi = Mojolicious::Command::fastcgi-&gt;new;
  $fastcgi-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::fastcgi is a command interface to Mojo::Server::FastCGI.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::FastCGI inherits all attributes from Mojo::Command and implements the following new ones.</p> <h3>&quot;description&quot;</h3>
<pre>  my $description = $fastcgi-&gt;description;
  $fastcgi        = $fastcgi-&gt;description('Foo!');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>&quot;usage&quot;</h3>
<pre>  my $usage = $fastcgi-&gt;usage;
  $fastcgi  = $fastcgi-&gt;usage('Foo!');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::fastcgi inherits all methods from Mojo::Command and implements the following new ones.</p> <h3>&quot;run&quot;</h3>
<pre>  $fastcgi-&gt;run;
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
