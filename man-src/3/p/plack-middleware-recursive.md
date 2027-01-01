---
title: "Plack::Middleware::Recursive(3)"
name: "plack-middleware-recursive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-recursive/"
description: "Plack::Middleware::Recursive – Allows PSGI apps to include or forward requests recursively"
---

<p>Plack::Middleware::Recursive – Allows PSGI apps to include or forward requests recursively</p> <h2>SYNOPSIS</h2>
<pre><code>  # with Builder
  enable "Recursive";
  # in apps
  my $res = $env-&gt;{'plack.recursive.include'}-&gt;("/new_path");
  # Or, use exceptions
  my $app = sub {
      # ...
      Plack::Recursive::ForwardRequest-&gt;throw("/new_path");
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Recursive allows PSGI applications to recursively include or forward requests to other paths. Applications can make use of callbacks stored in &quot;$env-&gt;{'plack.recursive.include'}&quot; to <i>include</i> another path to get the response (whether it's an array ref or a code ref depending on your application), or throw an exception Plack::Recursive::ForwardRequest anywhere in the code to <i>forward</i> the current request (i.e. abort the current and redo the request).</p> <h2>EXCEPTIONS</h2>
<p>This middleware passes through unknown exceptions to the outside middleware stack, so if you use this middleware with other exception handlers such as Plack::Middleware::StackTrace or Plack::Middleware::HTTPExceptions, be sure to wrap this so Plack::Middleware::Recursive gets as inner as possible.</p> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Masahiro Honma</p> <h2>SEE ALSO</h2>
<p>Plack Plack::Middleware::HTTPExceptions</p>
<p>The idea, code and interface are stolen from Rack::Recursive and paste.recursive.</p>
