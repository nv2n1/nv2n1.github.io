---
title: "Plack::App::Directory(3)"
name: "plack-app-directory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-directory/"
description: "Plack::App::Directory – Serve static files from document root with directory index"
---

<p>Plack::App::Directory – Serve static files from document root with directory index</p> <h2>SYNOPSIS</h2>
<pre><code>  # app.psgi
  use Plack::App::Directory;
  my $app = Plack::App::Directory-&gt;new({ root =&gt; "/path/to/htdocs" })-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>This is a static file server PSGI application with directory index a la Apache's mod_autoindex.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>root</dt> 
<dd>Document root directory. Defaults to the current directory.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::App::File</p>
