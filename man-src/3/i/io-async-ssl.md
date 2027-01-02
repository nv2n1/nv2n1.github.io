---
title: "IO::Async::SSL(3)"
name: "io-async-ssl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-ssl/"
description: "\"IO::Async::SSL\" – use SSL/TLS with IO::Async"
---

<p>&quot;IO::Async::SSL&quot; – use SSL/TLS with IO::Async</p> <h2>SYNOPSIS</h2>
<pre><code> use IO::Async::Loop;
 use IO::Async::SSL;
 my $loop = IO::Async::Loop-&gt;new();
 $loop-&gt;SSL_connect(
    host     =&gt; "www.example.com",
    service  =&gt; "https",
    on_stream =&gt; sub {
       my ( $stream ) = @_;
       $stream-&gt;configure(
          on_read =&gt; sub {
             ...
          },
       );
       $loop-&gt;add( $stream );
       ...
    },
    on_resolve_error =&gt; sub { print STDERR "Cannot resolve - $_[0]\n"; },
    on_connect_error =&gt; sub { print STDERR "Cannot connect\n"; },
    on_ssl_error     =&gt; sub { print STDERR "Cannot negotiate SSL - $_[-1]\n"; },
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module extends existing IO::Async classes with extra methods to allow the use of SSL or TLS-based connections using IO::Socket::SSL. It does not directly provide any methods or functions of its own.</p>
<p>Primarily, it provides &quot;SSL_connect&quot; and &quot;SSL_listen&quot;, which yield &quot;IO::Socket::SSL&quot;-upgraded socket handles or IO::Async::Stream instances, and two forms of &quot;SSL_upgrade&quot; to upgrade an existing TCP connection to use SSL.</p>
<p>As an additional convenience, if the &quot;SSL_verify_mode&quot; and &quot;SSL_ca_*&quot; options are omitted, the module will attempt to provide them by querying the result of IO::Socket::SSL's &quot;default_ca&quot; function. Otherwise, the module will print a warning and set &quot;SSL_VERIFY_NONE&quot; instead.</p> <h2>LOOP METHODS</h2>
<p>The following extra methods are added to IO::Async::Loop.</p> <h3>SSL_upgrade</h3>
<pre>   ( $stream or $socket ) = $loop-&gt;SSL_upgrade( %params )-&gt;get;
</pre>
<p>This method upgrades a given stream filehandle into an SSL-wrapped stream, returning a future which will yield the given stream object or socket.</p>
<p>Takes the following parameters:</p>
<dl> 
<dt>handle =&gt; IO::Async::Stream | IO</dt> 
<dd>The &quot;IO::Async::Stream&quot; object containing the IO handle of an already-established connection to act as the transport for SSL; or the plain IO socket handle itself. <p>If an &quot;IO::Async::Stream&quot; is passed it will have the &quot;reader&quot; and &quot;writer&quot; functions set on it suitable for SSL use, and will be returned as the result from the future.</p> <p>If a plain socket handle is passed, that will be returned from the future instead.</p> </dd> 
<dt>SSL_server =&gt; BOOL</dt> 
<dd>If true, indicates this is the server side of the connection.</dd>
</dl>
<p>In addition, any parameter whose name starts &quot;SSL_&quot; will be passed to the &quot;IO::Socket::SSL&quot; constructor.</p>
<p>The following legacy callback arguments are also supported, in case the returned future is not used:</p>
<dl> 
<dt>on_upgraded =&gt; CODE</dt> 
<dd>A continuation that is invoked when the socket has been successfully upgraded to SSL. It will be passed an instance of an &quot;IO::Socket::SSL&quot;, which will have appropriate SSL-compatible reader/writer functions attached.  <pre> $on_upgraded-&gt;( $sslsocket )
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>A continuation that is invoked if &quot;IO::Socket::SSL&quot; detects an error while negotiating the upgrade.  <pre> $on_error-&gt;( $! )
    </pre> </dd>
</dl> <h3>SSL_connect</h3>
<pre>   $stream = $loop-&gt;SSL_connect( %params )-&gt;get;
</pre>
<p>This method performs a non-blocking connection to a given address or set of addresses, upgrades the socket to SSL, then yields a &quot;IO::Async::Stream&quot; object when the SSL handshake is complete.</p>
<p>It takes all the same arguments as &quot;IO::Async::Loop::connect()&quot;. Any argument whose name starts &quot;SSL_&quot; will be passed on to the IO::Socket::SSL constructor rather than the Loop's &quot;connect&quot; method. It is not required to pass the &quot;socktype&quot; option, as SSL implies this will be &quot;stream&quot;.</p>
<p>This method can also upgrade an existing &quot;IO::Async::Stream&quot; or subclass instance given as the &quot;handle&quot; argument, by setting the &quot;reader&quot; and &quot;writer&quot; functions.</p> <h3>SSL_connect (void)</h3>
<pre>   $loop-&gt;SSL_connect( %params,
      on_connected =&gt; sub { ... },
      on_stream =&gt; sub { ... },
   );
</pre>
<p>When not returning a future, this method also supports the &quot;on_connected&quot; and &quot;on_stream&quot; continuations.</p>
<p>In addition, the following arguments are then required:</p>
<dl> 
<dt>on_ssl_error =&gt; CODE</dt> 
<dd>A continuation that is invoked if &quot;IO::Socket::SSL&quot; detects an SSL-based error once the actual stream socket is connected.</dd>
</dl>
<p>If the &quot;on_connected&quot; continuation is used, the socket handle it yields will be a &quot;IO::Socket::SSL&quot;, which must be wrapped in &quot;IO::Async::SSLStream&quot; to be used by &quot;IO::Async&quot;. The &quot;on_stream&quot; continuation will already yield such an instance.</p> <h3>SSL_listen</h3>
<pre>   $loop-&gt;SSL_listen( %params )-&gt;get;
</pre>
<p>This method sets up a listening socket using the addresses given, and will invoke the callback each time a new connection is accepted on the socket and the SSL handshake has been completed. This can be either the &quot;on_accept&quot; or &quot;on_stream&quot; continuation; &quot;on_socket&quot; is not supported.</p>
<p>It takes all the same arguments as &quot;IO::Async::Loop::listen()&quot;. Any argument whose name starts &quot;SSL_&quot; will be passed on to the IO::Socket::SSL constructor rather than the Loop's &quot;listen&quot; method. It is not required to pass the &quot;socktype&quot; option, as SSL implies this will be &quot;stream&quot;.</p>
<p>In addition, the following arguments are rquired:</p>
<dl> 
<dt>on_ssl_error =&gt; CODE</dt> 
<dd>A continuation that is invoked if &quot;IO::Socket::SSL&quot; detects an SSL-based error once the actual stream socket is connected.</dd>
</dl>
<p>The underlying IO::Socket::SSL socket will also require the server key and certificate for a server-mode socket. See its documentation for more details.</p>
<p>If the &quot;on_accept&quot; continuation is used, the socket handle it yields will be a &quot;IO::Socket::SSL&quot;, which must be wrapped in &quot;IO::Async::SSLStream&quot; to be used by &quot;IO::Async&quot;. The &quot;on_stream&quot; continuation will already yield such an instance.</p> <h2>STREAM PROTOCOL METHODS</h2>
<p>The following extra methods are added to IO::Async::Protocol::Stream.</p> <h3>SSL_upgrade</h3>
<pre>   $protocol-&gt;SSL_upgrade( %params )-&gt;get;
</pre>
<p>A shortcut to calling &quot;$loop-&gt;SSL_upgrade&quot;. This method will unconfigure the &quot;transport&quot; of the Protocol, upgrade its underlying filehandle to SSL, then reconfigure it again with SSL reader and writer functions on it. It takes the same arguments as &quot;$loop-&gt;SSL_upgrade&quot;, except that the &quot;handle&quot; argument is not required as it's taken from the Protocol's &quot;transport&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
