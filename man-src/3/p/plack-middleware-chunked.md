---
title: "Plack::Middleware::Chunked(3)"
name: "plack-middleware-chunked"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-chunked/"
description: "Plack::Middleware::Chunked – Applies chunked encoding to the response body"
---

<p>Plack::Middleware::Chunked – Applies chunked encoding to the response body</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mostly from server implementations
  $app = Plack::Middleware::Chunked-&gt;wrap($app);</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Chunked is a middleware, or rather a library for PSGI server to automatically add chunked encoding to the response body when Content-Length is not set in the response header.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Rack::Chunked</p>
