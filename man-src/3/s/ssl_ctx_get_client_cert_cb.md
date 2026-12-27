---
title: "SSL_CTX_get_client_cert_cb(3)"
name: "ssl_ctx_get_client_cert_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_client_cert_cb/"
description: "SSL_CTX_set_client_cert_cb, SSL_CTX_get_client_cert_cb – handle client certificate callback function"
---

<p>SSL_CTX_set_client_cert_cb, SSL_CTX_get_client_cert_cb – handle client certificate callback function</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_client_cert_cb(SSL_CTX *ctx,
                                 int (*client_cert_cb)(SSL *ssl, X509 **x509,
                                                       EVP_PKEY **pkey));
 int (*SSL_CTX_get_client_cert_cb(SSL_CTX *ctx))(SSL *ssl, X509 **x509,
                                                 EVP_PKEY **pkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_client_cert_cb()</b> sets the <i>client_cert_cb</i> callback, that is called when a client certificate is requested by a server and no certificate was yet set for the SSL object.</p>
<p>When <i>client_cert_cb</i> is NULL, no callback function is used.</p>
<p><b>SSL_CTX_get_client_cert_cb()</b> returns a pointer to the currently set callback function.</p>
<p><i>client_cert_cb</i> is the application defined callback. If it wants to set a certificate, a certificate/private key combination must be set using the <i>x509</i> and <i>pkey</i> arguments and &quot;1&quot; must be returned. The certificate will be installed into <i>ssl</i>, see the NOTES and BUGS sections. If no certificate should be set, &quot;0&quot; has to be returned and no certificate will be sent. A negative return value will suspend the handshake and the handshake function will return immediately. <b>SSL_get_error</b>(3) will return SSL_ERROR_WANT_X509_LOOKUP to indicate, that the handshake was suspended. The next call to the handshake function will again lead to the call of <i>client_cert_cb</i>. It is the job of the <i>client_cert_cb</i> to store information about the state of the last call, if required to continue.</p> <h2>NOTES</h2>
<p>During a handshake (or renegotiation) a server may request a certificate from the client. A client certificate must only be sent, when the server did send the request.</p>
<p>When a certificate was set using the <b>SSL_CTX_use_certificate</b>(3) family of functions, it will be sent to the server. The TLS standard requires that only a certificate is sent, if it matches the list of acceptable CAs sent by the server. This constraint is violated by the default behavior of the OpenSSL library. Using the callback function it is possible to implement a proper selection routine or to allow a user interaction to choose the certificate to be sent.</p>
<p>If a callback function is defined and no certificate was yet defined for the SSL object, the callback function will be called. If the callback function returns a certificate, the OpenSSL library will try to load the private key and certificate data into the SSL object using the <b>SSL_use_certificate()</b> and <b>SSL_use_private_key()</b> functions. Thus it will permanently install the certificate and key for this SSL object. It will not be reset by calling <b>SSL_clear</b>(3). If the callback returns no certificate, the OpenSSL library will not send a certificate.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_get_client_cert_cb()</b> returns function pointer of <i>client_cert_cb</i> or NULL if the callback is not set.</p> <h2>BUGS</h2>
<p>The <i>client_cert_cb</i> cannot return a complete certificate chain, it can only return one client certificate. If the chain only has a length of 2, the root CA certificate may be omitted according to the TLS standard and thus a standard conforming answer can be sent to the server. For a longer chain, the client must send the complete chain (with the option to leave out the root CA certificate). This can only be accomplished by either adding the intermediate CA certificates into the trusted certificate store for the SSL_CTX object (resulting in having to add CA certificates that otherwise maybe would not be trusted), or by adding the chain certificates using the <b>SSL_CTX_add_extra_chain_cert</b>(3) function, which is only available for the SSL_CTX object as a whole and that therefore probably can only apply for one client certificate, making the concept of the callback function (to allow the choice from several certificates) questionable.</p>
<p>Once the SSL object has been used in conjunction with the callback function, the certificate will be set for the SSL object and will not be cleared even when <b>SSL_clear</b>(3) is being called. It is therefore mandatory to destroy the SSL object using <b>SSL_free</b>(3) and create a new one to return to the previous state.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_use_certificate</b>(3), <b>SSL_CTX_add_extra_chain_cert</b>(3), <b>SSL_get_client_CA_list</b>(3), <b>SSL_clear</b>(3), <b>SSL_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
