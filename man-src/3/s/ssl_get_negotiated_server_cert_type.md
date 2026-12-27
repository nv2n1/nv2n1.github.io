---
title: "SSL_get_negotiated_server_cert_type(3)"
name: "ssl_get_negotiated_server_cert_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_negotiated_server_cert_type/"
description: "SSL_add_expected_rpk, SSL_get_negotiated_client_cert_type, SSL_get_negotiated_server_cert_type, SSL_get0_peer_rpk, SSL_SESSION_get0_peer_rpk – raw public key (RFC7250) support"
---

<p>SSL_add_expected_rpk, SSL_get_negotiated_client_cert_type, SSL_get_negotiated_server_cert_type, SSL_get0_peer_rpk, SSL_SESSION_get0_peer_rpk – raw public key (RFC7250) support</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_add_expected_rpk(SSL *s, EVP_PKEY *rpk);
 int SSL_get_negotiated_client_cert_type(const SSL *s);
 int SSL_get_negotiated_server_cert_type(const SSL *s);
 EVP_PKEY *SSL_get0_peer_rpk(const SSL *s);
 EVP_PKEY *SSL_SESSION_get0_peer_rpk(const SSL_SESSION *ss);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_add_expected_rpk()</b> adds a DANE TLSA record matching public key <b>rpk</b> to SSL <b>s</b>'s DANE validation policy.</p>
<p><b>SSL_get_negotiated_client_cert_type()</b> returns the connection's negotiated client certificate type.</p>
<p><b>SSL_get_negotiated_server_cert_type()</b> returns the connection's negotiated server certificate type.</p>
<p><b>SSL_get0_peer_rpk()</b> returns the peer's raw public key from SSL <b>s</b>.</p>
<p><b>SSL_SESSION_get0_peer_rpk()</b> returns the peer's raw public key from SSL_SESSION <b>ss</b>.</p> <h2>NOTES</h2>
<p>Raw public keys are used in place of certificates when the option is negotiated. <b>SSL_add_expected_rpk()</b> may be called multiple times to configure multiple trusted keys, this makes it possible to allow for key rotation, where a peer might be expected to offer an &quot;old&quot; or &quot;new&quot; key and the endpoint must be able to accept either one.</p>
<p>When raw public keys are used, the certificate verify callback is called, and may be used to inspect the public key via <b>X509_STORE_CTX_get0_rpk</b>(3). Raw public keys have no subject, issuer, validity dates nor digital signature to verify. They can, however, be matched verbatim or by their digest value, this is done by specifying one or more TLSA records, see <b>SSL_CTX_dane_enable</b>(3).</p>
<p>The raw public key is typically taken from the certificate assigned to the connection (e.g. via <b>SSL_use_certificate</b>(3)), but if a certificate is not configured, then the public key will be extracted from the assigned private key.</p>
<p>The <b>SSL_add_expected_rpk()</b> function is a wrapper around <b>SSL_dane_tlsa_add</b>(3). When DANE is enabled via <b>SSL_dane_enable</b>(3), the configured TLSA records will be used to validate the peer's public key or certificate. If DANE is not enabled, then no validation will occur.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_add_expected_rpk()</b> returns 1 on success and 0 on failure.</p>
<p><b>SSL_get0_peer_rpk()</b> and <b>SSL_SESSION_get0_peer_rpk()</b> return the peer's raw public key as an EVP_PKEY or NULL when the raw public key is not available.</p>
<p><b>SSL_get_negotiated_client_cert_type()</b> and <b>SSL_get_negotiated_server_cert_type()</b> return one of the following values:</p>
<dl> 
<dt>TLSEXT_cert_type_x509</dt> 
 
<dt>TLSEXT_cert_type_rpk</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_dane_enable</b>(3), <b>SSL_CTX_set_options</b>(3), <b>SSL_dane_enable</b>(3), <b>SSL_get_verify_result</b>(3), <b>SSL_set_verify</b>(3), <b>SSL_use_certificate</b>(3), <b>X509_STORE_CTX_get0_rpk</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023 The OpenSSL Project Authors. All Rights Reserved.</p>
