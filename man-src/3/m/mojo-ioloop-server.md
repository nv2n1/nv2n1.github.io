---
title: "Mojo::IOLoop::Server(3)"
name: "mojo-ioloop-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-server/"
description: "Mojo::IOLoop::Server – Non-blocking TCP and UNIX domain socket server"
---

<p>Mojo::IOLoop::Server – Non-blocking TCP and UNIX domain socket server</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop::Server;
  # Create listen socket
  my $server = Mojo::IOLoop::Server-&gt;new;
  $server-&gt;on(accept =&gt; sub ($server, $handle) {...});
  $server-&gt;listen(port =&gt; 3000);
  # Start and stop accepting connections
  $server-&gt;start;
  $server-&gt;stop;
  # Start reactor if necessary
  $server-&gt;reactor-&gt;start unless $server-&gt;reactor-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::Server accepts TCP/IP and UNIX domain socket connections for Mojo::IOLoop.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::Server inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>accept</h3>
<pre>  $server-&gt;on(accept =&gt; sub ($server, $handle) {...});
</pre>
<p>Emitted for each accepted connection.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::Server implements the following attributes.</p> <h3>reactor</h3>
<pre>  my $reactor = $server-&gt;reactor;
  $server     = $server-&gt;reactor(Mojo::Reactor::Poll-&gt;new);
</pre>
<p>Low-level event reactor, defaults to the &quot;reactor&quot; attribute value of the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::Server inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>generate_port</h3>
<pre>  my $port = Mojo::IOLoop::Server-&gt;generate_port;
</pre>
<p>Find a free TCP port, primarily used for tests.</p> <h3>handle</h3>
<pre>  my $handle = $server-&gt;handle;
</pre>
<p>Get handle for server, usually an IO::Socket::IP object.</p> <h3>is_accepting</h3>
<pre>  my $bool = $server-&gt;is_accepting;
</pre>
<p>Check if connections are currently being accepted.</p> <h3>listen</h3>
<pre>  $server-&gt;listen(port =&gt; 3000);
  $server-&gt;listen({port =&gt; 3000});
</pre>
<p>Create a new listen socket. Note that TLS support depends on IO::Socket::SSL (2.009+).</p>
<p>These options are currently available:</p>
<dl> 
<dt>address</dt> 
<dd> <pre>  address =&gt; '127.0.0.1'
    </pre> <p>Local address to listen on, defaults to 0.0.0.0.</p> </dd> 
<dt>backlog</dt> 
<dd> <pre>  backlog =&gt; 128
    </pre> <p>Maximum backlog size, defaults to &quot;SOMAXCONN&quot;.</p> </dd> 
<dt>fd</dt> 
<dd> <pre>  fd =&gt; 3
    </pre> <p>File descriptor with an already prepared listen socket.</p> </dd> 
<dt>path</dt> 
<dd> <pre>  path =&gt; '/tmp/myapp.sock'
    </pre> <p>Path for UNIX domain socket to listen on.</p> </dd> 
<dt>port</dt> 
<dd> <pre>  port =&gt; 80
    </pre> <p>Port to listen on, defaults to a random port.</p> </dd> 
<dt>reuse</dt> 
<dd> <pre>  reuse =&gt; 1
    </pre> <p>Allow multiple servers to use the same port with the &quot;SO_REUSEPORT&quot; socket option.</p> </dd> 
<dt>single_accept</dt> 
<dd> <pre>  single_accept =&gt; 1
    </pre> <p>Only accept one connection at a time.</p> </dd> 
<dt>tls</dt> 
<dd> <pre>  tls =&gt; 1
    </pre> <p>Enable TLS.</p> </dd> 
<dt>tls_ca</dt> 
<dd> <pre>  tls_ca =&gt; '/etc/tls/ca.crt'
    </pre> <p>Path to TLS certificate authority file.</p> </dd> 
<dt>tls_cert</dt> 
<dd> <pre>  tls_cert =&gt; '/etc/tls/server.crt'
  tls_cert =&gt; {'mojolicious.org' =&gt; '/etc/tls/mojo.crt'}
    </pre> <p>Path to the TLS cert file, defaults to a built-in test certificate.</p> </dd> 
<dt>tls_key</dt> 
<dd> <pre>  tls_key =&gt; '/etc/tls/server.key'
  tls_key =&gt; {'mojolicious.org' =&gt; '/etc/tls/mojo.key'}
    </pre> <p>Path to the TLS key file, defaults to a built-in test key.</p> </dd> 
<dt>tls_options</dt> 
<dd> <pre>  tls_options =&gt; {SSL_alpn_protocols =&gt; ['foo', 'bar'], SSL_verify_mode =&gt; 0x00}
    </pre> <p>Additional options for IO::Socket::SSL.</p> </dd>
</dl> <h3>port</h3>
<pre>  my $port = $server-&gt;port;
</pre>
<p>Get port this server is listening on.</p> <h3>start</h3>
<pre>  $server-&gt;start;
</pre>
<p>Start or resume accepting connections.</p> <h3>stop</h3>
<pre>  $server-&gt;stop;
</pre>
<p>Stop accepting connections.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
