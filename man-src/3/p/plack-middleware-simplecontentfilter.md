---
title: "Plack::Middleware::SimpleContentFilter(3)"
name: "plack-middleware-simplecontentfilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-simplecontentfilter/"
description: "Plack::Middleware::SimpleContentFilter – Filters response content"
---

<p>Plack::Middleware::SimpleContentFilter – Filters response content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable "Plack::Middleware::SimpleContentFilter",
          filter =&gt; sub { s/Foo/Bar/g; };
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p><b>This middleware should be considered as a demo. Running this against</b> <b>your application might break your HTML unless you code the filter</b> <b>callback carefully</b>.</p>
<p>Plack::Middleware::SimpleContentFilter is a simple content text filter to run against response body. This middleware is only enabled against responses with &quot;text/*&quot; Content-Type.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
