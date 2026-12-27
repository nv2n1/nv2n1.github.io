---
title: "SSL_get_certificate(3)"
name: "ssl_get_certificate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_certificate/"
description: "SSL_get_certificate, SSL_get_privatekey – retrieve TLS/SSL certificate and private key"
---

<p>SSL_get_certificate, SSL_get_privatekey – retrieve TLS/SSL certificate and private key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 X509 *SSL_get_certificate(const SSL *s);
 EVP_PKEY *SSL_get_privatekey(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_certificate()</b> returns a pointer to an <b>X509</b> object representing a certificate used as the local peer's identity.</p>
<p>Multiple certificates can be configured; for example, a server might have both RSA and ECDSA certificates. The certificate which is returned by <b>SSL_get_certificate()</b> is determined as follows:</p>
<ul> <li>If it is called before certificate selection has occurred, it returns the most recently added certificate, or NULL if no certificate has been added.</li> <li>After certificate selection has occurred, it returns the certificate which was selected during the handshake, or NULL if no certificate was selected (for example, on a client where no client certificate is in use).</li>
</ul>
<p>Certificate selection occurs during the handshake; therefore, the value returned by <b>SSL_get_certificate()</b> during any callback made during the handshake process will depend on whether that callback is made before or after certificate selection occurs.</p>
<p>A specific use for <b>SSL_get_certificate()</b> is inside a callback set via a call to <b>SSL_CTX_set_tlsext_status_cb</b>(3). This callback occurs after certificate selection, where it can be used to examine a server's chosen certificate, for example for the purpose of identifying a certificate's OCSP responder URL so that an OCSP response can be obtained.</p>
<p><b>SSL_get_privatekey()</b> returns a pointer to the <b>EVP_PKEY</b> object corresponding to the certificate returned by <b>SSL_get_certificate()</b>, if any.</p> <h2>RETURN VALUES</h2>
<p>These functions return pointers to their respective objects, or NULL if no such object is available. Returned objects are owned by the SSL object and should not be freed by users of these functions.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_tlsext_status_cb</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
