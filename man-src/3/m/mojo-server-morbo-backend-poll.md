---
title: "Mojo::Server::Morbo::Backend::Poll(3)"
name: "mojo-server-morbo-backend-poll"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-morbo-backend-poll/"
description: "Mojo::Server::Morbo::Backend::Poll – Morbo default backend"
---

<p>Mojo::Server::Morbo::Backend::Poll – Morbo default backend</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::Morbo::Backend::Poll;
  my $backend = Mojo::Server::Morbo::Backend::Poll-&gt;new;
  if (my $files = $backend-&gt;modified_files) {
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Morbo::Backend::Poll is the default backend for Mojo::Server::Morbo.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Morbo::Backend::Poll inherits all attributes from Mojo::Server::Morbo::Backend.</p> <h2>METHODS</h2>
<p>Mojo::Server::Morbo::Backend::Poll inherits all methods from Mojo::Server::Morbo::Backend and implements the following new ones.</p> <h3>modified_files</h3>
<pre>  my $files = $backend-&gt;modified_files;
</pre>
<p>Check file size and mtime to determine which files have changed, this is not particularly efficient, but very portable.</p>

<pre>  # All files that have been modified
  say for @{$backend-&gt;modified_files};
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
