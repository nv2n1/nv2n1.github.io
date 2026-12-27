---
title: "SSL_peek_ex(3)"
name: "ssl_peek_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_peek_ex/"
description: "SSL_read_ex, SSL_read, SSL_peek_ex, SSL_peek – read bytes from a TLS/SSL connection"
---

<p>SSL_read_ex, SSL_read, SSL_peek_ex, SSL_peek – read bytes from a TLS/SSL connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_read_ex(SSL *ssl, void *buf, size_t num, size_t *readbytes);
 int SSL_read(SSL *ssl, void *buf, int num);
 int SSL_peek_ex(SSL *ssl, void *buf, size_t num, size_t *readbytes);
 int SSL_peek(SSL *ssl, void *buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_read_ex()</b> and <b>SSL_read()</b> try to read <b>num</b> bytes from the specified <b>ssl</b> into the buffer <b>buf</b>. On success <b>SSL_read_ex()</b> will store the number of bytes actually read in <b>*readbytes</b>.</p>
<p><b>SSL_peek_ex()</b> and <b>SSL_peek()</b> are identical to <b>SSL_read_ex()</b> and <b>SSL_read()</b> respectively except no bytes are actually removed from the underlying BIO during the read, so that a subsequent call to <b>SSL_read_ex()</b> or <b>SSL_read()</b> will yield at least the same bytes.</p> <h2>NOTES</h2>
<p>In the paragraphs below a &quot;read function&quot; is defined as one of <b>SSL_read_ex()</b>, <b>SSL_read()</b>, <b>SSL_peek_ex()</b> or <b>SSL_peek()</b>.</p>
<p>If necessary, a read function will negotiate a TLS/SSL session, if not already explicitly performed by <b>SSL_connect</b>(3) or <b>SSL_accept</b>(3). If the peer requests a re-negotiation, it will be performed transparently during the read function operation. The behaviour of the read functions depends on the underlying BIO.</p>
<p>For the transparent negotiation to succeed, the <b>ssl</b> must have been initialized to client or server mode. This is being done by calling <b>SSL_set_connect_state</b>(3) or <b>SSL_set_accept_state()</b> before the first invocation of a read function.</p>
<p>The read functions work based on the SSL/TLS records. The data are received in records (with a maximum record size of 16kB). Only when a record has been completely received, can it be processed (decryption and check of integrity). Therefore, data that was not retrieved at the last read call can still be buffered inside the SSL layer and will be retrieved on the next read call. If <b>num</b> is higher than the number of bytes buffered then the read functions will return with the bytes buffered. If no more bytes are in the buffer, the read functions will trigger the processing of the next record. Only when the record has been received and processed completely will the read functions return reporting success. At most the contents of one record will be returned. As the size of an SSL/TLS record may exceed the maximum packet size of the underlying transport (e.g. TCP), it may be necessary to read several packets from the transport layer before the record is complete and the read call can succeed.</p>
<p>If <b>SSL_MODE_AUTO_RETRY</b> has been switched off and a non-application data record has been processed, the read function can return and set the error to <b>SSL_ERROR_WANT_READ</b>. In this case there might still be unprocessed data available in the <b>BIO</b>. If read ahead was set using <b>SSL_CTX_set_read_ahead</b>(3), there might also still be unprocessed data available in the <b>SSL</b>. This behaviour can be controlled using the <b>SSL_CTX_set_mode</b>(3) call.</p>
<p>If the underlying BIO is <b>blocking</b>, a read function will only return once the read operation has been finished or an error occurred, except when a non-application data record has been processed and <b>SSL_MODE_AUTO_RETRY</b> is not set. Note that if <b>SSL_MODE_AUTO_RETRY</b> is set and only non-application data is available the call will hang.</p>
<p>If the underlying BIO is <b>nonblocking</b>, a read function will also return when the underlying BIO could not satisfy the needs of the function to continue the operation. In this case a call to <b>SSL_get_error</b>(3) with the return value of the read function will yield <b>SSL_ERROR_WANT_READ</b> or <b>SSL_ERROR_WANT_WRITE</b>. As at any time it's possible that non-application data needs to be sent, a read function can also cause write operations. The calling process then must repeat the call after taking appropriate action to satisfy the needs of the read function. The action depends on the underlying BIO. When using a nonblocking socket, nothing is to be done, but <b>select()</b> can be used to check for the required condition. When using a buffering BIO, like a BIO pair, data must be written into or retrieved out of the BIO before being able to continue.</p>
<p><b>SSL_pending</b>(3) can be used to find out whether there are buffered bytes available for immediate retrieval. In this case the read function can be called without blocking or actually receiving new data from the underlying socket.</p>
<p>When used with a QUIC SSL object, calling an I/O function such as <b>SSL_read()</b> allows internal network event processing to be performed. It is important that this processing is performed regularly. If an application is not using thread assisted mode, an application should ensure that an I/O function such as <b>SSL_read()</b> is called regularly, or alternatively ensure that <b>SSL_handle_events()</b> is called regularly. See <b>openssl-quic</b>(7) and <b>SSL_handle_events</b>(3) for more information.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_read_ex()</b> and <b>SSL_peek_ex()</b> will return 1 for success or 0 for failure. Success means that 1 or more application data bytes have been read from the SSL connection. Failure means that no bytes could be read from the SSL connection. Failures can be retryable (e.g. we are waiting for more bytes to be delivered by the network) or non-retryable (e.g. a fatal network error). In the event of a failure call <b>SSL_get_error</b>(3) to find out the reason which indicates whether the call is retryable or not.</p>
<p>For <b>SSL_read()</b> and <b>SSL_peek()</b> the following return values can occur:</p>
<dl> 
<dt>&gt; 0</dt> 
<dd>The read operation was successful. The return value is the number of bytes actually read from the TLS/SSL connection.</dd> 
<dt>&lt;= 0</dt> 
<dd>The read operation was not successful, because either the connection was closed, an error occurred or action must be taken by the calling process. Call <b>SSL_get_error</b>(3) with the return value <b>ret</b> to find out the reason. <p>Old documentation indicated a difference between 0 and -1, and that -1 was retryable. You should instead call <b>SSL_get_error()</b> to find out if it's retryable.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_get_error</b>(3), <b>SSL_write_ex</b>(3), <b>SSL_CTX_set_mode</b>(3), <b>SSL_CTX_new</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3) <b>SSL_set_connect_state</b>(3), <b>SSL_pending</b>(3), <b>SSL_shutdown</b>(3), <b>SSL_set_shutdown</b>(3), <b>ssl</b>(7), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_read_ex()</b> and <b>SSL_peek_ex()</b> functions were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
