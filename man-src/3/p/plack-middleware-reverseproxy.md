---
title: "Plack::Middleware::ReverseProxy(3)"
name: "plack-middleware-reverseproxy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-reverseproxy/"
description: "Plack::Middleware::ReverseProxy – Supports app to run as a reverse proxy backend"
---

<p>Plack::Middleware::ReverseProxy – Supports app to run as a reverse proxy backend</p> <h2>SYNOPSIS</h2>
<pre><code>  builder {
      enable_if { $_[0]-&gt;{REMOTE_ADDR} eq '127.0.0.1' } 
          "Plack::Middleware::ReverseProxy";
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::ReverseProxy resets some HTTP headers, which changed by reverse-proxy. You can specify the reverse proxy address and stop fake requests using 'enable_if' directive in your app.psgi.</p> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl itself.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009-2019 Tatsuhiko Miyagawa</p> <h2>AUTHOR</h2>
<p>This module is originally written by Kazuhiro Osawa as HTTP::Engine::Middleware::ReverseProxy for HTTP::Engine.</p>
<p>Nobuo Danjou</p>
<p>Masahiro Nagano</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>HTTP::Engine::Middleware::ReverseProxy</p>
<p>Plack</p>
<p>Plack::Middleware</p>
<p>Plack::Middleware::Conditional</p>
