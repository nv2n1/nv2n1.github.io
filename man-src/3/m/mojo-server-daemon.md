---
title: "Mojo::Server::Daemon(3)"
name: "mojo-server-daemon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-server-daemon/"
description: "Mojo::Server::Daemon – Non-blocking I/O HTTP and WebSocket server"
---

<p>Mojo::Server::Daemon – Non-blocking I/O HTTP and WebSocket server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Server::Daemon;
  my $daemon = Mojo::Server::Daemon-&gt;new(listen =&gt; ['http://*:8080']);
  $daemon-&gt;unsubscribe('request')-&gt;on(request =&gt; sub ($daemon, $tx) {
    # Request
    my $method = $tx-&gt;req-&gt;method;
    my $path   = $tx-&gt;req-&gt;url-&gt;path;
    # Response
    $tx-&gt;res-&gt;code(200);
    $tx-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $tx-&gt;res-&gt;body("$method request for $path!");
    # Resume transaction
    $tx-&gt;resume;
  });
  $daemon-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Server::Daemon is a full featured, highly portable non-blocking I/O HTTP and WebSocket server, with IPv6, TLS, SNI, Comet (long polling), keep-alive and multiple event loop support.</p>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (2.009+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;DEPLOYMENT&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>SIGNALS</h2>
<p>The Mojo::Server::Daemon process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Shut down server immediately.</p> <h2>EVENTS</h2>
<p>Mojo::Server::Daemon inherits all events from Mojo::Server.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Server::Daemon inherits all attributes from Mojo::Server and implements the following new ones.</p> <h3>acceptors</h3>
<pre>  my $acceptors = $daemon-&gt;acceptors;
  $daemon       = $daemon-&gt;acceptors(['6be0c140ef00a389c5d039536b56d139']);
</pre>
<p>Active acceptor ids.</p>

<pre>  # Check port
  mu $port = $daemon-&gt;ioloop-&gt;acceptor($daemon-&gt;acceptors-&gt;[0])-&gt;port;
</pre> <h3>backlog</h3>
<pre>  my $backlog = $daemon-&gt;backlog;
  $daemon     = $daemon-&gt;backlog(128);
</pre>
<p>Listen backlog size, defaults to &quot;SOMAXCONN&quot;.</p> <h3>inactivity_timeout</h3>
<pre>  my $timeout = $daemon-&gt;inactivity_timeout;
  $daemon     = $daemon-&gt;inactivity_timeout(5);
</pre>
<p>Maximum amount of time in seconds a connection with an active request can be inactive before getting closed, defaults to the value of the &quot;MOJO_INACTIVITY_TIMEOUT&quot; environment variable or 30. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>ioloop</h3>
<pre>  my $loop = $daemon-&gt;ioloop;
  $daemon  = $daemon-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to use for I/O operations, defaults to the global Mojo::IOLoop singleton.</p> <h3>keep_alive_timeout</h3>
<pre>  my $timeout = $daemon-&gt;keep_alive_timeout;
  $daemon     = $daemon-&gt;keep_alive_timeout(10);
</pre>
<p>Maximum amount of time in seconds a connection without an active request can be inactive before getting closed, defaults to the value of the &quot;MOJO_KEEP_ALIVE_TIMEOUT&quot; environment variable or 5. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>listen</h3>
<pre>  my $listen = $daemon-&gt;listen;
  $daemon    = $daemon-&gt;listen(['https://127.0.0.1:8080']);
</pre>
<p>Array reference with one or more locations to listen on, defaults to the value of the &quot;MOJO_LISTEN&quot; environment variable or &quot;http://*:3000&quot; (shortcut for &quot;http://0.0.0.0:3000&quot;).</p>

<pre>  # Listen on all IPv4 interfaces
  $daemon-&gt;listen(['http://*:3000']);
  # Listen on all IPv4 and IPv6 interfaces
  $daemon-&gt;listen(['http://[::]:3000']);
  # Listen on IPv6 interface
  $daemon-&gt;listen(['http://[::1]:4000']);
  # Listen on IPv4 and IPv6 interfaces
  $daemon-&gt;listen(['http://127.0.0.1:3000', 'http://[::1]:3000']);
  # Listen on UNIX domain socket &quot;/tmp/myapp.sock&quot; (percent encoded slash)
  $daemon-&gt;listen(['http+unix://%2Ftmp%2Fmyapp.sock']);
  # File descriptor, as used by systemd
  $daemon-&gt;listen(['http://127.0.0.1?fd=3']);
  # Allow multiple servers to use the same port (SO_REUSEPORT)
  $daemon-&gt;listen(['http://*:8080?reuse=1']);
  # Listen on two ports with HTTP and HTTPS at the same time
  $daemon-&gt;listen(['http://*:3000', 'https://*:4000']);
  # Use a custom certificate and key
  $daemon-&gt;listen(['https://*:3000?cert=/x/server.crt&amp;key=/y/server.key']);
  # Domain specific certificates and keys (SNI)
  $daemon-&gt;listen(
    ['https://*:3000?example.com_cert=/x/my.crt&amp;example.com_key=/y/my.key']);
  # Or even a custom certificate authority
  $daemon-&gt;listen(
    ['https://*:3000?cert=/x/server.crt&amp;key=/y/server.key&amp;ca=/z/ca.crt']);
</pre>
<p>These parameters are currently available:</p>
<dl> 
<dt>ca</dt> 
<dd> <pre>  ca=/etc/tls/ca.crt
    </pre> <p>Path to TLS certificate authority file used to verify the peer certificate.</p> </dd> 
<dt>cert</dt> 
<dd> <pre>  cert=/etc/tls/server.crt
  mojolicious.org_cert=/etc/tls/mojo.crt
    </pre> <p>Path to the TLS cert file, defaults to a built-in test certificate.</p> </dd> 
<dt>ciphers</dt> 
<dd> <pre>  ciphers=AES128-GCM-SHA256:RC4:HIGH:!MD5:!aNULL:!EDH
    </pre> <p>TLS cipher specification string. For more information about the format see &lt;https://www.openssl.org/docs/manmaster/man1/ciphers.html#CIPHER-STRINGS&gt;.</p> </dd> 
<dt>fd</dt> 
<dd> <pre>  fd=3
    </pre> <p>File descriptor with an already prepared listen socket.</p> </dd> 
<dt>key</dt> 
<dd> <pre>  key=/etc/tls/server.key
  mojolicious.org_key=/etc/tls/mojo.key
    </pre> <p>Path to the TLS key file, defaults to a built-in test key.</p> </dd> 
<dt>reuse</dt> 
<dd> <pre>  reuse=1
    </pre> <p>Allow multiple servers to use the same port with the &quot;SO_REUSEPORT&quot; socket option.</p> </dd> 
<dt>single_accept</dt> 
<dd> <pre>  single_accept=1
    </pre> <p>Only accept one connection at a time.</p> </dd> 
<dt>verify</dt> 
<dd> <pre>  verify=0x00
    </pre> <p>TLS verification mode.</p> </dd> 
<dt>version</dt> 
<dd> <pre>  version=TLSv1_2
    </pre> <p>TLS protocol version.</p> </dd>
</dl> <h3>max_clients</h3>
<pre>  my $max = $daemon-&gt;max_clients;
  $daemon = $daemon-&gt;max_clients(100);
</pre>
<p>Maximum number of accepted connections this server is allowed to handle concurrently, before stopping to accept new incoming connections, passed along to &quot;max_connections&quot; in Mojo::IOLoop.</p> <h3>max_requests</h3>
<pre>  my $max = $daemon-&gt;max_requests;
  $daemon = $daemon-&gt;max_requests(250);
</pre>
<p>Maximum number of keep-alive requests per connection, defaults to 100.</p> <h3>silent</h3>
<pre>  my $bool = $daemon-&gt;silent;
  $daemon  = $daemon-&gt;silent($bool);
</pre>
<p>Disable console messages.</p> <h2>METHODS</h2>
<p>Mojo::Server::Daemon inherits all methods from Mojo::Server and implements the following new ones.</p> <h3>ports</h3>
<pre>  my $ports = $daemon-&gt;ports;
</pre>
<p>Get all ports this server is currently listening on.</p>

<pre>  # All ports
  say for @{$daemon-&gt;ports};
</pre> <h3>run</h3>
<pre>  $daemon-&gt;run;
</pre>
<p>Run server and wait for &quot;SIGNALS&quot;.</p> <h3>start</h3>
<pre>  $daemon = $daemon-&gt;start;
</pre>
<p>Start or resume accepting connections through &quot;ioloop&quot;.</p>

<pre>  # Listen on random port
  my $port = $daemon-&gt;listen(['http://127.0.0.1'])-&gt;start-&gt;ports-&gt;[0];
  # Run multiple web servers concurrently
  my $daemon1 = Mojo::Server::Daemon-&gt;new(listen =&gt; ['http://*:3000'])-&gt;start;
  my $daemon2 = Mojo::Server::Daemon-&gt;new(listen =&gt; ['http://*:4000'])-&gt;start;
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>stop</h3>
<pre>  $daemon = $daemon-&gt;stop;
</pre>
<p>Stop accepting connections through &quot;ioloop&quot;.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_SERVER_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_SERVER_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
