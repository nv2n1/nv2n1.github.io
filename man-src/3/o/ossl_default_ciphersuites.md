---
title: "OSSL_default_ciphersuites(3)"
name: "ossl_default_ciphersuites"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_default_ciphersuites/"
description: "SSL_CTX_set_cipher_list, SSL_set_cipher_list, SSL_CTX_set_ciphersuites, SSL_set_ciphersuites, OSSL_default_cipher_list, OSSL_default_ciphersuites – choose list of available SSL_CIPHERs"
---

<p>SSL_CTX_set_cipher_list, SSL_set_cipher_list, SSL_CTX_set_ciphersuites, SSL_set_ciphersuites, OSSL_default_cipher_list, OSSL_default_ciphersuites – choose list of available SSL_CIPHERs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set_cipher_list(SSL_CTX *ctx, const char *str);
 int SSL_set_cipher_list(SSL *ssl, const char *str);
 int SSL_CTX_set_ciphersuites(SSL_CTX *ctx, const char *str);
 int SSL_set_ciphersuites(SSL *s, const char *str);
 const char *OSSL_default_cipher_list(void);
 const char *OSSL_default_ciphersuites(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_cipher_list()</b> sets the list of available ciphers (TLSv1.2 and below) for <b>ctx</b> using the control string <b>str</b>. The format of the string is described in <b>openssl-ciphers</b>(1). As of OpenSSL 4.0, <b>str</b> is processed case-insensitively. The list of ciphers is inherited by all <b>ssl</b> objects created from <b>ctx</b>. This function does not affect TLSv1.3 ciphersuites. Use <b>SSL_CTX_set_ciphersuites()</b> to configure those. <b>ctx</b> <b>MUST NOT</b> be NULL.</p>
<p><b>SSL_set_cipher_list()</b> sets the list of ciphers (TLSv1.2 and below) only for <b>ssl</b>.</p>
<p><b>SSL_CTX_set_ciphersuites()</b> is used to configure the available TLSv1.3 ciphersuites for <b>ctx</b>. This is a simple colon (&quot;:&quot;) separated list of TLSv1.3 ciphersuite names in order of preference. As of OpenSSL 4.0, <b>str</b> is processed case-insensitively. Valid TLSv1.3 ciphersuite names are:</p>
<dl> 
<dt>TLS_AES_128_GCM_SHA256</dt> 
 
<dt>TLS_AES_256_GCM_SHA384</dt> 
 
<dt>TLS_CHACHA20_POLY1305_SHA256</dt> 
 
<dt>TLS_AES_128_CCM_SHA256</dt> 
 
<dt>TLS_AES_128_CCM_8_SHA256</dt> 
 
<dt>TLS_SM4_GCM_SM3</dt> 
 
<dt>TLS_SM4_CCM_SM3</dt> 
 
<dt>TLS_SHA384_SHA384 - integrity-only</dt> 
 
<dt>TLS_SHA256_SHA256 - integrity-only</dt> 

</dl>
<p>An empty list is permissible. The default value for this setting is:</p>
<p>&quot;TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256&quot;</p>
<p><b>SSL_set_ciphersuites()</b> is the same as <b>SSL_CTX_set_ciphersuites()</b> except it configures the ciphersuites for <b>ssl</b>.</p>
<p><b>OSSL_default_cipher_list()</b> returns the default cipher string for TLSv1.2 (and earlier) ciphers. <b>OSSL_default_ciphersuites()</b> returns the default cipher string for TLSv1.3 ciphersuites.</p> <h2>NOTES</h2>
<p>The control string <b>str</b> for <b>SSL_CTX_set_cipher_list()</b>, <b>SSL_set_cipher_list()</b>, <b>SSL_CTX_set_ciphersuites()</b> and <b>SSL_set_ciphersuites()</b> should be universally usable and not depend on details of the library configuration (ciphers compiled in). Thus no syntax checking takes place. Items that are not recognized, because the corresponding ciphers are not compiled in or because they are mistyped, are simply ignored. Failure is only flagged if no ciphers could be collected at all.</p>
<p>It should be noted, that inclusion of a cipher to be used into the list is a necessary condition. On the client side, the inclusion into the list is also sufficient unless the security level excludes it. On the server side, additional restrictions apply. All ciphers have additional requirements. ADH ciphers don't need a certificate, but DH-parameters must have been set. All other ciphers need a corresponding certificate and key.</p>
<p>An RSA cipher can only be chosen, when an RSA certificate is available. RSA ciphers using DHE need a certificate and key and additional DH-parameters (see <b>SSL_CTX_set_tmp_dh_callback</b>(3)).</p>
<p>A DSA cipher can only be chosen, when a DSA certificate is available. DSA ciphers always use DH key exchange and therefore need DH-parameters (see <b>SSL_CTX_set_tmp_dh_callback</b>(3)).</p>
<p>When these conditions are not met for any cipher in the list (e.g. a client only supports export RSA ciphers with an asymmetric key length of 512 bits and the server is not configured to use temporary RSA keys), the &quot;no shared cipher&quot; (SSL_R_NO_SHARED_CIPHER) error is generated and the handshake will fail.</p>
<p><b>OSSL_default_cipher_list()</b> and <b>OSSL_default_ciphersuites()</b> replace SSL_DEFAULT_CIPHER_LIST and TLS_DEFAULT_CIPHERSUITES, respectively. The cipher list defines are deprecated as of 3.0.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_cipher_list()</b> and <b>SSL_set_cipher_list()</b> return 1 if any cipher could be selected and 0 on complete failure.</p>
<p><b>SSL_CTX_set_ciphersuites()</b> and <b>SSL_set_ciphersuites()</b> return 1 if the requested ciphersuite list was configured, and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_ciphers</b>(3), <b>SSL_CTX_use_certificate</b>(3), <b>SSL_CTX_set_tmp_dh_callback</b>(3), <b>openssl-ciphers</b>(1)</p> <h2>HISTORY</h2>
<p><b>OSSL_default_cipher_list()</b> and <b>OSSL_default_ciphersites()</b> are new in 3.0.</p>
<p>Cipher names were case-sensitive prior to OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
