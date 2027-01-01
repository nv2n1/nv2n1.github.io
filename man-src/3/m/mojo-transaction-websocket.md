---
title: "Mojo::Transaction::WebSocket(3)"
name: "mojo-transaction-websocket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-transaction-websocket/"
description: "Mojo::Transaction::WebSocket – WebSocket transaction"
---

<p>Mojo::Transaction::WebSocket – WebSocket transaction</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Transaction::WebSocket;
  # Send and receive WebSocket messages
  my $ws = Mojo::Transaction::WebSocket-&gt;new;
  $ws-&gt;send('Hello World!');
  $ws-&gt;on(message =&gt; sub ($ws, $msg) { say "Message: $msg" });
  $ws-&gt;on(finish =&gt; sub ($ws, $code, $reason) { say "WebSocket closed with status $code." });</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Transaction::WebSocket is a container for WebSocket transactions, based on RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt; and RFC 7692 &lt;https://tools.ietf.org/html/rfc7692&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Transaction::WebSocket inherits all events from Mojo::Transaction and can emit the following new ones.</p> <h3>binary</h3>
<pre>  $ws-&gt;on(binary =&gt; sub ($ws, $bytes) {...});
</pre>
<p>Emitted when a complete WebSocket binary message has been received.</p>

<pre>  $ws-&gt;on(binary =&gt; sub ($ws, $bytes) { say &quot;Binary: $bytes&quot; });
</pre> <h3>drain</h3>
<pre>  $ws-&gt;on(drain =&gt; sub ($ws) {...});
</pre>
<p>Emitted once all data has been sent.</p>

<pre>  $ws-&gt;on(drain =&gt; sub ($ws) { $ws-&gt;send(time) });
</pre> <h3>finish</h3>
<pre>  $ws-&gt;on(finish =&gt; sub ($ws, $code, $reason) {...});
</pre>
<p>Emitted when the WebSocket connection has been closed.</p> <h3>frame</h3>
<pre>  $ws-&gt;on(frame =&gt; sub ($ws, $frame) {...});
</pre>
<p>Emitted when a WebSocket frame has been received.</p>

<pre>  $ws-&gt;on(frame =&gt; sub ($ws, $frame) {
    say &quot;FIN: $frame-&gt;[0]&quot;;
    say &quot;RSV1: $frame-&gt;[1]&quot;;
    say &quot;RSV2: $frame-&gt;[2]&quot;;
    say &quot;RSV3: $frame-&gt;[3]&quot;;
    say &quot;Opcode: $frame-&gt;[4]&quot;;
    say &quot;Payload: $frame-&gt;[5]&quot;;
  });
</pre> <h3>json</h3>
<pre>  $ws-&gt;on(json =&gt; sub ($ws, $json) {...});
</pre>
<p>Emitted when a complete WebSocket message has been received, all text and binary messages will be automatically JSON decoded. Note that this event only gets emitted when it has at least one subscriber.</p>

<pre>  $ws-&gt;on(json =&gt; sub ($ws, $hash) { say &quot;Message: $hash-&gt;{msg}&quot; });
</pre> <h3>message</h3>
<pre>  $ws-&gt;on(message =&gt; sub ($ws, $msg) {...});
</pre>
<p>Emitted when a complete WebSocket message has been received, text messages will be automatically decoded. Note that this event only gets emitted when it has at least one subscriber.</p>

<pre>  $ws-&gt;on(message =&gt; sub ($ws, $msg) { say &quot;Message: $msg&quot; });
</pre> <h3>resume</h3>
<pre>  $tx-&gt;on(resume =&gt; sub ($tx) {...});
</pre>
<p>Emitted when transaction is resumed.</p> <h3>text</h3>
<pre>  $ws-&gt;on(text =&gt; sub ($ws, $bytes) {...});
</pre>
<p>Emitted when a complete WebSocket text message has been received.</p>

<pre>  $ws-&gt;on(text =&gt; sub ($ws, $bytes) { say &quot;Text: $bytes&quot; });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Transaction::WebSocket inherits all attributes from Mojo::Transaction and implements the following new ones.</p> <h3>compressed</h3>
<pre>  my $bool = $ws-&gt;compressed;
  $ws      = $ws-&gt;compressed($bool);
</pre>
<p>Compress messages with &quot;permessage-deflate&quot; extension.</p> <h3>established</h3>
<pre>  my $bool = $ws-&gt;established;
  $ws      = $ws-&gt;established($bool);
</pre>
<p>WebSocket connection established.</p> <h3>handshake</h3>
<pre>  my $handshake = $ws-&gt;handshake;
  $ws           = $ws-&gt;handshake(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>The original handshake transaction, usually a Mojo::Transaction::HTTP object.</p> <h3>masked</h3>
<pre>  my $bool = $ws-&gt;masked;
  $ws      = $ws-&gt;masked($bool);
</pre>
<p>Mask outgoing frames with XOR cipher and a random 32-bit key.</p> <h3>max_websocket_size</h3>
<pre>  my $size = $ws-&gt;max_websocket_size;
  $ws      = $ws-&gt;max_websocket_size(1024);
</pre>
<p>Maximum WebSocket message size in bytes, defaults to the value of the &quot;MOJO_MAX_WEBSOCKET_SIZE&quot; environment variable or 262144 (256KiB).</p> <h2>METHODS</h2>
<p>Mojo::Transaction::WebSocket inherits all methods from Mojo::Transaction and implements the following new ones.</p> <h3>build_message</h3>
<pre>  my $frame = $ws-&gt;build_message({binary =&gt; $bytes});
  my $frame = $ws-&gt;build_message({text   =&gt; $bytes});
  my $frame = $ws-&gt;build_message({json   =&gt; {test =&gt; [1, 2, 3]}});
  my $frame = $ws-&gt;build_message($chars);
</pre>
<p>Build WebSocket message.</p> <h3>client_read</h3>
<pre>  $ws-&gt;client_read($data);
</pre>
<p>Read data client-side, used to implement user agents such as Mojo::UserAgent.</p> <h3>client_write</h3>
<pre>  my $bytes = $ws-&gt;client_write;
</pre>
<p>Write data client-side, used to implement user agents such as Mojo::UserAgent.</p> <h3>closed</h3>
<pre>  $tx = $tx-&gt;closed;
</pre>
<p>Same as &quot;completed&quot; in Mojo::Transaction, but also indicates that all transaction data has been sent.</p> <h3>connection</h3>
<pre>  my $id = $ws-&gt;connection;
</pre>
<p>Connection identifier.</p> <h3>finish</h3>
<pre>  $ws = $ws-&gt;finish;
  $ws = $ws-&gt;finish(1000);
  $ws = $ws-&gt;finish(1003 =&gt; 'Cannot accept data!');
</pre>
<p>Close WebSocket connection gracefully.</p> <h3>is_websocket</h3>
<pre>  my $bool = $ws-&gt;is_websocket;
</pre>
<p>True, this is a Mojo::Transaction::WebSocket object.</p> <h3>kept_alive</h3>
<pre>  my $bool = $ws-&gt;kept_alive;
</pre>
<p>Connection has been kept alive.</p> <h3>local_address</h3>
<pre>  my $address = $ws-&gt;local_address;
</pre>
<p>Local interface address.</p> <h3>local_port</h3>
<pre>  my $port = $ws-&gt;local_port;
</pre>
<p>Local interface port.</p> <h3>parse_message</h3>
<pre>  $ws-&gt;parse_message([$fin, $rsv1, $rsv2, $rsv3, $op, $payload]);
</pre>
<p>Parse WebSocket message.</p> <h3>protocol</h3>
<pre>  my $proto = $ws-&gt;protocol;
</pre>
<p>Return negotiated subprotocol or &quot;undef&quot;.</p> <h3>remote_address</h3>
<pre>  my $address = $ws-&gt;remote_address;
</pre>
<p>Remote interface address.</p> <h3>remote_port</h3>
<pre>  my $port = $ws-&gt;remote_port;
</pre>
<p>Remote interface port.</p> <h3>req</h3>
<pre>  my $req = $ws-&gt;req;
</pre>
<p>Handshake request, usually a Mojo::Message::Request object.</p> <h3>res</h3>
<pre>  my $res = $ws-&gt;res;
</pre>
<p>Handshake response, usually a Mojo::Message::Response object.</p> <h3>resume</h3>
<pre>  $ws = $ws-&gt;resume;
</pre>
<p>Resume &quot;handshake&quot; transaction.</p> <h3>send</h3>
<pre>  $ws = $ws-&gt;send({binary =&gt; $bytes});
  $ws = $ws-&gt;send({text   =&gt; $bytes});
  $ws = $ws-&gt;send({json   =&gt; {test =&gt; [1, 2, 3]}});
  $ws = $ws-&gt;send([$fin, $rsv1, $rsv2, $rsv3, $op, $payload]);
  $ws = $ws-&gt;send($chars);
  $ws = $ws-&gt;send($chars =&gt; sub {...});
</pre>
<p>Send message or frame non-blocking via WebSocket, the optional drain callback will be executed once all data has been written.</p>

<pre>  # Send &quot;Ping&quot; frame
  use Mojo::WebSocket qw(WS_PING);
  $ws-&gt;send([1, 0, 0, 0, WS_PING, 'Hello World!']);
</pre> <h3>server_read</h3>
<pre>  $ws-&gt;server_read($data);
</pre>
<p>Read data server-side, used to implement web servers such as Mojo::Server::Daemon.</p> <h3>server_write</h3>
<pre>  my $bytes = $ws-&gt;server_write;
</pre>
<p>Write data server-side, used to implement web servers such as Mojo::Server::Daemon.</p> <h3>with_compression</h3>
<pre>  $ws-&gt;with_compression;
</pre>
<p>Negotiate &quot;permessage-deflate&quot; extension for this WebSocket connection.</p> <h3>with_protocols</h3>
<pre>  my $proto = $ws-&gt;with_protocols('v2.proto', 'v1.proto');
</pre>
<p>Negotiate subprotocol for this WebSocket connection.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
