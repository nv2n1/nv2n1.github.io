---
title: "Mojo::UserAgent::Proxy(3)"
name: "mojo-useragent-proxy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-useragent-proxy/"
description: "Mojo::UserAgent::Proxy – User agent proxy manager"
---

<p>Mojo::UserAgent::Proxy – User agent proxy manager</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::UserAgent::Proxy;
  my $proxy = Mojo::UserAgent::Proxy-&gt;new;
  $proxy-&gt;detect;
  say $proxy-&gt;http;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::UserAgent::Proxy manages proxy servers for Mojo::UserAgent.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::UserAgent::Proxy implements the following attributes.</p> <h3>http</h3>
<pre>  my $http = $proxy-&gt;http;
  $proxy   = $proxy-&gt;http('socks://sri:secret@127.0.0.1:8080');
</pre>
<p>Proxy server to use for HTTP and WebSocket requests.</p> <h3>https</h3>
<pre>  my $https = $proxy-&gt;https;
  $proxy    = $proxy-&gt;https('http://sri:secret@127.0.0.1:8080');
</pre>
<p>Proxy server to use for HTTPS and WebSocket requests.</p> <h3>not</h3>
<pre>  my $not = $proxy-&gt;not;
  $proxy  = $proxy-&gt;not(['localhost', 'intranet.mojolicious.org']);
</pre>
<p>Domains that don't require a proxy server to be used.</p> <h2>METHODS</h2>
<p>Mojo::UserAgent::Proxy inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>detect</h3>
<pre>  $proxy = $proxy-&gt;detect;
</pre>
<p>Check environment variables &quot;HTTP_PROXY&quot;, &quot;http_proxy&quot;, &quot;HTTPS_PROXY&quot;, &quot;https_proxy&quot;, &quot;NO_PROXY&quot; and &quot;no_proxy&quot; for proxy information. Automatic proxy detection can be enabled with the &quot;MOJO_PROXY&quot; environment variable.</p> <h3>is_needed</h3>
<pre>  my $bool = $proxy-&gt;is_needed('intranet.example.com');
</pre>
<p>Check if request for domain would use a proxy server.</p> <h3>prepare</h3>
<pre>  $proxy-&gt;prepare(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Prepare proxy server information for transaction.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
