---
title: "SSL_set_shutdown(3)"
name: "ssl_set_shutdown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_shutdown/"
description: "SSL_set_shutdown, SSL_get_shutdown – manipulate shutdown state of an SSL connection"
---

<p>SSL_set_shutdown, SSL_get_shutdown – manipulate shutdown state of an SSL connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_set_shutdown(SSL *ssl, int mode);
 int SSL_get_shutdown(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_shutdown()</b> sets the shutdown state of <b>ssl</b> to <b>mode</b>.</p>
<p><b>SSL_get_shutdown()</b> returns the shutdown mode of <b>ssl</b>.</p> <h2>NOTES</h2>
<p>The shutdown state of an ssl connection is a bit-mask of:</p>
<dl> 
<dt>0</dt> 
<dd>No shutdown setting, yet.</dd> 
<dt>SSL_SENT_SHUTDOWN</dt> 
<dd>A close_notify shutdown alert was sent to the peer, the connection is being considered closed and the session is closed and correct.</dd> 
<dt>SSL_RECEIVED_SHUTDOWN</dt> 
<dd>A shutdown alert was received form the peer, either a normal close_notify or a fatal error.</dd>
</dl>
<p>SSL_SENT_SHUTDOWN and SSL_RECEIVED_SHUTDOWN can be set at the same time.</p>
<p>The shutdown state of the connection is used to determine the state of the ssl session. If the session is still open, when <b>SSL_clear</b>(3) or <b>SSL_free</b>(3) is called, it is considered bad and removed according to RFC2246. The actual condition for a correctly closed session is SSL_SENT_SHUTDOWN (according to the TLS RFC, it is acceptable to only send the close_notify alert but to not wait for the peer's answer, when the underlying connection is closed). <b>SSL_set_shutdown()</b> can be used to set this state without sending a close alert to the peer (see <b>SSL_shutdown</b>(3)).</p>
<p>If a close_notify was received, SSL_RECEIVED_SHUTDOWN will be set, for setting SSL_SENT_SHUTDOWN the application must however still call <b>SSL_shutdown</b>(3) or <b>SSL_set_shutdown()</b> itself.</p>
<p><b>SSL_set_shutdown()</b> is not supported for QUIC SSL objects.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_shutdown()</b> does not return diagnostic information.</p>
<p><b>SSL_get_shutdown()</b> returns the current shutdown state as set or based on the actual connection state.</p>
<p><b>SSL_get_shutdown()</b> returns 0 if called on a QUIC stream SSL object. If it is called on a QUIC connection SSL object, it returns a value with SSL_SENT_SHUTDOWN set if CONNECTION_CLOSE has been sent to the peer and it returns a value with SSL_RECEIVED_SHUTDOWN set if CONNECTION_CLOSE has been received from the peer or the QUIC connection is fully terminated for other reasons.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_shutdown</b>(3), <b>SSL_CTX_set_quiet_shutdown</b>(3), <b>SSL_clear</b>(3), <b>SSL_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
