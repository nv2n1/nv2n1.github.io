---
title: "SSL_WRITE_FLAG_CONCLUDE(3)"
name: "ssl_write_flag_conclude"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_write_flag_conclude/"
description: "SSL_write_ex2, SSL_write_ex, SSL_write, SSL_sendfile, SSL_WRITE_FLAG_CONCLUDE – write bytes to a TLS/SSL connection"
---

<p>SSL_write_ex2, SSL_write_ex, SSL_write, SSL_sendfile, SSL_WRITE_FLAG_CONCLUDE – write bytes to a TLS/SSL connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_WRITE_FLAG_CONCLUDE
 ossl_ssize_t SSL_sendfile(SSL *s, int fd, off_t offset, size_t size, int flags);
 int SSL_write_ex2(SSL *s, const void *buf, size_t num,
                   uint64_t flags,
                   size_t *written);
 int SSL_write_ex(SSL *s, const void *buf, size_t num, size_t *written);
 int SSL_write(SSL *ssl, const void *buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_write_ex()</b> and <b>SSL_write()</b> write <b>num</b> bytes from the buffer <b>buf</b> into the specified <b>ssl</b> connection. On success <b>SSL_write_ex()</b> will store the number of bytes written in <b>*written</b>.</p>
<p><b>SSL_write_ex2()</b> functions similarly to <b>SSL_write_ex()</b> but can also accept optional flags which modify its behaviour. Calling <b>SSL_write_ex2()</b> with a <i>flags</i> argument of 0 is exactly equivalent to calling <b>SSL_write_ex()</b>.</p>
<p><b>SSL_sendfile()</b> writes <b>size</b> bytes from offset <b>offset</b> in the file descriptor <b>fd</b> to the specified SSL connection <b>s</b>. This function provides efficient zero-copy semantics. <b>SSL_sendfile()</b> is available only when Kernel TLS is enabled, which can be checked by calling <b>BIO_get_ktls_send()</b>. It is provided here to allow users to maintain the same interface. The meaning of <b>flags</b> is platform dependent. Currently, under Linux it is ignored.</p>
<p>The <i>flags</i> argument to <b>SSL_write_ex2()</b> can accept zero or more of the following flags. Note that which flags are supported will depend on the kind of SSL object and underlying protocol being used:</p>
<dl> 
<dt><b>SSL_WRITE_FLAG_CONCLUDE</b></dt> 
<dd>This flag is only supported on QUIC stream SSL objects (or QUIC connection SSL objects with a default stream attached). <p>If this flag is set, and the call to <b>SSL_write_ex2()</b> succeeds, and all of the data passed to the call is written (meaning that &quot;*written == num&quot;), the relevant QUIC stream's send part is concluded automatically as though <b>SSL_stream_conclude</b>(3) was called (causing transmission of a FIN for the stream).</p> <p>While using this flag is semantically equivalent to calling <b>SSL_stream_conclude</b>(3) after a successful call to this function, using this flag enables greater efficiency than making these two API calls separately, as it enables the written stream data and the FIN flag indicating the end of the stream to be scheduled as part of the same QUIC STREAM frame and QUIC packet.</p> <p>Setting this flag does not cause a stream's send part to be concluded if not all of the data passed to the call was consumed.</p> </dd>
</dl>
<p>A call to <b>SSL_write_ex2()</b> fails if a flag is passed which is not supported or understood by the given SSL object. An application should determine if a flag is supported (for example, for <b>SSL_WRITE_FLAG_CONCLUDE</b>, that a QUIC stream SSL object is being used) before attempting to use it.</p> <h2>NOTES</h2>
<p>In the paragraphs below a &quot;write function&quot; is defined as one of either <b>SSL_write_ex()</b>, or <b>SSL_write()</b>.</p>
<p>If necessary, a write function will negotiate a TLS/SSL session, if not already explicitly performed by <b>SSL_connect</b>(3) or <b>SSL_accept</b>(3). If the peer requests a re-negotiation, it will be performed transparently during the write function operation. The behaviour of the write functions depends on the underlying BIO.</p>
<p>For the transparent negotiation to succeed, the <b>ssl</b> must have been initialized to client or server mode. This is being done by calling <b>SSL_set_connect_state</b>(3) or <b>SSL_set_accept_state()</b> before the first call to a write function.</p>
<p>If the underlying BIO is <b>blocking</b>, the write functions will only return, once the write operation has been finished or an error occurred.</p>
<p>If the underlying BIO is <b>nonblocking</b> the write functions will also return when the underlying BIO could not satisfy the needs of the function to continue the operation. In this case a call to <b>SSL_get_error</b>(3) with the return value of the write function will yield <b>SSL_ERROR_WANT_READ</b> or <b>SSL_ERROR_WANT_WRITE</b>. As at any time a re-negotiation is possible, a call to a write function can also cause read operations! The calling process then must repeat the call after taking appropriate action to satisfy the needs of the write function. The action depends on the underlying BIO. When using a nonblocking socket, nothing is to be done, but <b>select()</b> can be used to check for the required condition. When using a buffering BIO, like a BIO pair, data must be written into or retrieved out of the BIO before being able to continue.</p>
<p>The write functions will only return with success when the complete contents of <b>buf</b> of length <b>num</b> has been written. This default behaviour can be changed with the SSL_MODE_ENABLE_PARTIAL_WRITE option of <b>SSL_CTX_set_mode</b>(3). When this flag is set the write functions will also return with success when a partial write has been successfully completed. In this case the write function operation is considered completed. The bytes are sent and a new write call with a new buffer (with the already sent bytes removed) must be started. A partial write is performed with the size of a message block, which is 16kB.</p>
<p>When used with a QUIC SSL object, calling an I/O function such as <b>SSL_write()</b> allows internal network event processing to be performed. It is important that this processing is performed regularly. If an application is not using thread assisted mode, an application should ensure that an I/O function such as <b>SSL_write()</b> is called regularly, or alternatively ensure that <b>SSL_handle_events()</b> is called regularly. See <b>openssl-quic</b>(7) and <b>SSL_handle_events</b>(3) for more information.</p> <h2>WARNINGS</h2>
<p>When a write function call has to be repeated because <b>SSL_get_error</b>(3) returned <b>SSL_ERROR_WANT_READ</b> or <b>SSL_ERROR_WANT_WRITE</b>, it must be repeated with the same arguments. The data that was passed might have been partially processed. When <b>SSL_MODE_ACCEPT_MOVING_WRITE_BUFFER</b> was set using <b>SSL_CTX_set_mode</b>(3) the pointer can be different, but the data and length should still be the same.</p>
<p>You should not call <b>SSL_write()</b> with num=0, it will return an error. <b>SSL_write_ex()</b> can be called with num=0, but will not send application data to the peer.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_write_ex()</b> and <b>SSL_write_ex2()</b> return 1 for success or 0 for failure. Success means that all requested application data bytes have been written to the SSL connection or, if SSL_MODE_ENABLE_PARTIAL_WRITE is in use, at least 1 application data byte has been written to the SSL connection. Failure means that not all the requested bytes have been written yet (if SSL_MODE_ENABLE_PARTIAL_WRITE is not in use) or no bytes could be written to the SSL connection (if SSL_MODE_ENABLE_PARTIAL_WRITE is in use). Failures can be retryable (e.g. the network write buffer has temporarily filled up) or non-retryable (e.g. a fatal network error). In the event of a failure call <b>SSL_get_error</b>(3) to find out the reason which indicates whether the call is retryable or not.</p>
<p>For <b>SSL_write()</b> the following return values can occur:</p>
<dl> 
<dt>&gt; 0</dt> 
<dd>The write operation was successful, the return value is the number of bytes actually written to the TLS/SSL connection.</dd> 
<dt>&lt;= 0</dt> 
<dd>The write operation was not successful, because either the connection was closed, an error occurred or action must be taken by the calling process. Call <b>SSL_get_error()</b> with the return value <b>ret</b> to find out the reason. <p>Old documentation indicated a difference between 0 and -1, and that -1 was retryable. You should instead call <b>SSL_get_error()</b> to find out if it's retryable.</p> </dd>
</dl>
<p>For <b>SSL_sendfile()</b>, the following return values can occur:</p>
<dl> 
<dt>&gt;= 0</dt> 
<dd>The write operation was successful, the return value is the number of bytes of the file written to the TLS/SSL connection. The return value can be less than <b>size</b> for a partial write.</dd> 
<dt>&lt; 0</dt> 
<dd>The write operation was not successful, because either the connection was closed, an error occurred or action must be taken by the calling process. Call <b>SSL_get_error()</b> with the return value to find out the reason.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_get_error</b>(3), <b>SSL_read_ex</b>(3), <b>SSL_read</b>(3) <b>SSL_CTX_set_mode</b>(3), <b>SSL_CTX_new</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3) <b>SSL_set_connect_state</b>(3), <b>BIO_ctrl</b>(3), <b>ssl</b>(7), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_write_ex()</b> function was added in OpenSSL 1.1.1. The <b>SSL_sendfile()</b> function was added in OpenSSL 3.0. The <b>SSL_write_ex2()</b> function was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
