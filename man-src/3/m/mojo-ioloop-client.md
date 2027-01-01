---
title: "Mojo::IOLoop::Client(3)"
name: "mojo-ioloop-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-client/"
description: "Mojo::IOLoop::Client – Non-blocking TCP/IP and UNIX domain socket client"
---

<p>Mojo::IOLoop::Client – Non-blocking TCP/IP and UNIX domain socket client</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop::Client;
  # Create socket connection
  my $client = Mojo::IOLoop::Client-&gt;new;
  $client-&gt;on(connect =&gt; sub ($client, $handle) {...});
  $client-&gt;on(error =&gt; sub ($client, $err) {...});
  $client-&gt;connect(address =&gt; 'example.com', port =&gt; 80);
  # Start reactor if necessary
  $client-&gt;reactor-&gt;start unless $client-&gt;reactor-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::Client opens TCP/IP and UNIX domain socket connections for Mojo::IOLoop.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::Client inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connect</h3>
<pre>  $client-&gt;on(connect =&gt; sub ($client, $handle) {...});
</pre>
<p>Emitted once the connection is established.</p> <h3>error</h3>
<pre>  $client-&gt;on(error =&gt; sub ($client, $err) {...});
</pre>
<p>Emitted if an error occurs on the connection, fatal if unhandled.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::Client implements the following attributes.</p> <h3>reactor</h3>
<pre>  my $reactor = $client-&gt;reactor;
  $client     = $client-&gt;reactor(Mojo::Reactor::Poll-&gt;new);
</pre>
<p>Low-level event reactor, defaults to the &quot;reactor&quot; attribute value of the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::Client inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>can_nnr</h3>
<pre>  my $bool = Mojo::IOLoop::Client-&gt;can_nnr;
</pre>
<p>True if Net::DNS::Native 0.15+ is installed and non-blocking name resolution support enabled.</p> <h3>can_socks</h3>
<pre>  my $bool = Mojo::IOLoop::Client-&gt;can_socks;
</pre>
<p>True if IO::Socket::SOCKS 0.64+ is installed and SOCKS5 support enabled.</p> <h3>connect</h3>
<pre>  $client-&gt;connect(address =&gt; '127.0.0.1', port =&gt; 3000);
  $client-&gt;connect({address =&gt; '127.0.0.1', port =&gt; 3000});
</pre>
<p>Open a socket connection to a remote host. Note that non-blocking name resolution depends on Net::DNS::Native (0.15+), SOCKS5 support on IO::Socket::Socks (0.64), and TLS support on IO::Socket::SSL (2.009+).</p>
<p>These options are currently available:</p>
<dl> 
<dt>address</dt> 
<dd> <pre>  address =&gt; 'mojolicious.org'
    </pre> <p>Address or host name of the peer to connect to, defaults to 127.0.0.1.</p> </dd> 
<dt>handle</dt> 
<dd> <pre>  handle =&gt; $handle
    </pre> <p>Use an already prepared IO::Socket::IP object.</p> </dd> 
<dt>path</dt> 
<dd> <pre>  path =&gt; '/tmp/myapp.sock'
    </pre> <p>Path of UNIX domain socket to connect to.</p> </dd> 
<dt>port</dt> 
<dd> <pre>  port =&gt; 80
    </pre> <p>Port to connect to, defaults to 80 or 443 with &quot;tls&quot; option.</p> </dd> 
<dt>socket_options</dt> 
<dd> <pre>  socket_options =&gt; {LocalAddr =&gt; '127.0.0.1'}
    </pre> <p>Additional options for IO::Socket::IP when opening new connections.</p> </dd> 
<dt>socks_address</dt> 
<dd> <pre>  socks_address =&gt; '127.0.0.1'
    </pre> <p>Address or host name of SOCKS5 proxy server to use for connection.</p> </dd> 
<dt>socks_pass</dt> 
<dd> <pre>  socks_pass =&gt; 'secr3t'
    </pre> <p>Password to use for SOCKS5 authentication.</p> </dd> 
<dt>socks_port</dt> 
<dd> <pre>  socks_port =&gt; 9050
    </pre> <p>Port of SOCKS5 proxy server to use for connection.</p> </dd> 
<dt>socks_user</dt> 
<dd> <pre>  socks_user =&gt; 'sri'
    </pre> <p>Username to use for SOCKS5 authentication.</p> </dd> 
<dt>timeout</dt> 
<dd> <pre>  timeout =&gt; 15
    </pre> <p>Maximum amount of time in seconds establishing connection may take before getting canceled, defaults to 10.</p> </dd> 
<dt>tls</dt> 
<dd> <pre>  tls =&gt; 1
    </pre> <p>Enable TLS.</p> </dd> 
<dt>tls_ca</dt> 
<dd> <pre>  tls_ca =&gt; '/etc/tls/ca.crt'
    </pre> <p>Path to TLS certificate authority file.</p> </dd> 
<dt>tls_cert</dt> 
<dd> <pre>  tls_cert =&gt; '/etc/tls/client.crt'
    </pre> <p>Path to the TLS certificate file.</p> </dd> 
<dt>tls_key</dt> 
<dd> <pre>  tls_key =&gt; '/etc/tls/client.key'
    </pre> <p>Path to the TLS key file.</p> </dd> 
<dt>tls_options</dt> 
<dd> <pre>  tls_options =&gt; {SSL_alpn_protocols =&gt; ['foo', 'bar'], SSL_verify_mode =&gt; 0x00}
    </pre> <p>Additional options for IO::Socket::SSL.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
