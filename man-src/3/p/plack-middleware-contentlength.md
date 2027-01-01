---
title: "Plack::Middleware::ContentLength(3)"
name: "plack-middleware-contentlength"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-contentlength/"
description: "Plack::Middleware::ContentLength – Adds Content-Length header automatically"
---

<p>Plack::Middleware::ContentLength – Adds Content-Length header automatically</p> <h2>SYNOPSIS</h2>
<pre><code>  # in app.psgi
  builder {
      enable "Plack::Middleware::ContentLength";
      $app;
  }
  # Or in Plack::Handler::*
  $app = Plack::Middleware::ContentLength-&gt;wrap($app);</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::ContentLength is a middleware that automatically adds &quot;Content-Length&quot; header when it's appropriate i.e. the response has a content body with calculable size (array of chunks or a real filehandle).</p>
<p>This middleware can also be used as a library from PSGI server implementations to automatically set &quot;Content-Length&quot; rather than in the end user level.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Rack::ContentLength</p>
