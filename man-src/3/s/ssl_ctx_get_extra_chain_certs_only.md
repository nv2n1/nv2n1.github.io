---
title: "SSL_CTX_get_extra_chain_certs_only(3)"
name: "ssl_ctx_get_extra_chain_certs_only"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_extra_chain_certs_only/"
description: "SSL_CTX_add_extra_chain_cert, SSL_CTX_get_extra_chain_certs, SSL_CTX_get_extra_chain_certs_only, SSL_CTX_clear_extra_chain_certs – add, get or clear extra chain certificates"
---

<p>SSL_CTX_add_extra_chain_cert, SSL_CTX_get_extra_chain_certs, SSL_CTX_get_extra_chain_certs_only, SSL_CTX_clear_extra_chain_certs – add, get or clear extra chain certificates</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_add_extra_chain_cert(SSL_CTX *ctx, X509 *x509);
 long SSL_CTX_get_extra_chain_certs(SSL_CTX *ctx, STACK_OF(X509) **sk);
 long SSL_CTX_get_extra_chain_certs_only(SSL_CTX *ctx, STACK_OF(X509) **sk);
 long SSL_CTX_clear_extra_chain_certs(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_add_extra_chain_cert()</b> adds the certificate <b>x509</b> to the extra chain certificates associated with <b>ctx</b>. Several certificates can be added one after another.</p>
<p><b>SSL_CTX_get_extra_chain_certs()</b> retrieves the extra chain certificates associated with <b>ctx</b>, or the chain associated with the current certificate of <b>ctx</b> if the extra chain is empty. The returned stack should not be freed by the caller.</p>
<p><b>SSL_CTX_get_extra_chain_certs_only()</b> retrieves the extra chain certificates associated with <b>ctx</b>. The returned stack should not be freed by the caller.</p>
<p><b>SSL_CTX_clear_extra_chain_certs()</b> clears all extra chain certificates associated with <b>ctx</b>.</p>
<p>These functions are implemented as macros.</p> <h2>NOTES</h2>
<p>When sending a certificate chain, extra chain certificates are sent in order following the end entity certificate.</p>
<p>If no chain is specified, the library will try to complete the chain from the available CA certificates in the trusted CA storage, see <b>SSL_CTX_load_verify_locations</b>(3).</p>
<p>The <b>x509</b> certificate provided to <b>SSL_CTX_add_extra_chain_cert()</b> will be freed by the library when the <b>SSL_CTX</b> is destroyed. An application <b>should not</b> free the <b>x509</b> object.</p> <h2>RESTRICTIONS</h2>
<p>Only one set of extra chain certificates can be specified per SSL_CTX structure. Different chains for different certificates (for example if both RSA and DSA certificates are specified by the same server) or different SSL structures with the same parent SSL_CTX cannot be specified using this function. For more flexibility functions such as <b>SSL_add1_chain_cert()</b> should be used instead.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_add_extra_chain_cert()</b> and <b>SSL_CTX_clear_extra_chain_certs()</b> return 1 on success and 0 for failure. Check out the error stack to find out the reason for failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_use_certificate</b>(3), <b>SSL_CTX_set_client_cert_cb</b>(3), <b>SSL_CTX_load_verify_locations</b>(3) <b>SSL_CTX_set0_chain</b>(3) <b>SSL_CTX_set1_chain</b>(3) <b>SSL_CTX_add0_chain_cert</b>(3) <b>SSL_CTX_add1_chain_cert</b>(3) <b>SSL_set0_chain</b>(3) <b>SSL_set1_chain</b>(3) <b>SSL_add0_chain_cert</b>(3) <b>SSL_add1_chain_cert</b>(3) <b>SSL_CTX_build_cert_chain</b>(3) <b>SSL_build_cert_chain</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
