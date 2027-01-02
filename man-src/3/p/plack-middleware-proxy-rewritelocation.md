---
title: "Plack::Middleware::Proxy::RewriteLocation(3)"
name: "plack-middleware-proxy-rewritelocation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-proxy-rewritelocation/"
description: "Plack::Middleware::Proxy::RewriteLocation – Rewrites redirect headers"
---

<p>Plack::Middleware::Proxy::RewriteLocation – Rewrites redirect headers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::App::Proxy;
  builder {
      enable "Proxy::RewriteLocation";
      Plack::App::Proxy-&gt;new(remote =&gt; "http://10.0.1.2:8080/")-&gt;to_app;
  };
  ### or, if mounting (i.e. URLMap) the proxied site at /foo
  builder {
      enable "Proxy::RewriteLocation", url_map =&gt; [ '/foo' =&gt; http://10.0.1.2:8080' ];
      mount '/foo' =&gt; Plack::App::Proxy-&gt;new(remote =&gt; "http://10.0.1.2:8080/")-&gt;to_app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Proxy::RewriteLocation rewrites the &quot;Location&quot; header in the response when the remote host redirects using its own headers, like mod_proxy's &quot;ProxyPassReverse&quot; option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>url_map (arrayref)</dt> 
<dd>If given, will account for mounted (URLMapped) Proxy apps when rewriting &quot;Location&quot; headers. Will be applied in order, stopping at the first successful match with the remote &quot;Location&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa Robert Buels</p> <h2>SEE ALSO</h2>
<p>Plack::App::Proxy</p>
