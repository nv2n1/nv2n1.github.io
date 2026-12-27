---
title: "SSL_client_version(3)"
name: "ssl_client_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_client_version/"
description: "SSL_client_version, SSL_get_version, SSL_is_dtls, SSL_is_tls, SSL_is_quic, SSL_CTX_is_quic, SSL_CTX_is_server, SSL_version – get the protocol information of a connection"
---

<p>SSL_client_version, SSL_get_version, SSL_is_dtls, SSL_is_tls, SSL_is_quic, SSL_CTX_is_quic, SSL_CTX_is_server, SSL_version – get the protocol information of a connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_client_version(const SSL *s);
 const char *SSL_get_version(const SSL *ssl);
 int SSL_is_dtls(const SSL *ssl);
 int SSL_is_tls(const SSL *ssl);
 int SSL_is_quic(const SSL *ssl);
 int SSL_CTX_is_quic(const SSL_CTX *ctx);
 int SSL_CTX_is_server(const SSL_CTX *ctx);
 int SSL_version(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p>For SSL, TLS and DTLS protocols <b>SSL_client_version()</b> returns the numeric protocol version advertised by the client in the legacy_version field of the ClientHello when initiating the connection. Note that, for TLS, this value will never indicate a version greater than TLSv1.2 even if TLSv1.3 is subsequently negotiated. For QUIC connections it returns OSSL_QUIC1_VERSION.</p>
<p><b>SSL_get_version()</b> returns the name of the protocol used for the connection. <b>SSL_version()</b> returns the numeric protocol version used for the connection. They should only be called after the initial handshake has been completed. Prior to that the results returned from these functions may be unreliable.</p>
<p><b>SSL_is_dtls()</b> returns 1 if the connection is using DTLS or 0 if not.</p>
<p><b>SSL_is_tls()</b> returns 1 if the connection is using SSL/TLS or 0 if not.</p>
<p><b>SSL_is_quic()</b> returns 1 if the connection is using QUIC or 0 if not.</p>
<p><b>SSL_CTX_is_quic()</b> returns 1 if the ctx creates QUIC SSL objects or 0 if not.</p>
<p><b>SSL_CTX_is_server()</b> returns 1 if the ctx uses a <i>method</i> that allows it to be a server (i.e. server-only or generic method) or 0 if not.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_version()</b> returns one of the following strings:</p>
<dl> 
<dt>SSLv3</dt> 
<dd>The connection uses the SSLv3 protocol.</dd> 
<dt>TLSv1</dt> 
<dd>The connection uses the TLSv1.0 protocol.</dd> 
<dt>TLSv1.1</dt> 
<dd>The connection uses the TLSv1.1 protocol.</dd> 
<dt>TLSv1.2</dt> 
<dd>The connection uses the TLSv1.2 protocol.</dd> 
<dt>TLSv1.3</dt> 
<dd>The connection uses the TLSv1.3 protocol.</dd> 
<dt>DTLSv0.9</dt> 
<dd>The connection uses an obsolete pre-standardisation DTLS protocol</dd> 
<dt>DTLSv1</dt> 
<dd>The connection uses the DTLSv1 protocol</dd> 
<dt>DTLSv1.2</dt> 
<dd>The connection uses the DTLSv1.2 protocol</dd> 
<dt>QUICv1</dt> 
<dd>The connection uses the QUICv1 protocol.</dd> 
<dt>unknown</dt> 
<dd>This indicates an unknown protocol version.</dd>
</dl>
<p><b>SSL_version()</b> and <b>SSL_client_version()</b> return an integer which could include any of the following:</p>
<dl> 
<dt>SSL3_VERSION</dt> 
<dd>The connection uses the SSLv3 protocol.</dd> 
<dt>TLS1_VERSION</dt> 
<dd>The connection uses the TLSv1.0 protocol.</dd> 
<dt>TLS1_1_VERSION</dt> 
<dd>The connection uses the TLSv1.1 protocol.</dd> 
<dt>TLS1_2_VERSION</dt> 
<dd>The connection uses the TLSv1.2 protocol.</dd> 
<dt>TLS1_3_VERSION</dt> 
<dd>The connection uses the TLSv1.3 protocol (never returned for <b>SSL_client_version()</b>).</dd> 
<dt>DTLS1_BAD_VER</dt> 
<dd>The connection uses an obsolete pre-standardisation DTLS protocol</dd> 
<dt>DTLS1_VERSION</dt> 
<dd>The connection uses the DTLSv1 protocol</dd> 
<dt>DTLS1_2_VERSION</dt> 
<dd>The connection uses the DTLSv1.2 protocol</dd> 
<dt>OSSL_QUIC1_VERSION</dt> 
<dd>The connection uses the QUICv1 protocol.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_is_dtls()</b> function was added in OpenSSL 1.1.0. The <b>SSL_is_tls()</b> and <b>SSL_is_quic()</b> functions were added in OpenSSL 3.2.</p>
<p>The <b>SSL_CTX_is_quic()</b> and <b>SSL_CTX_is_server()</b> functions were added in OpenSSL 4.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
