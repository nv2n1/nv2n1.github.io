---
title: "Protocol::HTTP2(3)"
name: "protocol-http2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-http2/"
description: "Protocol::HTTP2 – HTTP/2 protocol implementation (RFC 7540)"
---

<p>Protocol::HTTP2 – HTTP/2 protocol implementation (RFC 7540)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Protocol::HTTP2;
    # get protocol identification string for secure connections
    print Protocol::HTTP2::ident_tls;           # h2
    # get protocol identification string for non-secure connections
    print Protocol::HTTP2::ident_plain;         # h2c</code></pre><h2>DESCRIPTION</h2>
<p>Protocol::HTTP2 is HTTP/2 protocol implementation (RFC 7540 &lt;https://tools.ietf.org/html/rfc7540&gt;) with stateful decoders/encoders of HTTP/2 frames. You may use this module to implement your own HTTP/2 client/server/intermediate on top of your favorite event loop over plain or tls socket (see examples).</p> <h2>STATUS</h2>
<p>Current status - beta. Structures, module names and methods seems like stable. I've started this project to understand internals of HTTP/2 and may be it will never become production, but at least it works.</p>

<pre>    | Spec                    |      status     |
    | ----------------------- | --------------- |
    | Negotiation             |   ALPN, NPN,    |
    |                         | Upgrade, direct |
    | Preface                 |        +        |
    | Headers (de)compression |        +        |
    | Stream states           |        +        |
    | Flow control            |        ±        |
    | Stream priority         |        ±        |
    | Server push             |        +        |
    | Connect method          |        -        |
    | Frame           | encoder | decoder |
    | --------------- |:-------:|:-------:|
    | DATA            |    ±    |    +    |
    | HEADERS         |    +    |    +    |
    | PRIORITY        |    +    |    +    |
    | RST_STREAM      |    +    |    +    |
    | SETTINGS        |    +    |    +    |
    | PUSH_PROMISE    |    +    |    +    |
    | PING            |    +    |    +    |
    | GOAWAY          |    +    |    +    |
    | WINDOW_UPDATE   |    +    |    +    |
    | CONTINUATION    |    ±    |    +    |
</pre>
<dl> 
<dt>- -- not implemented</dt> 
 
<dt>± -- incomplete</dt> 
 
<dt>+ -- implemented (may even work)</dt> 

</dl> <h2>MODULES</h2> <h3>Protocol::HTTP2::Client</h3>
<p>Client protocol decoder/encoder with constructor of requests</p> <h3>Protocol::HTTP2::Server</h3>
<p>Server protocol decoder/encoder with constructor of responses/pushes</p> <h3>Protocol::HTTP2::Connection</h3>
<p>Main low level module for protocol logic and state processing. Connection object is a mixin of Protocol::HTTP2::Frame (frame encoding/decoding), Protocol::HTTP2::Stream (stream operations) and Protocol::HTTP2::Upgrade (HTTP/1.1 Upgrade support)</p> <h3>Protocol::HTTP2::HeaderCompression</h3>
<p>Module implements HPACK - Header Compression for HTTP/2 (RFC 7541 &lt;https://tools.ietf.org/html/rfc7541&gt;).</p> <h3>Protocol::HTTP2::Constants</h3>
<p>Module contains all defined in HTTP/2 protocol constants and default values</p> <h3>Protocol::HTTP2::Trace</h3>
<p>Module for debugging. You can setup HTTP2_DEBUG environment variable to change verbosity of the module (output to STDOUT). Default level is error.</p>

<pre>    $ export HTTP2_DEBUG=debug
    $ perl ./http2_program
</pre> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/vlet/p5-Protocol-HTTP2/wiki&gt; - Protocol::HTTP2 wiki</p>
<p>&lt;http://http2.github.io/&gt; - official HTTP/2 specification site</p>
<p>&lt;http://daniel.haxx.se/http2/&gt; - http2 explained</p> <h2>LICENSE</h2>
<p>Copyright (C) Vladimir Lettiev.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Vladimir Lettiev &lt;thecrux@gmail.com&gt;</p>
