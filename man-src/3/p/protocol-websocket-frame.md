---
title: "Protocol::WebSocket::Frame(3)"
name: "protocol-websocket-frame"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-websocket-frame/"
description: "Protocol::WebSocket::Frame – WebSocket Frame"
---

<p>Protocol::WebSocket::Frame – WebSocket Frame</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create frame
    my $frame = Protocol::WebSocket::Frame-&gt;new('123');
    $frame-&gt;to_bytes;
    # Parse frames
    my $frame = Protocol::WebSocket::Frame-&gt;new;
    $frame-&gt;append(...);
    $f-&gt;next; # get next message
    $f-&gt;next; # get another next message</code></pre><h2>DESCRIPTION</h2>
<p>Construct or parse a WebSocket frame.</p> <h2>RANDOM MASK GENERATION</h2>
<p>By default built-in &quot;rand&quot; is used, this is not secure, so when Math::Random::Secure is installed it is used instead.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    Protocol::WebSocket::Frame-&gt;new('data');   # same as (buffer =&gt; 'data')
    Protocol::WebSocket::Frame-&gt;new(buffer =&gt; 'data', type =&gt; 'close');
</pre>
<p>Create a new Protocol::WebSocket::Frame instance. Automatically detect if the passed data is a Perl string (UTF-8 flag) or bytes.</p>
<p>When called with more than one arguments, it takes the following named arguments (all of them are optional).</p>
<dl> 
<dt>&quot;buffer&quot; =&gt; STR (default: &quot;&quot;)</dt> 
<dd>The payload of the frame.</dd> 
<dt>&quot;type&quot; =&gt; TYPE_STR (default: &quot;text&quot;)</dt> 
<dd>The type of the frame. Accepted values are:  <pre>    continuation
    text
    binary
    ping
    pong
    close
    </pre> </dd> 
<dt>&quot;opcode&quot; =&gt; INT (default: 1)</dt> 
<dd>The opcode of the frame. If &quot;type&quot; field is set to a valid string, this field is ignored.</dd> 
<dt>&quot;fin&quot; =&gt; BOOL (default: 1)</dt> 
<dd>&quot;fin&quot; flag of the frame. &quot;fin&quot; flag must be 1 in the ending frame of fragments.</dd> 
<dt>&quot;masked&quot; =&gt; BOOL (default: 0)</dt> 
<dd>If set to true, the frame will be masked.</dd> 
<dt>&quot;version&quot; =&gt; VERSION_STR (default: 'draft-ietf-hybi-17')</dt> 
<dd>WebSocket protocol version string. See Protocol::WebSocket for valid version strings.</dd>
</dl> <h3>&quot;is_continuation&quot;</h3>
<p>Check if frame is of continuation type.</p> <h3>&quot;is_text&quot;</h3>
<p>Check if frame is of text type.</p> <h3>&quot;is_binary&quot;</h3>
<p>Check if frame is of binary type.</p> <h3>&quot;is_ping&quot;</h3>
<p>Check if frame is a ping request.</p> <h3>&quot;is_pong&quot;</h3>
<p>Check if frame is a pong response.</p> <h3>&quot;is_close&quot;</h3>
<p>Check if frame is of close type.</p> <h3>&quot;opcode&quot;</h3>
<pre>    $opcode = $frame-&gt;opcode;
    $frame-&gt;opcode(8);
</pre>
<p>Get/set opcode of the frame.</p> <h3>&quot;masked&quot;</h3>
<pre>    $masked = $frame-&gt;masked;
    $frame-&gt;masked(1);
</pre>
<p>Get/set masking of the frame.</p> <h3>&quot;append&quot;</h3>
<pre>    $frame-&gt;append($chunk);
</pre>
<p>Append a frame chunk.</p>
<p>Beware that this method is <b>destructive</b>. It makes $chunk empty unless $chunk is read-only.</p> <h3>&quot;next&quot;</h3>
<pre>    $frame-&gt;append(...);
    $frame-&gt;next; # next message
</pre>
<p>Return the next message as a Perl string (UTF-8 decoded).</p> <h3>&quot;next_bytes&quot;</h3>
<p>Return the next message as is.</p> <h3>&quot;to_bytes&quot;</h3>
<p>Construct a WebSocket message.</p> <h3>&quot;max_payload_size&quot;</h3>
<p>The maximum size of the payload. You may set this to 0 or &quot;undef&quot; to disable checking the payload size.</p>
