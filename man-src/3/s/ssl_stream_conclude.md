---
title: "SSL_stream_conclude(3)"
name: "ssl_stream_conclude"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_stream_conclude/"
description: "SSL_stream_conclude – conclude the sending part of a QUIC stream"
---

<p>SSL_stream_conclude – conclude the sending part of a QUIC stream</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 __owur int SSL_stream_conclude(SSL *s, uint64_t flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_stream_conclude()</b> signals the normal end-of-stream condition for the send part of a QUIC stream. If called on a QUIC connection SSL object with an associated default stream, it signals the end of the single stream to the peer.</p>
<p>Any data already queued for transmission via a call to <b>SSL_write()</b> will still be written in a reliable manner before the end-of-stream is signalled, assuming the connection remains healthy. This function can be thought of as appending a logical end-of-stream marker after any data which has previously been written to the stream via calls to <b>SSL_write()</b>. Further attempts to call <b>SSL_write()</b> after calling this function will fail.</p>
<p>When calling this on a stream, the receive part of the stream remains unaffected, and the peer may continue to send data until it also signals the end of the stream. Thus, <b>SSL_read()</b> can still be used.</p>
<p><i>flags</i> is reserved and should be set to 0.</p>
<p>Only the first call to this function has any effect for a given stream; subsequent calls are no-ops. This is considered a success case.</p>
<p>This function is not supported on an object other than a QUIC stream SSL object.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success and 0 on failure.</p>
<p>Returns 0 if called on an SSL object not representing a QUIC stream.</p> <h2>SEE ALSO</h2>
<p><b>openssl-quic</b>(7), <b>ssl</b>(7), <b>SSL_shutdown_ex</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_stream_conclude()</b> function was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
