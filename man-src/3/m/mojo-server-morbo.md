---
title: "Mojo::Server::Morbo(3)"
name: "mojo-server-morbo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-morbo/"
description: "Mojo::Server::Morbo – Tonight at 11...DOOOOOOOOOOOOOOOM!"
---

<p>Mojo::Server::Morbo – Tonight at 11...DOOOOOOOOOOOOOOOM!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::Morbo;
  my $morbo = Mojo::Server::Morbo-&gt;new;
  $morbo-&gt;run('/home/sri/myapp.pl');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Morbo is a full featured, self-restart capable non-blocking I/O HTTP and WebSocket server, built around the very well tested and reliable Mojo::Server::Daemon, with IPv6, TLS, SNI, UNIX domain socket, Comet (long polling), keep-alive and multiple event loop support. Note that the server uses signals for process management, so you should avoid modifying signal handlers in your applications.</p>
<p>To start applications with it you can use the morbo script.</p>

<pre>  $ morbo ./myapp.pl
  Web application available at http://127.0.0.1:3000
</pre>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (2.009+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>SIGNALS</h2>
<p>The Mojo::Server::Morbo process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Shut down server immediately.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Morbo implements the following attributes.</p> <h3>backend</h3>
<pre>  my $backend = $morbo-&gt;backend;
  $morbo      = $morbo-&gt;backend(Mojo::Server::Morbo::Backend::Poll-&gt;new);
</pre>
<p>Backend, usually a Mojo::Server::Morbo::Backend::Poll object.</p> <h3>daemon</h3>
<pre>  my $daemon = $morbo-&gt;daemon;
  $morbo     = $morbo-&gt;daemon(Mojo::Server::Daemon-&gt;new);
</pre>
<p>Mojo::Server::Daemon object this server manages.</p> <h3>silent</h3>
<pre>  my $bool = $morbo-&gt;silent;
  $morbo   = $morbo-&gt;silent($bool);
</pre>
<p>Disable console messages, defaults to a true value.</p> <h2>METHODS</h2>
<p>Mojo::Server::Morbo inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>run</h3>
<pre>  $morbo-&gt;run('script/my_app');
</pre>
<p>Run server for application and wait for &quot;SIGNALS&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
