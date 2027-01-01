---
title: "Plack::Handler::HTTP::Server::PSGI(3)"
name: "plack-handler-http-server-psgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-http-server-psgi/"
description: "Plack::Handler::HTTP::Server::PSGI – adapter for HTTP::Server::PSGI"
---

<p>Plack::Handler::HTTP::Server::PSGI – adapter for HTTP::Server::PSGI</p> <h2>SYNOPSIS</h2>
<pre><code>  % plackup -s HTTP::Server::PSGI \
      --host 127.0.0.1 --port 9091 --timeout 120</code></pre><h2>BACKWARD COMPATIBLITY</h2>
<p>Since Plack 0.99_22 this handler doesn't support preforking configuration i.e. &quot;--max-workers&quot;. Use Starman or Starlet if you need preforking PSGI web server.</p> <h2>CONFIGURATIONS</h2>
<dl> 
<dt>host</dt> 
<dd>Host the server binds to. Defaults to all interfaces.</dd> 
<dt>port</dt> 
<dd>Port number the server listens on. Defaults to 8080.</dd> 
<dt>timeout</dt> 
<dd>Number of seconds a request times out. Defaults to 300.</dd> 
<dt>max-reqs-per-child</dt> 
<dd>Number of requests per worker to process. Defaults to 100.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kazuho Oku</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack HTTP::Server::PSGI</p>
