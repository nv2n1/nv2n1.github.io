---
title: "SSL_CTX_get0_verify_cert_store(3)"
name: "ssl_ctx_get0_verify_cert_store"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get0_verify_cert_store/"
description: "SSL_CTX_set0_verify_cert_store, SSL_CTX_set1_verify_cert_store, SSL_CTX_set0_chain_cert_store, SSL_CTX_set1_chain_cert_store, SSL_set0_verify_cert_store, SSL_set1_verify_cert_store, SSL_set0_chain_cert_store, SSL_set1_chain_cert_store, SSL_CTX_get0_verify_cert_store, SSL_CTX_get0_chain_cert_store, SSL_get0_verify_cert_store, SSL_get0_chain_cert_store – set certificate verification or chain store"
---

<p>SSL_CTX_set0_verify_cert_store, SSL_CTX_set1_verify_cert_store, SSL_CTX_set0_chain_cert_store, SSL_CTX_set1_chain_cert_store, SSL_set0_verify_cert_store, SSL_set1_verify_cert_store, SSL_set0_chain_cert_store, SSL_set1_chain_cert_store, SSL_CTX_get0_verify_cert_store, SSL_CTX_get0_chain_cert_store, SSL_get0_verify_cert_store, SSL_get0_chain_cert_store - set certificate verification or chain store</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set0_verify_cert_store(SSL_CTX *ctx, X509_STORE *st);
 int SSL_CTX_set1_verify_cert_store(SSL_CTX *ctx, X509_STORE *st);
 int SSL_CTX_set0_chain_cert_store(SSL_CTX *ctx, X509_STORE *st);
 int SSL_CTX_set1_chain_cert_store(SSL_CTX *ctx, X509_STORE *st);
 int SSL_CTX_get0_verify_cert_store(SSL_CTX *ctx, X509_STORE **st);
 int SSL_CTX_get0_chain_cert_store(SSL_CTX *ctx, X509_STORE **st);
 int SSL_set0_verify_cert_store(SSL *ctx, X509_STORE *st);
 int SSL_set1_verify_cert_store(SSL *ctx, X509_STORE *st);
 int SSL_set0_chain_cert_store(SSL *ctx, X509_STORE *st);
 int SSL_set1_chain_cert_store(SSL *ctx, X509_STORE *st);
 int SSL_get0_verify_cert_store(SSL *ctx, X509_STORE **st);
 int SSL_get0_chain_cert_store(SSL *ctx, X509_STORE **st);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set0_verify_cert_store()</b> and <b>SSL_CTX_set1_verify_cert_store()</b> set the certificate store used for certificate verification to <b>st</b>.</p>
<p><b>SSL_CTX_set0_chain_cert_store()</b> and <b>SSL_CTX_set1_chain_cert_store()</b> set the certificate store used for certificate chain building to <b>st</b>.</p>
<p><b>SSL_set0_verify_cert_store()</b>, <b>SSL_set1_verify_cert_store()</b>, <b>SSL_set0_chain_cert_store()</b> and <b>SSL_set1_chain_cert_store()</b> are similar except they apply to SSL structure <b>ssl</b>.</p>
<p><b>SSL_CTX_get0_verify_chain_store()</b>, <b>SSL_get0_verify_chain_store()</b>, <b>SSL_CTX_get0_chain_cert_store()</b> and <b>SSL_get0_chain_cert_store()</b> retrieve the objects previously set via the above calls. A pointer to the object (or NULL if no such object has been set) is written to <b>*st</b>.</p>
<p>All these functions are implemented as macros. Those containing a <b>1</b> increment the reference count of the supplied store so it must be freed at some point after the operation. Those containing a <b>0</b> do not increment reference counts and the supplied store <b>MUST NOT</b> be freed after the operation.</p> <h2>NOTES</h2>
<p>The stores pointers associated with an SSL_CTX structure are copied to any SSL structures when <b>SSL_new()</b> is called. As a result SSL structures will not be affected if the parent SSL_CTX store pointer is set to a new value.</p>
<p>The verification store is used to verify the certificate chain sent by the peer: that is an SSL/TLS client will use the verification store to verify the server's certificate chain and an SSL/TLS server will use it to verify any client certificate chain.</p>
<p>The chain store is used to build the certificate chain. Details of the chain building and checking process are described in &quot;Certification Path Building&quot; in <b>openssl-verification-options</b>(1) and &quot;Certification Path Validation&quot; in <b>openssl-verification-options</b>(1).</p>
<p>If the mode <b>SSL_MODE_NO_AUTO_CHAIN</b> is set or a certificate chain is configured already (for example using the functions such as <b>SSL_CTX_add1_chain_cert</b>(3) or <b>SSL_CTX_add_extra_chain_cert</b>(3)) then automatic chain building is disabled.</p>
<p>If the mode <b>SSL_MODE_NO_AUTO_CHAIN</b> is set then automatic chain building is disabled.</p>
<p>If the chain or the verification store is not set then the store associated with the parent SSL_CTX is used instead to retain compatibility with previous versions of OpenSSL.</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_add_extra_chain_cert</b>(3) <b>SSL_CTX_set0_chain</b>(3) <b>SSL_CTX_set1_chain</b>(3) <b>SSL_CTX_add0_chain_cert</b>(3) <b>SSL_CTX_add1_chain_cert</b>(3) <b>SSL_set0_chain</b>(3) <b>SSL_set1_chain</b>(3) <b>SSL_add0_chain_cert</b>(3) <b>SSL_add1_chain_cert</b>(3) <b>SSL_CTX_build_cert_chain</b>(3) <b>SSL_build_cert_chain</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
