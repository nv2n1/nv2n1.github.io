---
title: "Mojo::Server::Morbo::Backend(3)"
name: "mojo-server-morbo-backend"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-morbo-backend/"
description: "Mojo::Server::Morbo::Backend – Morbo backend base class"
---

<p>Mojo::Server::Morbo::Backend – Morbo backend base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Server::Morbo::Backend::Inotify:
  use Mojo::Base 'Mojo::Server::Morbo::Backend';
  sub modified_files {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Morbo::Backend is an abstract base class for Morbo backends, like Mojo::Server::Morbo::Backend::Poll.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Morbo::Backend implements the following attributes.</p> <h3>watch</h3>
<pre>  my $watch = $backend-&gt;watch;
  $backend  = $backend-&gt;watch(['/home/sri/my_app']);
</pre>
<p>Files and directories to watch for changes, defaults to the application script as well as the &quot;lib&quot; and &quot;templates&quot; directories in the current working directory.</p> <h3>watch_timeout</h3>
<pre>  my $timeout = $backend-&gt;watch_timeout;
  $backend    = $backend-&gt;watch_timeout(10);
</pre>
<p>Maximum amount of time in seconds a backend may block when waiting for files to change, defaults to the value of the &quot;MOJO_MORBO_TIMEOUT&quot; environment variable or 1.</p> <h2>METHODS</h2>
<p>Mojo::Server::Morbo::Backend inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>modified_files</h3>
<pre>  my $files = $backend-&gt;modified_files;
</pre>
<p>Check if files from &quot;watch&quot; have been modified since the last check and return an array reference with the results. Meant to be overloaded in a subclass.</p>

<pre>  # All files that have been modified
  say for @{$backend-&gt;modified_files};
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
