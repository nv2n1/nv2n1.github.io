---
title: "AnyEvent::WebSocket::Message(3)"
name: "anyevent-websocket-message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-websocket-message/"
description: "AnyEvent::WebSocket::Message – WebSocket message for AnyEvent"
---

<p>AnyEvent::WebSocket::Message – WebSocket message for AnyEvent</p> <h2>VERSION</h2>
<p>version 0.55</p> <h2>SYNOPSIS</h2>
<pre><code> $connection-&gt;send(
   AnyEvent::WebSocket::Message-&gt;new(body =&gt; "some message"),
 );
 
 $connection-&gt;on(each_message =&gt; sub {
   my($connection, $message) = @_;
   if($message-&gt;is_text || $message-&gt;is_binary)
   {
     my $body = $message-&gt;body;
   }
 });</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class represent a single WebSocket message. They are the objects that come through from the other end of your AnyEvent::WebSocket::Connection instance. They can also be sent through that class using its &quot;send&quot; method.</p> <h2>ATTRIBUTES</h2> <h3>body</h3>
<p>The body or payload of the message.</p> <h3>opcode</h3>
<p>The integer code for the type of message.</p> <h2>METHODS</h2> <h3>decoded_body</h3>
<pre> my $body = $message-&gt;decoded_body;
</pre>
<p>Returns the body decoded from UTF-8.</p> <h3>is_text</h3>
<pre> my $bool = $message-&gt;is_text;
</pre>
<p>True if the message is text.</p> <h3>is_binary</h3>
<pre> my $bool = $message-&gt;is_binary;
</pre>
<p>True if the message is binary.</p> <h3>is_close</h3>
<pre> my $bool = $message-&gt;is_close;
</pre>
<p>True if the message is a close message.</p> <h3>is_ping</h3>
<pre> my $bool = $message-&gt;is_ping
</pre>
<p>True if the message is a ping.</p> <h3>is_pong</h3>
<pre> my $bool = $message-&gt;is_pong;
</pre>
<p>True if the message is a pong.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::WebSocket::Client</li> <li>AnyEvent::WebSocket::Connection</li> <li>AnyEvent::WebSocket::Server</li> <li>AnyEvent</li> <li>RFC 6455 The WebSocket Protocol &lt;http://tools.ietf.org/html/rfc6455&gt;</li>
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
