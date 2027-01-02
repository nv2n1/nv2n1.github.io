---
title: "Plack::Middleware::Proxy::Connect(3)"
name: "plack-middleware-proxy-connect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-proxy-connect/"
description: "Plack::Middleware::Proxy::Connect – Handles the CONNECT method."
---

<p>Plack::Middleware::Proxy::Connect – Handles the CONNECT method.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::App::Proxy;
  builder {
      enable "Proxy::Connect";
      enable sub {
          my $app = shift;
          return sub {
              my $env = shift;
              ($env-&gt;{'plack.proxy.url'} = $env-&gt;{REQUEST_URI}) =~ s|^/||;
              $app-&gt;( $env );
          };
      };
      Plack::App::Proxy-&gt;new-&gt;to_app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Proxy::Connect handles the &quot;CONNECT&quot; method, like mod_proxy's &quot;AllowCONNECT&quot; option.</p>
<p>Plack::Middleware::Proxy::Connect runs on servers supporting <i>psgix.io</i>; Twiggy, Plack::Server::Coro, and so on.</p> <h2>AUTHOR</h2>
<p>Masahiro Honma &lt;hiratara@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Plack::App::Proxy</p>
