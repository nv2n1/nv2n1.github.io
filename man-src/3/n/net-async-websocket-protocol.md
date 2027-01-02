---
title: "Net::Async::WebSocket::Protocol(3)"
name: "net-async-websocket-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-websocket-protocol/"
description: "\"Net::Async::WebSocket::Protocol\" – send and receive WebSocket frames"
---

<p>&quot;Net::Async::WebSocket::Protocol&quot; – send and receive WebSocket frames</p> <h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Stream implements an established WebSocket connection, that has already completed its setup handshaking and is ready to pass frames.</p>
<p>Objects of this type would not normally be constructed directly. For WebSocket clients, see Net::Async::WebSocket::Client, which is a subclass of this. For WebSocket servers, see Net::Async::WebSocket::Server, which constructs objects in this class when it accepts a new connection and passes it to its event handler.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_text_frame</h3>
<pre>   $self-&gt;on_text_frame( $text );
   $on_text_frame-&gt;( $self, $text );
</pre>
<p>Invoked when a text frame is received. It is passed a Unicode character string formed by decoding the received UTF-8 bytes.</p> <h3>on_frame</h3>
<pre>   $self-&gt;on_frame( $text );
   $on_frame-&gt;( $self, $text );
</pre>
<p>A synonym for &quot;on_text_frame&quot;, provided for backward compatibility.</p>
<p>This may be removed in a later version.</p> <h3>on_binary_frame, on_ping_frame, on_pong_frame, on_close_frame</h3>
<pre>   $self-&gt;on_..._frame( $bytes );
   $on_..._frame-&gt;( $self, $bytes );
</pre>
<p>Invoked when other types of frame are received. These will be passed plain byte strings.</p> <h3>on_raw_frame</h3>
<pre>   $self-&gt;on_raw_frame( $frame, $bytes );
   $on_raw_frame-&gt;( $self, $frame, $bytes );
</pre>
<p>Invoked when a frame is received that does not have a specific handler defined of one of the above types. $frame will be an instance of Protocol::WebSocket::Frame.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>on_frame =&gt; CODE</dt> 
 
<dt>on_text_frame =&gt; CODE</dt> 
 
<dt>on_binary_frame, on_ping_frame, on_pong_frame, on_close_frame =&gt; CODE</dt> 
 
<dt>on_raw_frame =&gt; CODE</dt> 
<dd>CODE references for event handlers.</dd> 
<dt>masked =&gt; BOOL</dt> 
<dd>Whether frames constructed and sent by this instance will be masked.</dd>
</dl> <h2>METHODS</h2>
<p>The following methods documented in an &quot;await&quot; expression return Future instances.</p> <h3>send_frame</h3>
<pre>   await $self-&gt;send_frame( @args );
</pre>
<p>Sends a frame to the peer containing containing the given string. The arguments are passed to Protocol::WebSocket::Frame's &quot;new&quot; method.</p>
<p>This method is discouraged in favour of the more specific ones listed below, and is only provided for back-compatibility or for sending new frame types not recognised by the specific methods.</p> <h3>send_text_frame</h3>
<pre>   await $self-&gt;send_text_frame( $text, %params );
</pre>
<p>Sends a text frame to the peer. The given string will be treated as a Unicode character string, and sent as UTF-8 encoded bytes.</p>
<p>Any additional arguments will be passed as parameters to the underlying &quot;write&quot; in IO::Async::Stream call.</p> <h3>send_<i>TYPE</i>_frame</h3>
<pre>   await $self-&gt;send_binary_frame( $bytes, %params );
   await $self-&gt;send_ping_frame( $bytes, %params );
   await $self-&gt;send_pong_frame( $bytes, %params );
   await $self-&gt;send_close_frame( $bytes, %params );
</pre>
<p>Sends a frame of the given type to the peer.</p>
<p>Any additional arguments will be passed as parameters to the underlying &quot;write&quot; in IO::Async::Stream call.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
