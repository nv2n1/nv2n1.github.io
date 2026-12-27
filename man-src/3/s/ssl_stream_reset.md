---
title: "SSL_stream_reset(3)"
name: "ssl_stream_reset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_stream_reset/"
description: "SSL_stream_reset – reset a QUIC stream"
---

<p>SSL_stream_reset – reset a QUIC stream</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 typedef struct ssl_stream_reset_args_st {
     uint64_t quic_error_code;
 } SSL_STREAM_RESET_ARGS;
 int SSL_stream_reset(SSL *ssl,
                      const SSL_STREAM_RESET_ARGS *args,
                      size_t args_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_stream_reset()</b> function resets the send part of a QUIC stream when called on a QUIC stream SSL object, or on a QUIC connection SSL object with a default stream attached.</p>
<p>If <i>args</i> is non-NULL, <i>args_len</i> must be set to sizeof(*args).</p>
<p><i>quic_error_code</i> is an application-specified error code, which must be in the range [0, 2**62-1]. If <i>args</i> is NULL, a value of 0 is used.</p>
<p>Resetting a stream indicates to an application that the sending part of the stream is terminating abnormally. When a stream is reset, the implementation does not guarantee that any data already passed to <b>SSL_write</b>(3) will be received by the peer, and data already passed to <b>SSL_write</b>(3) but not yet transmitted may or may not be discarded. As such, you should only reset a stream when the information transmitted on the stream no longer matters, for example due to an error condition.</p>
<p>This function cannot be called on a unidirectional stream initiated by the peer, as only the sending side of a stream can initiate a stream reset.</p>
<p>It is also possible to trigger a stream reset by calling <b>SSL_free</b>(3); see the documentation for <b>SSL_free</b>(3) for details.</p>
<p>The receiving part of the stream (for bidirectional streams) continues to function normally.</p> <h2>NOTES</h2>
<p>This function corresponds to the QUIC <b>RESET_STREAM</b> frame.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success and 0 on failure.</p>
<p>This function fails if called on a QUIC connection SSL object without a default stream attached, or on a non-QUIC SSL object.</p>
<p>After the first call to this function succeeds for a given stream, subsequent calls succeed but are ignored. The application error code used is that passed to the first successful call to this function.</p> <h2>SEE ALSO</h2>
<p><b>SSL_free</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_stream_reset()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
