---
title: "Mojo::Home(3)"
name: "mojo-home"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-home/"
description: "Mojo::Home – Home sweet home"
---

<p>Mojo::Home – Home sweet home</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Home;
  # Find and manage the project root directory
  my $home = Mojo::Home-&gt;new;
  $home-&gt;detect;
  say $home-&gt;child('templates', 'layouts', 'default.html.ep');
  say "$home";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Home is a container for home directories based on Mojo::File.</p> <h2>METHODS</h2>
<p>Mojo::Home inherits all methods from Mojo::File and implements the following new ones.</p> <h3>detect</h3>
<pre>  $home = $home-&gt;detect;
  $home = $home-&gt;detect('My::App');
</pre>
<p>Detect home directory from the value of the &quot;MOJO_HOME&quot; environment variable or the location of the application class.</p> <h3>rel_file</h3>
<pre>  my $path = $home-&gt;rel_file('foo/bar.html');
</pre>
<p>Return a new Mojo::Home object relative to the home directory.</p> <h2>OPERATORS</h2>
<p>Mojo::Home inherits all overloaded operators from Mojo::File.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
