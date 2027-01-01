---
title: "Plack::Handler::Standalone(3)"
name: "plack-handler-standalone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-standalone/"
description: "Plack::Handler::Standalone – adapter for HTTP::Server::PSGI"
---

<p>Plack::Handler::Standalone – adapter for HTTP::Server::PSGI</p> <h2>SYNOPSIS</h2>
<pre><code>  % plackup -s Standalone \
      --host 127.0.0.1 --port 9091 --timeout 120</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Handler::Standalone is an adapter for default Plack server implementation HTTP::Server::PSGI. This is just an alias for Plack::Handler::HTTP::Server::PSGI.</p> <h2>SEE ALSO</h2>
<p>Plack::Handler::HTTP::Server::PSGI</p>
