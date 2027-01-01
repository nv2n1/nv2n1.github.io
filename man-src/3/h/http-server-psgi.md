---
title: "HTTP::Server::PSGI(3)"
name: "http-server-psgi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-server-psgi/"
description: "HTTP::Server::PSGI – Standalone PSGI compatible HTTP server"
---

<p>HTTP::Server::PSGI – Standalone PSGI compatible HTTP server</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Server::PSGI;
  my $server = HTTP::Server::PSGI-&gt;new(
      host =&gt; "127.0.0.1",
      port =&gt; 9091,
      timeout =&gt; 120,
  );
  $server-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Server::PSGI is a standalone, single-process and PSGI compatible HTTP server implementations.</p>
<p>This server should be great for the development and testing, but might not be suitable for a production use.</p>
<p>Some features in HTTP/1.1, notably chunked requests, responses and pipeline requests are <b>NOT</b> supported, and it also does not support HTTP/0.9.</p>
<p>See Starman or uWSGI server if you want HTTP/1.1 and other features ready for a production use.</p> <h2>PREFORKING</h2>
<p>HTTP::Server::PSGI does <b>NOT</b> support preforking. See Starman or Starlet if you want a multi-process prefork web servers.</p> <h2>HARAKIRI SUPPORT</h2>
<p>This web server supports `psgix.harakiri` extension defined in the PSGI::Extensions.</p>
<p>This application is a non-forking single process web server (i.e. `psgi.multiprocess` is false), and if your application commits harakiri, the entire web server stops too. In case this behavior is not what you want, be sure to check `psgi.multiprocess` as well to enable harakiri only in the preforking servers such as Starman.</p>
<p>On the other hand, this behavior might be handy if you want to embed this module in your application and serve HTTP requests for only short period of time, then go back to your main program.</p> <h2>AUTHOR</h2>
<p>Kazuho Oku</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Handler::Standalone Starman Starlet</p>
