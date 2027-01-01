---
title: "Mojo::HelloWorld(3)"
name: "mojo-helloworld"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-helloworld/"
description: "Mojo::HelloWorld – Hello World!"
---

<p>Mojo::HelloWorld – Hello World!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::HelloWorld;
  my $hello = Mojo::HelloWorld-&gt;new;
  $hello-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::HelloWorld is the default Mojolicious application, used mostly for testing.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::HelloWorld inherits all attributes from Mojolicious.</p> <h2>METHODS</h2>
<p>Mojo::HelloWorld inherits all methods from Mojolicious and implements the following new ones.</p> <h3>startup</h3>
<pre>  $hello-&gt;startup;
</pre>
<p>Creates a catch-all route that renders a text message.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
