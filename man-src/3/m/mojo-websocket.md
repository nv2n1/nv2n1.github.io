---
title: "Mojo::WebSocket(3)"
name: "mojo-websocket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-websocket/"
description: "Mojo::WebSocket – The WebSocket protocol"
---

<p>Mojo::WebSocket – The WebSocket protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::WebSocket qw(WS_TEXT build_frame parse_frame);
  my $bytes = build_frame 0, 1, 0, 0, 0, WS_TEXT, 'Hello World!';
  my $frame = parse_frame \$bytes, 262144;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::WebSocket implements the WebSocket protocol as described in RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;. Note that 64-bit frames require a Perl with support for quads or they are limited to 32-bit.</p> <h2>FUNCTIONS</h2>
<p>Mojo::WebSocket implements the following functions, which can be imported individually.</p> <h3>build_frame</h3>
<pre>  my $bytes = build_frame $masked, $fin, $rsv1, $rsv2, $rsv3, $op, $payload;
</pre>
<p>Build WebSocket frame.</p>

<pre>  # Masked binary frame with FIN bit and payload
  say build_frame 1, 1, 0, 0, 0, WS_BINARY, 'Hello World!';
  # Text frame with payload but without FIN bit
  say build_frame 0, 0, 0, 0, 0, WS_TEXT, 'Hello ';
  # Continuation frame with FIN bit and payload
  say build_frame 0, 1, 0, 0, 0, WS_CONTINUATION, 'World!';
  # Close frame with FIN bit and without payload
  say build_frame 0, 1, 0, 0, 0, WS_CLOSE, '';
  # Ping frame with FIN bit and payload
  say build_frame 0, 1, 0, 0, 0, WS_PING, 'Test 123';
  # Pong frame with FIN bit and payload
  say build_frame 0, 1, 0, 0, 0, WS_PONG, 'Test 123';
</pre> <h3>challenge</h3>
<pre>  my $bool = challenge Mojo::Transaction::WebSocket-&gt;new;
</pre>
<p>Check WebSocket handshake challenge.</p> <h3>client_handshake</h3>
<pre>  my $tx = client_handshake Mojo::Transaction::HTTP-&gt;new;
</pre>
<p>Perform WebSocket handshake client-side.</p> <h3>parse_frame</h3>
<pre>  my $frame = parse_frame \$bytes, $limit;
</pre>
<p>Parse WebSocket frame.</p>

<pre>  # Parse single frame and remove it from buffer
  my $frame = parse_frame \$buffer, 262144;
  say &quot;FIN: $frame-&gt;[0]&quot;;
  say &quot;RSV1: $frame-&gt;[1]&quot;;
  say &quot;RSV2: $frame-&gt;[2]&quot;;
  say &quot;RSV3: $frame-&gt;[3]&quot;;
  say &quot;Opcode: $frame-&gt;[4]&quot;;
  say &quot;Payload: $frame-&gt;[5]&quot;;
</pre> <h3>server_handshake</h3>
<pre>  my $tx = server_handshake Mojo::Transaction::HTTP-&gt;new;
</pre>
<p>Perform WebSocket handshake server-side.</p> <h2>CONSTANTS</h2>
<p>Mojo::WebSocket implements the following constants, which can be imported individually.</p> <h3>WS_BINARY</h3>
<p>Opcode for &quot;Binary&quot; frames.</p> <h3>WS_CLOSE</h3>
<p>Opcode for &quot;Close&quot; frames.</p> <h3>WS_CONTINUATION</h3>
<p>Opcode for &quot;Continuation&quot; frames.</p> <h3>WS_PING</h3>
<p>Opcode for &quot;Ping&quot; frames.</p> <h3>WS_PONG</h3>
<p>Opcode for &quot;Pong&quot; frames.</p> <h3>WS_TEXT</h3>
<p>Opcode for &quot;Text&quot; frames.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_WEBSOCKET_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_WEBSOCKET_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
