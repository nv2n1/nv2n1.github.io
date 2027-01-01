---
title: "Plack::App::PSGIBin(3)"
name: "plack-app-psgibin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-psgibin/"
description: "Plack::App::PSGIBin – Run .psgi files from a directory"
---

<p>Plack::App::PSGIBin – Run .psgi files from a directory</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::PSGIBin;
  use Plack::Builder;
  my $app = Plack::App::PSGIBin-&gt;new(root =&gt; "/path/to/psgi/scripts")-&gt;to_app;
  builder {
      mount "/psgi" =&gt; $app;
  };
  # Or from the command line
  plackup -MPlack::App::PSGIBin -e 'Plack::App::PSGIBin-&gt;new(root =&gt; "/path/psgi/scripts")-&gt;to_app'</code></pre><h2>DESCRIPTION</h2>
<p>This application loads <i>.psgi</i> files (or actually whichever filename extensions) from the root directory and run it as a PSGI application. Suppose you have a directory containing &quot;foo.psgi&quot; and &quot;bar.psgi&quot;, map this application to &quot;/app&quot; with Plack::App::URLMap and you can access them via the URL:</p>

<pre>  http://example.com/app/foo.psgi
  http://example.com/app/bar.psgi
</pre>
<p>to load them. You can rename the file to the one without &quot;.psgi&quot; extension to make the URL look nicer, or use the URL rewriting tools like Plack::Middleware::Rewrite to do the same thing.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::App::CGIBin</p>
