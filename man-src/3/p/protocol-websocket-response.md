---
title: "Protocol::WebSocket::Response(3)"
name: "protocol-websocket-response"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-response/"
description: "Protocol::WebSocket::Response – WebSocket Response"
---

<p>Protocol::WebSocket::Response – WebSocket Response</p> <h2>SYNOPSIS</h2>
<pre><code>    # Constructor
    $res = Protocol::WebSocket::Response-&gt;new(
        host          =&gt; 'example.com',
        resource_name =&gt; '/demo',
        origin        =&gt; 'file://',
        number1       =&gt; 777_007_543,
        number2       =&gt; 114_997_259,
        challenge     =&gt; "\x47\x30\x22\x2D\x5A\x3F\x47\x58"
    );
    $res-&gt;to_string; # HTTP/1.1 101 WebSocket Protocol Handshake
                     # Upgrade: WebSocket
                     # Connection: Upgrade
                     # Sec-WebSocket-Origin: file://
                     # Sec-WebSocket-Location: ws://example.com/demo
                     #
                     # 0st3Rl&amp;q-2ZU^weu
    # Parser
    $res = Protocol::WebSocket::Response-&gt;new;
    $res-&gt;parse("HTTP/1.1 101 WebSocket Protocol Handshake\x0d\x0a");
    $res-&gt;parse("Upgrade: WebSocket\x0d\x0a");
    $res-&gt;parse("Connection: Upgrade\x0d\x0a");
    $res-&gt;parse("Sec-WebSocket-Origin: file://\x0d\x0a");
    $res-&gt;parse("Sec-WebSocket-Location: ws://example.com/demo\x0d\x0a");
    $res-&gt;parse("\x0d\x0a");
    $res-&gt;parse("0st3Rl&amp;q-2ZU^weu");</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket response.</p> <h2>ATTRIBUTES</h2> <h3>&quot;host&quot;</h3> <h3>&quot;location&quot;</h3> <h3>&quot;origin&quot;</h3> <h3>&quot;resource_name&quot;</h3> <h3>&quot;secure&quot;</h3> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::Response instance.</p> <h3>&quot;parse&quot;</h3>
<pre>    $res-&gt;parse($buffer);
</pre>
<p>Parse a WebSocket response. Incoming buffer is modified.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket response.</p> <h3>&quot;cookie&quot;</h3> <h3>&quot;cookies&quot;</h3> <h3>&quot;key&quot;</h3> <h3>&quot;key1&quot;</h3>
<pre>    $self-&gt;key1;
</pre>
<p>Set or get &quot;Sec-WebSocket-Key1&quot; field.</p> <h3>&quot;key2&quot;</h3>
<pre>    $self-&gt;key2;
</pre>
<p>Set or get &quot;Sec-WebSocket-Key2&quot; field.</p> <h3>&quot;number1&quot;</h3>
<pre>    $self-&gt;number1;
    $self-&gt;number1(123456);
</pre>
<p>Set or extract from &quot;Sec-WebSocket-Key1&quot; generated &quot;number&quot; value.</p> <h3>&quot;number2&quot;</h3>
<pre>    $self-&gt;number2;
    $self-&gt;number2(123456);
</pre>
<p>Set or extract from &quot;Sec-WebSocket-Key2&quot; generated &quot;number&quot; value.</p> <h3>&quot;status&quot;</h3>
<pre>    $self-&gt;status;
</pre>
<p>Get response status (101).</p> <h3>&quot;body&quot;</h3>
<pre>    $self-&gt;body;
</pre>
<p>Get response body.</p> <h3>&quot;headers&quot;</h3>
<pre>    my $arrayref = $self-&gt;headers;
</pre>
<p>Get response headers.</p>
