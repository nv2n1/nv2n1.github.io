---
title: "Protocol::WebSocket::Handshake::Client(3)"
name: "protocol-websocket-handshake-client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-handshake-client/"
description: "Protocol::WebSocket::Handshake::Client – WebSocket Client Handshake"
---

<p>Protocol::WebSocket::Handshake::Client – WebSocket Client Handshake</p> <h2>SYNOPSIS</h2>
<pre><code>    my $h =
      Protocol::WebSocket::Handshake::Client-&gt;new(url =&gt; 'ws://example.com');
    # Create request
    $h-&gt;to_string;
    # Parse server response
    $h-&gt;parse(&lt;&lt;"EOF");
        WebSocket HTTP message
    EOF
    $h-&gt;error;   # Check if there were any errors
    $h-&gt;is_done; # Returns 1</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a client WebSocket handshake. This module is written for convenience, since using request and response directly requires the same code again and again.</p> <h2>ATTRIBUTES</h2> <h3>&quot;url&quot;</h3>
<pre>    $handshake-&gt;url('ws://example.com/demo');
</pre>
<p>Set or get WebSocket url.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::Handshake::Client instance.</p> <h3>&quot;parse&quot;</h3>
<pre>    $handshake-&gt;parse($buffer);
</pre>
<p>Parse a WebSocket server response. Returns &quot;undef&quot; and sets &quot;error&quot; attribute on error. Buffer is modified.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket client request.</p> <h3>&quot;is_done&quot;</h3>
<p>Check whether handshake is done.</p>
