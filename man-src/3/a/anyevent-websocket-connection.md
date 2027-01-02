---
title: "AnyEvent::WebSocket::Connection(3)"
name: "anyevent-websocket-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-websocket-connection/"
description: "AnyEvent::WebSocket::Connection – WebSocket connection for AnyEvent"
---

<p>AnyEvent::WebSocket::Connection – WebSocket connection for AnyEvent</p> <h2>VERSION</h2>
<p>version 0.55</p> <h2>SYNOPSIS</h2>
<pre><code> # send a message through the websocket...
 $connection-&gt;send('a message');
 
 # receive message from the websocket...
 $connection-&gt;on(each_message =&gt; sub {
   # $connection is the same connection object
   # $message isa AnyEvent::WebSocket::Message
   my($connection, $message) = @_;
   ...
 });
 
 # handle a closed connection...
 $connection-&gt;on(finish =&gt; sub {
   # $connection is the same connection object
   my($connection) = @_;
   ...
 });
 
 # close an opened connection
 # (can do this either inside or outside of
 # a callback)
 $connection-&gt;close;
(See AnyEvent::WebSocket::Client or AnyEvent::WebSocket::Server on how to create a connection)</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a WebSocket connection with a remote server or a client.</p>
<p>If the connection object falls out of scope then the connection will be closed gracefully.</p>
<p>This class was created for a client to connect to a server via AnyEvent::WebSocket::Client, and was later extended to work on the server side via AnyEvent::WebSocket::Server. Once a WebSocket connection is established, the API for both client and server is identical.</p> <h2>ATTRIBUTES</h2> <h3>handle</h3>
<p>The underlying AnyEvent::Handle object used for the connection. WebSocket handshake MUST be already completed using this handle. You should not use the handle directly after creating AnyEvent::WebSocket::Connection object.</p>
<p>Usually only useful for creating server connections, see below.</p> <h3>masked</h3>
<p>If set to true, it masks outgoing frames. The default is false.</p> <h3>subprotocol</h3>
<p>The subprotocol returned by the server. If no subprotocol was requested, it may be &quot;undef&quot;.</p> <h3>max_payload_size</h3>
<p>The maximum payload size for received frames. Currently defaults to whatever Protocol::WebSocket defaults to.</p> <h3>max_fragments</h3>
<p>The maximum number of fragments for received frames. Currently defaults to whatever Protocol::WebSocket defaults to.</p> <h3>close_code</h3>
<p>If provided by the other side, the code that was provided when the connection was closed.</p> <h3>close_reason</h3>
<p>If provided by the other side, the reason for closing the connection.</p> <h3>close_error</h3>
<p>If the connection is closed due to a network error, this will hold the message.</p> <h2>METHODS</h2> <h3>send</h3>
<pre> $connection-&gt;send($message);
</pre>
<p>Send a message to the other side. $message may either be a string (in which case a text message will be sent), or an instance of AnyEvent::WebSocket::Message.</p> <h3>on</h3>
<pre> $connection-&gt;on(each_message =&gt; $cb);
 $connection-&gt;on(each_message =&gt; $cb);
 $connection-&gt;on(finish =&gt; $cb);
</pre>
<p>Register a callback to a particular event.</p>
<p>For each event $connection is the AnyEvent::WebSocket::Connection and and $message is an AnyEvent::WebSocket::Message (if available).</p>
<p>Returns a coderef that unregisters the callback when invoked.</p>

<pre> my $cancel = $connection-&gt;on( each_message =&gt; sub { ...  });
 
 # later on...
 $cancel-&gt;();
</pre>
<p><i>each_message</i></p>

<pre> $cb-&gt;($connection, $message, $unregister)
</pre>
<p>Called each time a message is received from the WebSocket. $unregister is a coderef that removes this callback from the active listeners when invoked.</p>
<p><i>next_message</i></p>

<pre> $cb-&gt;($connection, $message)
</pre>
<p>Called only for the next message received from the WebSocket.</p>
<p>[0.49]</p>
<p>Adding a next_message callback from within a next_message callback will result in a callback called on the next message instead of the current one. There was a bug in previous versions where the callback would be called immediately after current set of callbacks with the same message.</p>
<p><i>parse_error</i></p>

<pre> $cb-&gt;($connection, $text_error_message)
</pre>
<p>Called if there is an error parsing a message sent from the remote end. After this callback is called, the connection will be closed. Among other possible errors, this event will trigger if a frame has a payload which is larger that &quot;max_payload_size&quot;.</p>
<p><i>finish</i></p>

<pre> $cb-&gt;($connection, $message)
</pre>
<p>Called when the connection is terminated. If the connection is terminated due to an error, the message will be provided as the second argument. On a cleanly closed connection this will be `undef`.</p> <h3>close</h3>
<pre> $connection-&gt;close;
 $connection-&gt;close($code);
 $connection-&gt;close($code, $reason);
</pre>
<p>Close the connection. You may optionally provide a code and a reason. See section 5.5.1 &lt;https://tools.ietf.org/html/rfc6455#section-5.5.1&gt; and section 7.4.1 &lt;https://tools.ietf.org/html/rfc6455#section-7.4.1&gt; of RFC6455.</p>
<p>The code is a 16-bit unsigned integer value that indicates why you close the connection. By default the code is 1000.</p>
<p>The reason is a character string (not an octet string) that further describes why you close the connection. By default the reason is an empty string.</p> <h2>SERVER CONNECTIONS</h2>
<p>Although written originally to work with AnyEvent::WebSocket::Client, this class was designed to be used for either client or server WebSocket connections. For details, contact the author and/or take a look at the source for AnyEvent::WebSocket::Client and the examples that come with Protocol::WebSocket.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::WebSocket::Client</li> <li>AnyEvent::WebSocket::Message</li> <li>AnyEvent::WebSocket::Server</li> <li>AnyEvent</li> <li>RFC 6455 The WebSocket Protocol &lt;http://tools.ietf.org/html/rfc6455&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Toshio Ito (debug-ito, TOSHIOITO)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Kivanc Yazan (KYZN)</p>
<p>Yanick Champoux (YANICK)</p>
<p>Fayland Lam (FAYLAND)</p>
<p>Daniel Kamil Kozar (xavery)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
