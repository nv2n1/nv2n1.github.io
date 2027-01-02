---
title: "Protocol::WebSocket::Handshake::Server(3)"
name: "protocol-websocket-handshake-server"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-handshake-server/"
description: "Protocol::WebSocket::Handshake::Server – WebSocket Server Handshake"
---

<p>Protocol::WebSocket::Handshake::Server – WebSocket Server Handshake</p> <h2>SYNOPSIS</h2>
<pre><code>    my $h = Protocol::WebSocket::Handshake::Server-&gt;new;
    # Parse client request
    $h-&gt;parse(&lt;&lt;"EOF");
        WebSocket HTTP message
    EOF
    $h-&gt;error;   # Check if there were any errors
    $h-&gt;is_done; # Returns 1
    # Create response
    $h-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a server WebSocket handshake. This module is written for convenience, since using request and response directly requires the same code again and again.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::Handshake::Server instance.</p> <h3>&quot;new_from_psgi&quot;</h3>
<pre>    my $env = {
        HTTP_HOST =&gt; 'example.com',
        HTTP_CONNECTION =&gt; 'Upgrade',
        ...
    };
    my $handshake = Protocol::WebSocket::Handshake::Server-&gt;new_from_psgi($env);
</pre>
<p>Create a new Protocol::WebSocket::Handshake::Server instance from PSGI environment.</p> <h3>&quot;parse&quot;</h3>
<pre>    $handshake-&gt;parse($buffer);
    $handshake-&gt;parse($handle);
</pre>
<p>Parse a WebSocket client request. Returns &quot;undef&quot; and sets &quot;error&quot; attribute on error.</p>
<p>When buffer is passed it's modified (unless readonly).</p> <h3>&quot;build_frame&quot;</h3>
<pre>    $handshake-&gt;build_frame;
</pre>
<p>Builds Protocol::WebSocket::Frame with an appropriate version.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket server response.</p> <h3>&quot;is_body&quot;</h3>
<p>Check whether handshake is in body state.</p> <h3>&quot;is_done&quot;</h3>
<p>Check whether handshake is done.</p>
