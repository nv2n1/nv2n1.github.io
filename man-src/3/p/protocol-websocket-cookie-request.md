---
title: "Protocol::WebSocket::Cookie::Request(3)"
name: "protocol-websocket-cookie-request"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-cookie-request/"
description: "Protocol::WebSocket::Cookie::Request – WebSocket Cookie Request"
---

<p>Protocol::WebSocket::Cookie::Request – WebSocket Cookie Request</p> <h2>SYNOPSIS</h2>
<pre><code>    # Constructor
    # Parser
    my $cookie = Protocol::WebSocket::Cookie::Request-&gt;new;
    $cookies = $cookie-&gt;parse(
        '$Version=1; foo="bar"; $Path=/; bar=baz; $Domain=.example.com');</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket request cookie.</p> <h2>ATTRIBUTES</h2> <h3>&quot;name&quot;</h3> <h3>&quot;value&quot;</h3> <h3>&quot;version&quot;</h3> <h3>&quot;path&quot;</h3> <h3>&quot;domain&quot;</h3> <h2>METHODS</h2> <h3>&quot;parse&quot;</h3>
<p>Parse a WebSocket request cookie.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket request cookie.</p>
