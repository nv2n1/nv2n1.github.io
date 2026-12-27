---
title: "SSL_CTX_set_cert_cb(3)"
name: "ssl_ctx_set_cert_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_cert_cb/"
description: "SSL_CTX_set_cert_cb, SSL_set_cert_cb – handle certificate callback function"
---

<p>SSL_CTX_set_cert_cb, SSL_set_cert_cb – handle certificate callback function</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_cert_cb(SSL_CTX *c, int (*cert_cb)(SSL *ssl, void *arg),
                          void *arg);
 void SSL_set_cert_cb(SSL *s, int (*cert_cb)(SSL *ssl, void *arg), void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_cert_cb()</b> and <b>SSL_set_cert_cb()</b> sets the <i>cert_cb</i> callback, <i>arg</i> value is pointer which is passed to the application callback.</p>
<p>When <i>cert_cb</i> is NULL, no callback function is used.</p>
<p><i>cert_cb</i> is the application defined callback. It is called before a certificate will be used by a client or server. The callback can then inspect the passed <i>ssl</i> structure and set or clear any appropriate certificates. If the callback is successful it <b>MUST</b> return 1 even if no certificates have been set. A zero is returned on error which will abort the handshake with a fatal internal error alert. A negative return value will suspend the handshake and the handshake function will return immediately. <b>SSL_get_error</b>(3) will return SSL_ERROR_WANT_X509_LOOKUP to indicate, that the handshake was suspended. The next call to the handshake function will again lead to the call of <i>cert_cb</i>. It is the job of the <i>cert_cb</i> to store information about the state of the last call, if required to continue.</p> <h2>NOTES</h2>
<p>An application will typically call <b>SSL_use_certificate()</b> and <b>SSL_use_PrivateKey()</b> to set the end entity certificate and private key. It can add intermediate and optionally the root CA certificates using <b>SSL_add1_chain_cert()</b>.</p>
<p>It might also call <b>SSL_certs_clear()</b> to delete any certificates associated with the <b>SSL</b> object.</p>
<p>The certificate callback functionality supersedes the (largely broken) functionality provided by the old client certificate callback interface. It is <b>always</b> called even is a certificate is already set so the callback can modify or delete the existing certificate.</p>
<p>A more advanced callback might examine the handshake parameters and set whatever chain is appropriate. For example a legacy client supporting only TLSv1.0 might receive a certificate chain signed using SHA1 whereas a TLSv1.2 or later client which advertises support for SHA256 could receive a chain using SHA256.</p>
<p>Normal server sanity checks are performed on any certificates set by the callback. So if an EC chain is set for a curve the client does not support it will <b>not</b> be used.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_cert_cb()</b> and <b>SSL_set_cert_cb()</b> do not return values.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_use_certificate</b>(3), <b>SSL_add1_chain_cert</b>(3), <b>SSL_get_client_CA_list</b>(3), <b>SSL_clear</b>(3), <b>SSL_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
