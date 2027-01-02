---
title: "Net::Async::WebSocket::Client(3)"
name: "net-async-websocket-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-websocket-client/"
description: "\"Net::Async::WebSocket::Client\" – connect to a WebSocket server using \"IO::Async\""
---

<p>&quot;Net::Async::WebSocket::Client&quot; – connect to a WebSocket server using &quot;IO::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   use Net::Async::WebSocket::Client;
   my $client = Net::Async::WebSocket::Client-&gt;new(
      on_text_frame =&gt; sub {
         my ( $self, $frame ) = @_;
         print $frame;
      },
   );
   my $loop = IO::Async::Loop-&gt;new;
   $loop-&gt;add( $client );
   await $client-&gt;connect( url =&gt; "ws://$HOST:$PORT/" );
   await $client-&gt;send_text_frame( "Hello, world!\n" );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Net::Async::WebSocket::Protocol connects to a WebSocket server to establish a WebSocket connection for passing frames.</p> <h2>METHODS</h2>
<p>The following methods documented in an &quot;await&quot; expression return Future instances.</p> <h3>connect</h3>
<pre>   await $self-&gt;connect( %params );
</pre>
<p>Connect to a WebSocket server. Takes the following named parameters:</p>
<dl> 
<dt>url =&gt; STRING</dt> 
<dd>URL to provide to WebSocket handshake. This is also used to infer the host and service name (port number) if not otherwise supplied.</dd> 
<dt>req =&gt; Protocol::WebSocket::Request</dt> 
<dd>Optional. If provided, gives the Protocol::WebSocket::Request instance used for performing the handshake.</dd>
</dl>
<p>The returned Future returns the client instance itself, making it useful in chaining constructors.</p> <h3>connect (void)</h3>
<pre>   $self-&gt;connect( %params );
</pre>
<p>When not returning a &quot;Future&quot;, the following additional parameters provide continuations:</p>
<dl> 
<dt>on_connected =&gt; CODE</dt> 
<dd>CODE reference to invoke when the handshaking is complete.</dd>
</dl> <h3>connect_handle</h3>
<pre>   await $client-&gt;connect_handle( $handle, %params );
</pre>
<p>Sets the read and write handles to the IO reference given, then performs the initial handshake using the parameters given. These are as for &quot;connect&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
