---
title: "Net::Async::WebSocket::Server(3)"
name: "net-async-websocket-server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-websocket-server/"
description: "\"Net::Async::WebSocket::Server\" – serve WebSocket clients using \"IO::Async\""
---

<p>&quot;Net::Async::WebSocket::Server&quot; – serve WebSocket clients using &quot;IO::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   use Net::Async::WebSocket::Server;
   my $server = Net::Async::WebSocket::Server-&gt;new(
      on_client =&gt; sub {
         my ( undef, $client ) = @_;
         $client-&gt;configure(
            on_text_frame =&gt; sub {
               my ( $self, $frame ) = @_;
               $self-&gt;send_text_frame( $frame );
            },
         );
      }
   );
   my $loop = IO::Async::Loop-&gt;new;
   $loop-&gt;add( $server );
   await $server-&gt;listen(
      service =&gt; 3000,
   );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Listener accepts WebSocket connections. When a new connection arrives it will perform an initial handshake, and then pass the connection on to the continuation callback or method.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_client</h3>
<pre>   $self-&gt;on_client( $client );
   $on_client-&gt;( $self, $client );
</pre>
<p>Invoked when a new client connects and completes its initial handshake.</p>
<p>It will be passed a new instance of a Net::Async::WebSocket::Protocol object, wrapping the client connection.</p> <h3>on_handshake</h3>
<p>Invoked when a handshake has been requested.</p>

<pre>   $self-&gt;on_handshake( $client, $hs, $continue );
   $on_handshake-&gt;( $self, $client, $hs, $continue );
</pre>
<p>Calling $continue with a true value will complete the handshake, false will drop the connection.</p>
<p>This is useful for filtering on origin, for example:</p>

<pre>   on_handshake =&gt; sub {
      my ( $self, $client, $hs, $continue ) = @_;
      $continue-&gt;( $hs-&gt;req-&gt;origin eq &quot;http://localhost&quot; );
   }
</pre> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>on_client =&gt; CODE</dt> 
 
<dt>on_handshake =&gt; CODE</dt> 
<dd>CODE references for event handlers.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
