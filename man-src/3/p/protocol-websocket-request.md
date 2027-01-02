---
title: "Protocol::WebSocket::Request(3)"
name: "protocol-websocket-request"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-request/"
description: "Protocol::WebSocket::Request – WebSocket Request"
---

<p>Protocol::WebSocket::Request – WebSocket Request</p> <h2>SYNOPSIS</h2>
<pre><code>    # Constructor
    my $req = Protocol::WebSocket::Request-&gt;new(
        host          =&gt; 'example.com',
        resource_name =&gt; '/demo'
    );
    $req-&gt;to_string; # GET /demo HTTP/1.1
                     # Upgrade: WebSocket
                     # Connection: Upgrade
                     # Host: example.com
                     # Origin: http://example.com
                     # Sec-WebSocket-Key1: 32 0  3lD&amp; 24+&lt;    i u4  8! -6/4
                     # Sec-WebSocket-Key2: 2q 4  2  54 09064
                     #
                     # x#####
    # Parser
    my $req = Protocol::WebSocket::Request-&gt;new;
    $req-&gt;parse("GET /demo HTTP/1.1\x0d\x0a");
    $req-&gt;parse("Upgrade: WebSocket\x0d\x0a");
    $req-&gt;parse("Connection: Upgrade\x0d\x0a");
    $req-&gt;parse("Host: example.com\x0d\x0a");
    $req-&gt;parse("Origin: http://example.com\x0d\x0a");
    $req-&gt;parse(
        "Sec-WebSocket-Key1: 18x 6]8vM;54 *(5:  {   U1]8  z [  8\x0d\x0a");
    $req-&gt;parse(
        "Sec-WebSocket-Key2: 1_ tx7X d  &lt;  nw  334J702) 7]o}` 0\x0d\x0a");
    $req-&gt;parse("\x0d\x0aTm[K T2u");</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket request.</p> <h2>ATTRIBUTES</h2> <h3>&quot;host&quot;</h3> <h3>&quot;key1&quot;</h3> <h3>&quot;key2&quot;</h3> <h3>&quot;number1&quot;</h3> <h3>&quot;number2&quot;</h3> <h3>&quot;origin&quot;</h3> <h3>&quot;resource_name&quot;</h3> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new Protocol::WebSocket::Request instance.</p> <h3>&quot;new_from_psgi&quot;</h3>
<pre>    my $env = {
        HTTP_HOST =&gt; 'example.com',
        HTTP_CONNECTION =&gt; 'Upgrade',
        ...
    };
    my $req = Protocol::WebSocket::Request-&gt;new_from_psgi($env);
</pre>
<p>Create a new Protocol::WebSocket::Request instance from PSGI environment.</p> <h3>&quot;parse&quot;</h3>
<pre>    $req-&gt;parse($buffer);
    $req-&gt;parse($handle);
</pre>
<p>Parse a WebSocket request. Incoming buffer is modified.</p> <h3>&quot;to_string&quot;</h3>
<p>Construct a WebSocket request.</p> <h3>&quot;connection&quot;</h3>
<pre>    $self-&gt;connection;
</pre>
<p>A shortcut for &quot;$self-&quot;field('Connection')&gt;.</p> <h3>&quot;cookies&quot;</h3> <h3>&quot;upgrade&quot;</h3>
<pre>    $self-&gt;upgrade;
</pre>
<p>A shortcut for &quot;$self-&quot;field('Upgrade')&gt;.</p>
