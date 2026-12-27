---
title: "SSL_get0_peer_certificate(3)"
name: "ssl_get0_peer_certificate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_peer_certificate/"
description: "SSL_get_peer_certificate, SSL_get0_peer_certificate, SSL_get1_peer_certificate – get the X509 certificate of the peer"
---

<p>SSL_get_peer_certificate, SSL_get0_peer_certificate, SSL_get1_peer_certificate – get the X509 certificate of the peer</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 X509 *SSL_get0_peer_certificate(const SSL *ssl);
 X509 *SSL_get1_peer_certificate(const SSL *ssl);</code></pre><p>The following function has been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> X509 *SSL_get_peer_certificate(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_peer_certificate()</b> is deprecated. Use <b>SSL_get0_peer_certificate()</b> or <b>SSL_get1_peer_certificate()</b> instead.</p>
<p>These functions return a pointer to the X509 certificate the peer presented. If the peer did not present a certificate, NULL is returned.</p> <h2>NOTES</h2>
<p>Due to the protocol definition, a TLS/SSL server will always send a certificate, if present. A client will only send a certificate when explicitly requested to do so by the server (see <b>SSL_CTX_set_verify</b>(3)). If an anonymous cipher is used, no certificates are sent.</p>
<p>That a certificate is returned does not indicate information about the verification state, use <b>SSL_get_verify_result</b>(3) to check the verification state.</p>
<p>The reference count of the X509 object returned by <b>SSL_get1_peer_certificate()</b> is incremented by one, so that it will not be destroyed when the session containing the peer certificate is freed. The X509 object must be explicitly freed using <b>X509_free()</b>.</p>
<p>The reference count of the X509 object returned by <b>SSL_get0_peer_certificate()</b> is not incremented, and must not be freed.</p>
<p><b>SSL_get_peer_certificate()</b> is an alias of <b>SSL_get1_peer_certificate()</b>.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>NULL</dt> 
<dd>No certificate was presented by the peer or no connection was established.</dd> 
<dt>Pointer to an X509 certificate</dt> 
<dd>The return value points to the certificate presented by the peer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_verify_result</b>(3), <b>SSL_CTX_set_verify</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_get0_peer_certificate()</b> and <b>SSL_get1_peer_certificate()</b> were added in 3.0.0. <b>SSL_get_peer_certificate()</b> was deprecated in 3.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
