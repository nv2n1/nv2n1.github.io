---
title: "Plack::Middleware::ContentMD5(3)"
name: "plack-middleware-contentmd5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-contentmd5/"
description: "Plack::Middleware::ContentMD5 – Automatically sets the Content-MD5 header on all String bodies"
---

<p>Plack::Middleware::ContentMD5 – Automatically sets the Content-MD5 header on all String bodies</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable "Plack::Middleware::ContentMD5";
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Automatically sets the Content-MD5 header on all String bodies</p> <h2>AUTHOR</h2>
<p>Fayland Lam</p>
