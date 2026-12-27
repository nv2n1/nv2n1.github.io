---
title: "SSL_CTX_select_current_cert(3)"
name: "ssl_ctx_select_current_cert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_select_current_cert/"
description: "SSL_CTX_set0_chain, SSL_CTX_set1_chain, SSL_CTX_add0_chain_cert, SSL_CTX_add1_chain_cert, SSL_CTX_get0_chain_certs, SSL_CTX_clear_chain_certs, SSL_set0_chain, SSL_set1_chain, SSL_add0_chain_cert, SSL_add1_chain_cert, SSL_get0_chain_certs, SSL_clear_chain_certs, SSL_CTX_build_cert_chain, SSL_build_cert_chain, SSL_CTX_select_current_cert, SSL_select_current_cert, SSL_CTX_set_current_cert, SSL_set_current_cert – extra chain certificate processing"
---

<p>SSL_CTX_set0_chain, SSL_CTX_set1_chain, SSL_CTX_add0_chain_cert, SSL_CTX_add1_chain_cert, SSL_CTX_get0_chain_certs, SSL_CTX_clear_chain_certs, SSL_set0_chain, SSL_set1_chain, SSL_add0_chain_cert, SSL_add1_chain_cert, SSL_get0_chain_certs, SSL_clear_chain_certs, SSL_CTX_build_cert_chain, SSL_build_cert_chain, SSL_CTX_select_current_cert, SSL_select_current_cert, SSL_CTX_set_current_cert, SSL_set_current_cert - extra chain certificate processing</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set0_chain(SSL_CTX *ctx, STACK_OF(X509) *sk);
 int SSL_CTX_set1_chain(SSL_CTX *ctx, STACK_OF(X509) *sk);
 int SSL_CTX_add0_chain_cert(SSL_CTX *ctx, X509 *x509);
 int SSL_CTX_add1_chain_cert(SSL_CTX *ctx, X509 *x509);
 int SSL_CTX_get0_chain_certs(SSL_CTX *ctx, STACK_OF(X509) **sk);
 int SSL_CTX_clear_chain_certs(SSL_CTX *ctx);
 int SSL_set0_chain(SSL *ssl, STACK_OF(X509) *sk);
 int SSL_set1_chain(SSL *ssl, STACK_OF(X509) *sk);
 int SSL_add0_chain_cert(SSL *ssl, X509 *x509);
 int SSL_add1_chain_cert(SSL *ssl, X509 *x509);
 int SSL_get0_chain_certs(SSL *ssl, STACK_OF(X509) **sk);
 int SSL_clear_chain_certs(SSL *ssl);
 int SSL_CTX_build_cert_chain(SSL_CTX *ctx, flags);
 int SSL_build_cert_chain(SSL *ssl, flags);
 int SSL_CTX_select_current_cert(SSL_CTX *ctx, X509 *x509);
 int SSL_select_current_cert(SSL *ssl, X509 *x509);
 int SSL_CTX_set_current_cert(SSL_CTX *ctx, long op);
 int SSL_set_current_cert(SSL *ssl, long op);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set0_chain()</b> and <b>SSL_CTX_set1_chain()</b> set the certificate chain associated with the current certificate of <b>ctx</b> to <b>sk</b>.</p>
<p><b>SSL_CTX_add0_chain_cert()</b> and <b>SSL_CTX_add1_chain_cert()</b> append the single certificate <b>x509</b> to the chain associated with the current certificate of <b>ctx</b>.</p>
<p><b>SSL_CTX_get0_chain_certs()</b> retrieves the chain associated with the current certificate of <b>ctx</b>.</p>
<p><b>SSL_CTX_clear_chain_certs()</b> clears any existing chain associated with the current certificate of <b>ctx</b>. (This is implemented by calling <b>SSL_CTX_set0_chain()</b> with <b>sk</b> set to <b>NULL</b>).</p>
<p><b>SSL_CTX_build_cert_chain()</b> builds the certificate chain for <b>ctx</b>. Normally this uses the chain store or the verify store if the chain store is not set. If the function is successful the built chain will replace any existing chain. The <b>flags</b> parameter can be set to <b>SSL_BUILD_CHAIN_FLAG_UNTRUSTED</b> to use existing chain certificates as untrusted CAs, <b>SSL_BUILD_CHAIN_FLAG_NO_ROOT</b> to omit the root CA from the built chain, <b>SSL_BUILD_CHAIN_FLAG_CHECK</b> to use all existing chain certificates only to build the chain (effectively sanity checking and rearranging them if necessary), the flag <b>SSL_BUILD_CHAIN_FLAG_IGNORE_ERROR</b> ignores any errors during verification: if flag <b>SSL_BUILD_CHAIN_FLAG_CLEAR_ERROR</b> is also set verification errors are cleared from the error queue. Details of the chain building process are described in &quot;Certification Path Building&quot; in <b>openssl-verification-options</b>(1).</p>
<p>Each of these functions operates on the <i>current</i> end entity (i.e. server or client) certificate. This is the last certificate loaded or selected on the corresponding <b>ctx</b> structure.</p>
<p><b>SSL_CTX_select_current_cert()</b> selects <b>x509</b> as the current end entity certificate, but only if <b>x509</b> has already been loaded into <b>ctx</b> using a function such as <b>SSL_CTX_use_certificate()</b>.</p>
<p><b>SSL_set0_chain()</b>, <b>SSL_set1_chain()</b>, <b>SSL_add0_chain_cert()</b>, <b>SSL_add1_chain_cert()</b>, <b>SSL_get0_chain_certs()</b>, <b>SSL_clear_chain_certs()</b>, <b>SSL_build_cert_chain()</b>, <b>SSL_select_current_cert()</b> and <b>SSL_set_current_cert()</b> are similar except they apply to SSL structure <b>ssl</b>.</p>
<p><b>SSL_CTX_set_current_cert()</b> changes the current certificate to a value based on the <b>op</b> argument. Currently <b>op</b> can be <b>SSL_CERT_SET_FIRST</b> to use the first valid certificate or <b>SSL_CERT_SET_NEXT</b> to set the next valid certificate after the current certificate. These two operations can be used to iterate over all certificates in an <b>SSL_CTX</b> structure.</p>
<p><b>SSL_set_current_cert()</b> also supports the option <b>SSL_CERT_SET_SERVER</b>. If <b>ssl</b> is a server and has sent a certificate to a connected client this option sets that certificate to the current certificate and returns 1. If the negotiated cipher suite is anonymous (and thus no certificate will be sent) 2 is returned and the current certificate is unchanged. If <b>ssl</b> is not a server or a certificate has not been sent 0 is returned and the current certificate is unchanged.</p>
<p>All these functions are implemented as macros. Those containing a <b>1</b> increment the reference count of the supplied certificate or chain so it must be freed at some point after the operation. Those containing a <b>0</b> do not increment reference counts and the supplied certificate or chain <b>MUST NOT</b> be freed after the operation.</p> <h2>NOTES</h2>
<p>The chains associate with an SSL_CTX structure are copied to any SSL structures when <b>SSL_new()</b> is called. SSL structures will not be affected by any chains subsequently changed in the parent SSL_CTX.</p>
<p>One chain can be set for each key type supported by a server. So, for example, an RSA and a DSA certificate can (and often will) have different chains.</p>
<p>The functions <b>SSL_CTX_build_cert_chain()</b> and <b>SSL_build_cert_chain()</b> can be used to check application configuration and to ensure any necessary subordinate CAs are sent in the correct order. Misconfigured applications sending incorrect certificate chains often cause problems with peers.</p>
<p>For example an application can add any set of certificates using <b>SSL_CTX_use_certificate_chain_file()</b> then call <b>SSL_CTX_build_cert_chain()</b> with the option <b>SSL_BUILD_CHAIN_FLAG_CHECK</b> to check and reorder them.</p>
<p>Applications can issue non fatal warnings when checking chains by setting the flag <b>SSL_BUILD_CHAIN_FLAG_IGNORE_ERRORS</b> and checking the return value.</p>
<p>Calling <b>SSL_CTX_build_cert_chain()</b> or <b>SSL_build_cert_chain()</b> is more efficient than the automatic chain building as it is only performed once. Automatic chain building is performed on each new session.</p>
<p>If any certificates are added using these functions no certificates added using <b>SSL_CTX_add_extra_chain_cert()</b> will be used.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_current_cert()</b> with <b>SSL_CERT_SET_SERVER</b> return 1 for success, 2 if no server certificate is used because the cipher suites is anonymous and 0 for failure.</p>
<p><b>SSL_CTX_build_cert_chain()</b> and <b>SSL_build_cert_chain()</b> return 1 for success and 0 for failure. If the flag <b>SSL_BUILD_CHAIN_FLAG_IGNORE_ERROR</b> and a verification error occurs then 2 is returned.</p>
<p>All other functions return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_add_extra_chain_cert</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
