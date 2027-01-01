---
title: "Plack::Middleware::AccessLog::Timed(3)"
name: "plack-middleware-accesslog-timed"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-accesslog-timed/"
description: "Plack::Middleware::AccessLog::Timed – Logs requests with time and accurate body size"
---

<p>Plack::Middleware::AccessLog::Timed – Logs requests with time and accurate body size</p> <h2>SYNOPSIS</h2>
<pre><code>  # in app.psgi
  use Plack::Builder;
  builder {
      enable "Plack::Middleware::AccessLog::Timed",
          format =&gt; "%v %h %l %u %t \"%r\" %&gt;s %b %D";
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::AccessLog::Timed is a subclass of Plack::Middleware::AccessLog but uses a wrapped body handle to get the actual response body size %b (even if it's not a chunk of array or a real filehandle) and the time taken to serve the request: %T or %D.</p>
<p>This wraps the response body output stream to capture the time taken for the PSGI server to read the whole response body.</p>
<p>This would mean, if the middleware is in use, it will prevent some server-side optimizations like <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2) from working, as well as middleware like Plack::Middleware::ContentLength can't guess the body size out of the file handle.</p>
<p>If all you want is to capture the time taken in your PSGI application and do not want the wrapped body behavior described above, consider instead applying Plack::Middleware::Runtime and using Plack::Middleware::AccessLog to log the &quot;X-Runtime&quot; header.</p> <h2>CONFIGURATION</h2>
<p>Same as Plack::Middleware::AccessLog.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware::AccessLog</p>
<p>Plack::Middleware::Runtime</p>
