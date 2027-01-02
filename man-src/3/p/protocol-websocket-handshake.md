---
title: "Protocol::WebSocket::Handshake(3)"
name: "protocol-websocket-handshake"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-handshake/"
description: "Protocol::WebSocket::Handshake – Base WebSocket Handshake class"
---

<p>Protocol::WebSocket::Handshake – Base WebSocket Handshake class</p> <h2>DESCRIPTION</h2>
<p>This is a base class for Protocol::WebSocket::Handshake::Client and Protocol::WebSocket::Handshake::Server.</p> <h2>ATTRIBUTES</h2> <h3>&quot;error&quot;</h3>
<pre>    $handshake-&gt;error;
</pre>
<p>Set or get handshake error.</p> <h3>&quot;version&quot;</h3>
<pre>    $handshake-&gt;version;
</pre>
<p>Set or get handshake version.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::Handshake instance.</p> <h3>&quot;req&quot;</h3>
<pre>    $handshake-&gt;req;
</pre>
<p>WebSocket request object.</p> <h3>&quot;res&quot;</h3>
<pre>    $handshake-&gt;res;
</pre>
<p>WebSocket response object.</p>
