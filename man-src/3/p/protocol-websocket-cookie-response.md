---
title: "Protocol::WebSocket::Cookie::Response(3)"
name: "protocol-websocket-cookie-response"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-cookie-response/"
description: "Protocol::WebSocket::Cookie::Response – WebSocket Cookie Response"
---

<p>Protocol::WebSocket::Cookie::Response – WebSocket Cookie Response</p> <h2>SYNOPSIS</h2>
<pre><code>    # Constructor
    my $cookie = Protocol::WebSocket::Cookie::Response-&gt;new(
        name    =&gt; 'foo',
        value   =&gt; 'bar',
        discard =&gt; 1,
        max_age =&gt; 0
    );
    $cookie-&gt;to_string; # foo=bar; Discard; Max-Age=0; Version=1
    # Parser
    my $cookie = Protocol::WebSocket::Cookie::Response-&gt;new;
    $cookie-&gt;parse('foo=bar; Discard; Max-Age=0; Version=1');</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket response cookie.</p> <h2>METHODS</h2> <h3>&quot;parse&quot;</h3>
<p>Parse a WebSocket response cookie.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket response cookie.</p>
