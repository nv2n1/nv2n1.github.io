---
title: "Plack::Middleware::Proxy::AddVia(3)"
name: "plack-middleware-proxy-addvia"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-proxy-addvia/"
description: "Plack::Middleware::Proxy::AddVia – Adds the Via header for the current host."
---

<p>Plack::Middleware::Proxy::AddVia – Adds the Via header for the current host.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::App::Proxy;
  builder {
      enable "Proxy::AddVia";
      Plack::App::Proxy-&gt;new(host =&gt; "http://10.0.1.2:8080/")-&gt;to_app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Proxy::AddVia adds the &quot;Via&quot; header to the request and response, like mod_proxy's &quot;ProxyVia&quot; option.</p> <h2>AUTHOR</h2>
<p>Masahiro Honma &lt;hiratara@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Plack::App::Proxy</p>
