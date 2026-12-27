---
title: "SSL_accept(3)"
name: "ssl_accept"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_accept/"
description: "SSL_accept – wait for a TLS/SSL client to initiate a TLS/SSL handshake"
---

<p>SSL_accept – wait for a TLS/SSL client to initiate a TLS/SSL handshake</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_accept(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_accept()</b> waits for a TLS/SSL client to initiate the TLS/SSL handshake. The communication channel must already have been set and assigned to the <b>ssl</b> by setting an underlying <b>BIO</b>.</p> <h2>NOTES</h2>
<p>The behaviour of <b>SSL_accept()</b> depends on the underlying BIO.</p>
<p>If the underlying BIO is <b>blocking</b>, <b>SSL_accept()</b> will only return once the handshake has been finished or an error occurred.</p>
<p>If the underlying BIO is <b>nonblocking</b>, <b>SSL_accept()</b> will also return when the underlying BIO could not satisfy the needs of <b>SSL_accept()</b> to continue the handshake, indicating the problem by the return value -1. In this case a call to <b>SSL_get_error()</b> with the return value of <b>SSL_accept()</b> will yield <b>SSL_ERROR_WANT_READ</b> or <b>SSL_ERROR_WANT_WRITE</b>. The calling process then must repeat the call after taking appropriate action to satisfy the needs of <b>SSL_accept()</b>. The action depends on the underlying BIO. When using a nonblocking socket, nothing is to be done, but <b>select()</b> can be used to check for the required condition. When using a buffering BIO, like a BIO pair, data must be written into or retrieved out of the BIO before being able to continue.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>The TLS/SSL handshake was not successful but was shut down controlled and by the specifications of the TLS/SSL protocol. Call <b>SSL_get_error()</b> with the return value <b>ret</b> to find out the reason.</dd> 
<dt>1</dt> 
<dd>The TLS/SSL handshake was successfully completed, a TLS/SSL connection has been established.</dd> 
<dt>&lt;0</dt> 
<dd>The TLS/SSL handshake was not successful because a fatal error occurred either at the protocol level or a connection failure occurred. The shutdown was not clean. It can also occur if action is needed to continue the operation for nonblocking BIOs. Call <b>SSL_get_error()</b> with the return value <b>ret</b> to find out the reason.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_get_error</b>(3), <b>SSL_connect</b>(3), <b>SSL_shutdown</b>(3), <b>ssl</b>(7), <b>bio</b>(7), <b>SSL_set_connect_state</b>(3), <b>SSL_do_handshake</b>(3), <b>SSL_CTX_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
