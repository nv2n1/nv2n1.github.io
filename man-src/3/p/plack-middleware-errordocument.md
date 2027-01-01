---
title: "Plack::Middleware::ErrorDocument(3)"
name: "plack-middleware-errordocument"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-errordocument/"
description: "Plack::Middleware::ErrorDocument – Set Error Document based on HTTP status code"
---

<p>Plack::Middleware::ErrorDocument – Set Error Document based on HTTP status code</p> <h2>SYNOPSIS</h2>
<pre><code>  # in app.psgi
  use Plack::Builder;
  builder {
      enable "Plack::Middleware::ErrorDocument",
          500 =&gt; '/uri/errors/500.html', 404 =&gt; '/uri/errors/404.html',
          subrequest =&gt; 1;
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::ErrorDocument allows you to customize error screen by setting paths (file system path or URI path) of error pages per status code.</p> <h2>CONFIGURATIONS</h2>
<dl> 
<dt>subrequest</dt> 
<dd>A boolean flag to serve error pages using a new GET sub request. Defaults to false, which means it serves error pages using file system path.  <pre>  builder {
      enable &quot;Plack::Middleware::ErrorDocument&quot;,
          502 =&gt; '/home/www/htdocs/errors/maint.html';
      enable &quot;Plack::Middleware::ErrorDocument&quot;,
          404 =&gt; '/static/404.html', 403 =&gt; '/static/403.html', subrequest =&gt; 1;
      $app;
  };
    </pre> <p>This configuration serves 502 error pages from file system directly assuming that's when you probably maintain database etc. but serves 404 and 403 pages using a sub request so your application can do some logic there like logging or doing suggestions.</p> <p>When using a subrequest, the subrequest should return a regular '200' response.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
