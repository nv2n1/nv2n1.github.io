---
title: "Plack::Middleware::Lint(3)"
name: "plack-middleware-lint"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-lint/"
description: "Plack::Middleware::Lint – Validate request and response"
---

<p>Plack::Middleware::Lint – Validate request and response</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Middleware::Lint;
  my $app = sub { ... }; # your app or middleware
  $app = Plack::Middleware::Lint-&gt;wrap($app);
  # Or from plackup
  plackup -e 'enable "Lint"' myapp.psgi</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Lint is a middleware component to validate request and response environment formats. You are strongly suggested to use this middleware when you develop a new framework adapter or a new PSGI web server that implements the PSGI interface.</p>
<p>This middleware is enabled by default when you run plackup or other launcher tools with the default environment <i>development</i> value.</p> <h2>DEBUGGING</h2>
<p>Because of how this middleware works, it may not be easy to debug Lint errors when you encounter one, unless you're writing a PSGI web server or a framework.</p>
<p>For example, when you're an application developer (user of some framework) and see errors like:</p>

<pre>  Body should be an array ref or filehandle at lib/Plack/Middleware/Lint.pm line XXXX
</pre>
<p>there's no clue about which line of <i>your application</i> produces that error.</p>
<p>We're aware of the issue, and have a plan to spit out more helpful errors to diagnose the issue. But until then, currently there are some workarounds to make this easier. For now, the easiest one would be to enable Plack::Middleware::REPL outside of the Lint middleware, like:</p>

<pre>  plackup -e 'enable &quot;REPL&quot;; enable &quot;Lint&quot;' app.psgi
</pre>
<p>so that the Lint errors are caught by the REPL shell, where you can inspect all the variables in the response.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Tokuhiro Matsuno</p> <h2>SEE ALSO</h2>
<p>Plack</p>
