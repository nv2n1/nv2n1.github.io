---
title: "Protocol::WebSocket::Client(3)"
name: "protocol-websocket-client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-client/"
description: "Protocol::WebSocket::Client – WebSocket client"
---

<p>Protocol::WebSocket::Client – WebSocket client</p> <h2>SYNOPSIS</h2>
<pre><code>    my $sock = ...get non-blocking socket...;
    my $client = Protocol::WebSocket-&gt;new(url =&gt; 'ws://localhost:3000');
    $client-&gt;on(
        write =&gt; sub {
            my $client = shift;
            my ($buf) = @_;
            syswrite $sock, $buf;
        }
    );
    $client-&gt;on(
        read =&gt; sub {
            my $client = shift;
            my ($buf) = @_;
            ...do smth with read data...
        }
    );
    # Sends a correct handshake header
    $client-&gt;connect;
    # Register on connect handler
    $client-&gt;on(
        connect =&gt; sub {
            $client-&gt;write('hi there');
        }
    );
    # Parses incoming data and on every frame calls on_read
    $client-&gt;read(...data from socket...);
    # Sends correct close header
    $client-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>Protocol::WebSocket::Client is a convenient class for writing a WebSocket client.</p>
