---
title: "Protocol::WebSocket(3)"
name: "protocol-websocket"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket/"
description: "Protocol::WebSocket – WebSocket protocol"
---

<p>Protocol::WebSocket – WebSocket protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    # Server side
    my $hs = Protocol::WebSocket::Handshake::Server-&gt;new;
    $hs-&gt;parse('some data from the client');
    $hs-&gt;is_done; # tells us when handshake is done
    my $frame = $hs-&gt;build_frame;
    $frame-&gt;append('some data from the client');
    while (defined(my $message = $frame-&gt;next)) {
        if ($frame-&gt;is_close) {
            # Send close frame back
            send(
                $hs-&gt;build_frame(
                    type    =&gt; 'close',
                    version =&gt; $version
                )-&gt;to_bytes
            );
            return;
        }
        # We got a message!
    }</code></pre><h2>DESCRIPTION</h2>
<p>Client/server WebSocket message and frame parser/constructor. This module does not provide a WebSocket server or client, but is made for using in http servers or clients to provide WebSocket support.</p>
<p>Protocol::WebSocket supports the following WebSocket protocol versions:</p>

<pre>    draft-ietf-hybi-17 (latest)
    draft-ietf-hybi-10
    draft-ietf-hybi-00 (with HAProxy support)
    draft-hixie-75
</pre>
<p>By default the latest version is used. The WebSocket version is detected automatically on the server side. On the client side you have set a &quot;version&quot; attribute to an appropriate value.</p>
<p>Protocol::WebSocket itself does not contain any code and cannot be used directly. Instead the following modules should be used:</p> <h3>High-level modules</h3>
<p><i>Protocol::WebSocket::Server</i></p>
<p>Server helper class.</p>
<p><i>Protocol::WebSocket::Client</i></p>
<p>Client helper class.</p> <h3>Low-level modules</h3>
<p><i>Protocol::WebSocket::Handshake::Server</i></p>
<p>Server handshake parser and constructor.</p>
<p><i>Protocol::WebSocket::Handshake::Client</i></p>
<p>Client handshake parser and constructor.</p>
<p><i>Protocol::WebSocket::Frame</i></p>
<p>WebSocket frame parser and constructor.</p>
<p><i>Protocol::WebSocket::Request</i></p>
<p>Low level WebSocket request parser and constructor.</p>
<p><i>Protocol::WebSocket::Response</i></p>
<p>Low level WebSocket response parser and constructor.</p>
<p><i>Protocol::WebSocket::URL</i></p>
<p>Low level WebSocket url parser and constructor.</p> <h2>EXAMPLES</h2>
<p>For examples on how to use Protocol::WebSocket with various event loops see &quot;examples/&quot; directory in the distribution.</p> <h2>CREDITS</h2>
<p>In order of appearance:</p>
<p>Paul &quot;LeoNerd&quot; Evans</p>
<p>Jon Gentle</p>
<p>Lee Aylward</p>
<p>Chia-liang Kao</p>
<p>Atomer Ju</p>
<p>Chuck Bredestege</p>
<p>Matthew Lien (BlueT)</p>
<p>Joao Orui</p>
<p>Toshio Ito (debug-ito)</p>
<p>Neil Bowers</p>
<p>Michal XpaXek</p>
<p>Graham Ollis</p>
<p>Anton Petrusevich</p>
<p>Eric Wastl</p> <h2>AUTHOR</h2>
<p>Viacheslav Tykhanovskyi, &quot;vti@cpan.org&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2018, Viacheslav Tykhanovskyi.</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl 5.10.</p>
