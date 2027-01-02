---
title: "Plack::App::Proxy(3)"
name: "plack-app-proxy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-proxy/"
description: "Plack::App::Proxy – proxy requests"
---

<p>Plack::App::Proxy – proxy requests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  # proxy all requests for /static to 127.0.0.1:80
  builder {
      mount "/static" =&gt; Plack::App::Proxy-&gt;new(remote =&gt; "http://127.0.0.1:80")-&gt;to_app;
  };
  # Call from other app
  my $proxy = Plack::App::Proxy-&gt;new-&gt;to_app;
  my $app = sub {
      my $env = shift;
      ...
      $env-&gt;{'plack.proxy.url'} = $url;
      $proxy-&gt;($env);
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::Proxy is a middleware-aware proxy application for Plack.</p> <h2>OPTIONS</h2>
<dl> 
<dt>remote</dt> 
<dd> <pre>  Plack::App::Proxy-&gt;new(remote =&gt; 'http://perl.org')-&gt;to_app;
    </pre> <p>Specifies the base remote URL to proxy requests to.</p>  <pre>  builder {
      mount &quot;/example&quot;,
          Plack::App::Proxy-&gt;new(remote =&gt; 'http://example.com/app/foo')-&gt;to_app;
  };
    </pre> <p>This proxies incoming requests for &quot;/example/bar&quot; proxied to &quot;http://example.com/app/foo/bar&quot;.</p> </dd> 
<dt>preserve_host_header</dt> 
<dd>Preserves the original Host header, which is useful when you do reverse proxying to the internal hosts.</dd> 
<dt>backend</dt> 
<dd>The HTTP backend to use. This dist comes with &quot;LWP&quot; and &quot;AnyEvent::HTTP&quot; backends. &quot;AnyEvent::HTTP&quot; is the default if no backend is specified.</dd> 
<dt>options</dt> 
<dd>The options for the HTTP backend instance.</dd>
</dl> <h2>MIDDLEWARE CONFIGURATIONS</h2>
<p>This application is just like a normal PSGI application and is middleware aware, which means you can modify proxy requests (and responses) using Plack middleware stack.</p>
<p>It also supports the following special environment variables:</p>
<dl> 
<dt>plack.proxy.url</dt> 
<dd>Overrides the proxy request URL.</dd> 
<dt>plack.proxy.remote</dt> 
<dd>Overrides the base URL path to proxy to.</dd>
</dl>
<p>For example, the following builder code allows you to proxy all GET requests for .png paths to the lolcat image (yes, a silly example) but proxies to the internal host otherwise.</p>

<pre>  my $mw = sub {
      my $app = shift;
      sub {
          my $env = shift;
          if ($env-&gt;{REQUEST_METHOD} eq 'GET' &amp;&amp; $env-&gt;{PATH_INFO} =~ /\.png$/) {
              $env-&gt;{'plack.proxy.url'} = 'http://lolcat.example.com/lol.png';
          }
          $app-&gt;($env);
      };
  };
  use Plack::Builder;
  builder {
      enable $mw;
      Plack::App::Proxy-&gt;new(remote =&gt; 'http://10.0.0.1:8080')-&gt;to_app;
  };
</pre> <h2>AUTHOR</h2>
<p>Lee Aylward</p>
<p>Masahiro Honma</p>
<p>Tatsuhiko Miyagawa</p>
<p>Jesse Luehrs</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Plack::Builder</p>
