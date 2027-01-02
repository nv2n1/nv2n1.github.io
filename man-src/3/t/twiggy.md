---
title: "Twiggy(3)"
name: "twiggy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twiggy/"
description: "Twiggy – AnyEvent HTTP server for PSGI"
---

<p>Twiggy – AnyEvent HTTP server for PSGI</p> <h2>SYNOPSIS</h2>
<pre><code>  twiggy --listen :8080</code></pre><p>See "twiggy -h" for more details.</p><pre><code>  use Twiggy::Server;
  my $server = Twiggy::Server-&gt;new(
      host =&gt; $host,
      port =&gt; $port,
  );
  $server-&gt;register_service($app);
  AE::cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>Twiggy is a lightweight and fast HTTP server with unique features such as:</p>
<dl> 
<dt>PSGI</dt> 
<dd>Can run any PSGI applications. Fully supports <i>psgi.nonblocking</i> and <i>psgi.streaming</i> interfaces.</dd> 
<dt>AnyEvent</dt> 
<dd>This server uses AnyEvent and runs in a non-blocking event loop, so it's best to run event-driven web applications that runs I/O bound jobs or delayed responses such as long-poll, WebSocket or streaming content (server push). <p>This software used to be called Plack::Server::AnyEvent but was renamed to Twiggy.</p> </dd> 
<dt>Fast header parser</dt> 
<dd>Uses XS/C based HTTP header parser for the best performance. (optional, install the HTTP::Parser::XS module to enable it; see also Plack::HTTPParser for more information).</dd> 
<dt>Lightweight and Fast</dt> 
<dd>The memory required to run twiggy is 6MB and it can serve more than 4500 req/s with a single process on Perl 5.10 with MacBook Pro 13&quot; late 2009.</dd> 
<dt>Superdaemon aware</dt> 
<dd>Supports Server::Starter for hot deploy and graceful restarts. <p>To use it, instead of the usual:</p>  <pre>    plackup --server Twiggy --port 8111 app.psgi
    </pre> <p>install Server::Starter and use:</p>  <pre>    start_server --port 8111 -- plackup --server Twiggy app.psgi
    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are supported.</p>
<dl> 
<dt>TWIGGY_DEBUG</dt> 
<dd>Set to true to enable debug messages from Twiggy.</dd>
</dl> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Tokuhiro Matsuno</p>
<p>Yuval Kogman</p>
<p>Hideki Yamamura</p>
<p>Daisuke Maki</p> <h2>SEE ALSO</h2>
<p>Plack AnyEvent Tatsumaki</p>
