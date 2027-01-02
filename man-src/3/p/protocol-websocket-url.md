---
title: "Protocol::WebSocket::URL(3)"
name: "protocol-websocket-url"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-url/"
description: "Protocol::WebSocket::URL – WebSocket URL"
---

<p>Protocol::WebSocket::URL – WebSocket URL</p> <h2>SYNOPSIS</h2>
<pre><code>    # Construct
    my $url = Protocol::WebSocket::URL-&gt;new;
    $url-&gt;host('example.com');
    $url-&gt;port('3000');
    $url-&gt;secure(1);
    $url-&gt;to_string; # wss://example.com:3000
    # Parse
    my $url = Protocol::WebSocket::URL-&gt;new-&gt;parse('wss://example.com:3000');
    $url-&gt;host;   # example.com
    $url-&gt;port;   # 3000
    $url-&gt;secure; # 1</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket URL.</p> <h2>ATTRIBUTES</h2> <h3>&quot;host&quot;</h3> <h3>&quot;port&quot;</h3> <h3>&quot;resource_name&quot;</h3> <h3>&quot;secure&quot;</h3> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::URL instance.</p> <h3>&quot;parse&quot;</h3>
<p>Parse a WebSocket URL.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket URL.</p>
