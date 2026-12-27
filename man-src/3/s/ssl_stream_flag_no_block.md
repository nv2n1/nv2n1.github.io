---
title: "SSL_STREAM_FLAG_NO_BLOCK(3)"
name: "ssl_stream_flag_no_block"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_stream_flag_no_block/"
description: "SSL_new_stream, SSL_STREAM_FLAG_UNI, SSL_STREAM_FLAG_NO_BLOCK, SSL_STREAM_FLAG_ADVANCE – create a new locally-initiated QUIC stream"
---

<p>SSL_new_stream, SSL_STREAM_FLAG_UNI, SSL_STREAM_FLAG_NO_BLOCK, SSL_STREAM_FLAG_ADVANCE – create a new locally-initiated QUIC stream</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_STREAM_FLAG_UNI          (1U &lt;&lt; 0)
 #define SSL_STREAM_FLAG_NO_BLOCK     (1U &lt;&lt; 1)
 #define SSL_STREAM_FLAG_ADVANCE      (1U &lt;&lt; 2)
 SSL *SSL_new_stream(SSL *ssl, uint64_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_new_stream()</b> function, when passed a QUIC connection SSL object, creates a new locally-initiated bidirectional or unidirectional QUIC stream and returns the newly created QUIC stream SSL object.</p>
<p>If the <b>SSL_STREAM_FLAG_UNI</b> flag is passed, a unidirectional stream is created; else a bidirectional stream is created.</p>
<p>To retrieve the stream ID of the newly created stream, use <b>SSL_get_stream_id</b>(3).</p>
<p>It is the caller's responsibility to free the QUIC stream SSL object using <b>SSL_free</b>(3). The lifetime of the QUIC connection SSL object must exceed that of the QUIC stream SSL object; in other words, the QUIC stream SSL object must be freed first.</p>
<p>Once a stream has been created using <b>SSL_new_stream()</b>, it may be used in the normal way using <b>SSL_read</b>(3) and <b>SSL_write</b>(3).</p>
<p>This function can only be used to create stream objects for locally-initiated streams. To accept incoming streams initiated by a peer, use <b>SSL_accept_stream</b>(3).</p>
<p>Calling <b>SSL_new_stream()</b> if there is no default stream already present inhibits the future creation of a default stream. See <b>openssl-quic</b>(7).</p>
<p>The creation of new streams is subject to flow control by the QUIC protocol. If it is currently not possible to create a new locally initiated stream of the specified type, a call to <b>SSL_new_stream()</b> will either block (if the connection is configured in blocking mode) until a new stream can be created, or otherwise return NULL.</p>
<p>This function operates in blocking mode if the QUIC connection SSL object is configured in blocking mode (see <b>SSL_set_blocking_mode</b>(3)). It may also be used in nonblocking mode on a connection configured in blocking mode by passing the flag <b>SSL_STREAM_FLAG_NO_BLOCK</b>.</p>
<p>The flag <b>SSL_STREAM_FLAG_ADVANCE</b> may be used to create a QUIC stream SSL object even if a new QUIC stream cannot yet be opened due to flow control. The caller may begin to use the new stream and fill the write buffer of the stream by calling <b>SSL_write</b>(3). However, no actual stream data (or QUIC frames regarding the stream) will be sent until QUIC flow control allows it. Any queued data will be sent as soon as a peer permits it. There is no guarantee the stream will be eventually created; for example, the connection could fail, or a peer might simply decide never to increase the number of allowed streams for the remainder of the connection lifetime.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_new_stream()</b> returns a new stream object, or NULL on error.</p>
<p>This function fails if called on a QUIC stream SSL object or on a non-QUIC SSL object.</p>
<p><b>SSL_new_stream()</b> may also fail if the underlying connection has reached the maximum stream count, based on the <b>max_streams_bidi</b> or <b>max_streams_uni</b> transport parameter values negotiated with the peer. In this event the NULL return will be accompanied by an error on the error stack (obtainable via <b>ERR_get_error()</b>), which will contain a reason code of <b>SSL_R_STREAM_COUNT_LIMITED</b>. When this error is encountered, the operation may be retried. It is recommended that, prior to retry, the error stack be cleared via a call to <b>ERR_clear_error()</b>, and that the TLS state machine be activated via a call to <b>SSL_handle_events()</b> to process any potential updates from the server allowing additional streams to be created.</p> <h2>SEE ALSO</h2>
<p><b>SSL_accept_stream</b>(3), <b>SSL_free</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_new_stream()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
