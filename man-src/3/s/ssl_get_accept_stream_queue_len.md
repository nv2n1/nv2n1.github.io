---
title: "SSL_get_accept_stream_queue_len(3)"
name: "ssl_get_accept_stream_queue_len"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_accept_stream_queue_len/"
description: "SSL_accept_stream, SSL_get_accept_stream_queue_len, SSL_ACCEPT_STREAM_NO_BLOCK, SSL_ACCEPT_STREAM_UNI, SSL_ACCEPT_STREAM_BIDI – accept an incoming QUIC stream from a QUIC peer"
---

<p>SSL_accept_stream, SSL_get_accept_stream_queue_len, SSL_ACCEPT_STREAM_NO_BLOCK, SSL_ACCEPT_STREAM_UNI, SSL_ACCEPT_STREAM_BIDI – accept an incoming QUIC stream from a QUIC peer</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_ACCEPT_STREAM_NO_BLOCK
 #define SSL_ACCEPT_STREAM_UNI
 #define SSL_ACCEPT_STREAM_BIDI
 SSL *SSL_accept_stream(SSL *ssl, uint64_t flags);
 size_t SSL_get_accept_stream_queue_len(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_accept_stream()</b> function attempts to dequeue an incoming stream from the given QUIC connection SSL object and returns the newly allocated QUIC stream SSL object.</p>
<p>If the queue of incoming streams is empty, this function returns NULL (in nonblocking mode) or waits for an incoming stream (in blocking mode). This function may still return NULL in blocking mode, for example if the underlying connection is terminated.</p>
<p>The caller is responsible for managing the lifetime of the returned QUIC stream SSL object; for more information, see <b>SSL_free</b>(3).</p>
<p>This function will block if the QUIC connection SSL object is configured in blocking mode (see <b>SSL_set_blocking_mode</b>(3)), but this may be bypassed by passing the flag <b>SSL_ACCEPT_STREAM_NO_BLOCK</b> in <i>flags</i>. If this flag is set, this function never blocks.</p>
<p>By default, this function will return the first incoming stream, whether it is unidirectional or bidirectional. Passing the flag <b>SSL_ACCEPT_STREAM_UNI</b> or <b>SSL_ACCEPT_STREAM_BIDI</b> will return the first stream that is unidirectional or bidirectional, respectively. If these flags are both set, either type can be returned. A NULL return value may mean that there are still streams that can be dequeued.</p>
<p>Calling <b>SSL_accept_stream()</b> if there is no default stream already present inhibits the future creation of a default stream. See <b>openssl-quic</b>(7).</p>
<p><b>SSL_get_accept_stream_queue_len()</b> returns the number of incoming streams currently waiting in the accept queue.</p>
<p>These functions can be used from multiple threads for the same QUIC connection.</p>
<p>Depending on whether default stream functionality is being used, it may be necessary to explicitly configure the incoming stream policy before streams can be accepted; see <b>SSL_set_incoming_stream_policy</b>(3). See also &quot;MODES OF OPERATION&quot; in <b>openssl-quic</b>(7) for more information on default stream functionality.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_accept_stream()</b> returns a newly allocated QUIC stream SSL object, or NULL if no new incoming streams are available, or if the connection has been terminated, or if called on an SSL object other than a QUIC connection SSL object. <b>SSL_get_error</b>(3) can be used to obtain further information in this case.</p>
<p><b>SSL_get_accept_stream_queue_len()</b> returns the number of incoming streams currently waiting in the accept queue, or 0 if called on an SSL object other than a QUIC connection SSL object.</p> <h2>SEE ALSO</h2>
<p>&quot;MODES OF OPERATION&quot; in <b>openssl-quic</b>(7), <b>SSL_new_stream</b>(3), <b>SSL_set_blocking_mode</b>(3), <b>SSL_free</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_accept_stream()</b> and <b>SSL_get_accept_stream_queue_len()</b> were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
