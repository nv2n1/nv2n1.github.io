---
title: "SSL_CIPHER_get_handshake_digest(3)"
name: "ssl_cipher_get_handshake_digest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_cipher_get_handshake_digest/"
description: "SSL_CIPHER_get_name, SSL_CIPHER_standard_name, OPENSSL_cipher_name, SSL_CIPHER_get_bits, SSL_CIPHER_get_version, SSL_CIPHER_description, SSL_CIPHER_get_cipher_nid, SSL_CIPHER_get_digest_nid, SSL_CIPHER_get_handshake_digest, SSL_CIPHER_get_kx_nid, SSL_CIPHER_get_auth_nid, SSL_CIPHER_is_aead, SSL_CIPHER_find, SSL_CIPHER_get_id, SSL_CIPHER_get_protocol_id – get SSL_CIPHER properties"
---

<p>SSL_CIPHER_get_name, SSL_CIPHER_standard_name, OPENSSL_cipher_name, SSL_CIPHER_get_bits, SSL_CIPHER_get_version, SSL_CIPHER_description, SSL_CIPHER_get_cipher_nid, SSL_CIPHER_get_digest_nid, SSL_CIPHER_get_handshake_digest, SSL_CIPHER_get_kx_nid, SSL_CIPHER_get_auth_nid, SSL_CIPHER_is_aead, SSL_CIPHER_find, SSL_CIPHER_get_id, SSL_CIPHER_get_protocol_id - get SSL_CIPHER properties</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_CIPHER_get_name(const SSL_CIPHER *cipher);
 const char *SSL_CIPHER_standard_name(const SSL_CIPHER *cipher);
 const char *OPENSSL_cipher_name(const char *stdname);
 int SSL_CIPHER_get_bits(const SSL_CIPHER *cipher, int *alg_bits);
 const char *SSL_CIPHER_get_version(const SSL_CIPHER *cipher);
 char *SSL_CIPHER_description(const SSL_CIPHER *cipher, char *buf, int size);
 int SSL_CIPHER_get_cipher_nid(const SSL_CIPHER *c);
 int SSL_CIPHER_get_digest_nid(const SSL_CIPHER *c);
 const EVP_MD *SSL_CIPHER_get_handshake_digest(const SSL_CIPHER *c);
 int SSL_CIPHER_get_kx_nid(const SSL_CIPHER *c);
 int SSL_CIPHER_get_auth_nid(const SSL_CIPHER *c);
 int SSL_CIPHER_is_aead(const SSL_CIPHER *c);
 const SSL_CIPHER *SSL_CIPHER_find(SSL *ssl, const unsigned char *ptr);
 uint32_t SSL_CIPHER_get_id(const SSL_CIPHER *c);
 uint16_t SSL_CIPHER_get_protocol_id(const SSL_CIPHER *c);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CIPHER_get_name()</b> returns a pointer to the name of <b>cipher</b>. If the <b>cipher</b> is NULL, it returns &quot;(NONE)&quot;.</p>
<p><b>SSL_CIPHER_standard_name()</b> returns a pointer to the standard RFC name of <b>cipher</b>. If the <b>cipher</b> is NULL, it returns &quot;(NONE)&quot;. If the <b>cipher</b> has no standard name, it returns <b>NULL</b>. If <b>cipher</b> was defined in both SSLv3 and TLS, it returns the TLS name.</p>
<p><b>OPENSSL_cipher_name()</b> returns a pointer to the OpenSSL name of <b>stdname</b>. If the <b>stdname</b> is NULL, or <b>stdname</b> has no corresponding OpenSSL name, it returns &quot;(NONE)&quot;. Where both exist, <b>stdname</b> should be the TLS name rather than the SSLv3 name.</p>
<p><b>SSL_CIPHER_get_bits()</b> returns the number of secret bits used for <b>cipher</b>. If <b>cipher</b> is NULL, 0 is returned.</p>
<p><b>SSL_CIPHER_get_version()</b> returns string which indicates the SSL/TLS protocol version that first defined the cipher. It returns &quot;(NONE)&quot; if <b>cipher</b> is NULL.</p>
<p><b>SSL_CIPHER_get_cipher_nid()</b> returns the cipher NID corresponding to <b>c</b>. If there is no cipher (e.g. for cipher suites with no encryption) then <b>NID_undef</b> is returned.</p>
<p><b>SSL_CIPHER_get_digest_nid()</b> returns the digest NID corresponding to the MAC used by <b>c</b> during record encryption/decryption. If there is no digest (e.g. for AEAD cipher suites) then <b>NID_undef</b> is returned.</p>
<p><b>SSL_CIPHER_get_handshake_digest()</b> returns an EVP_MD for the digest used during the SSL/TLS handshake when using the SSL_CIPHER <b>c</b>. Note that this may be different to the digest used to calculate the MAC for encrypted records.</p>
<p><b>SSL_CIPHER_get_kx_nid()</b> returns the key exchange NID corresponding to the method used by <b>c</b>. If there is no key exchange, then <b>NID_undef</b> is returned. If any appropriate key exchange algorithm can be used (as in the case of TLS 1.3 cipher suites) <b>NID_kx_any</b> is returned. Examples (not comprehensive):</p>

<pre> NID_kx_rsa
 NID_kx_ecdhe
 NID_kx_dhe
 NID_kx_psk
</pre>
<p><b>SSL_CIPHER_get_auth_nid()</b> returns the authentication NID corresponding to the method used by <b>c</b>. If there is no authentication, then <b>NID_undef</b> is returned. If any appropriate authentication algorithm can be used (as in the case of TLS 1.3 cipher suites) <b>NID_auth_any</b> is returned. Examples (not comprehensive):</p>

<pre> NID_auth_rsa
 NID_auth_ecdsa
 NID_auth_psk
</pre>
<p><b>SSL_CIPHER_is_aead()</b> returns 1 if the cipher <b>c</b> is AEAD (e.g. GCM or ChaCha20/Poly1305), and 0 if it is not AEAD.</p>
<p><b>SSL_CIPHER_find()</b> returns a <b>SSL_CIPHER</b> structure which has the cipher ID stored in <b>ptr</b>. The <b>ptr</b> parameter is a two element array of <b>char</b>, which stores the two-byte TLS cipher ID (as allocated by IANA) in network byte order. This parameter is usually retrieved from a TLS packet by using functions like <b>SSL_client_hello_get0_ciphers</b>(3). <b>SSL_CIPHER_find()</b> returns NULL if an error occurs or the indicated cipher is not found.</p>
<p><b>SSL_CIPHER_get_id()</b> returns the OpenSSL-specific ID of the given cipher <b>c</b>. That ID is not the same as the IANA-specific ID.</p>
<p><b>SSL_CIPHER_get_protocol_id()</b> returns the two-byte ID used in the TLS protocol of the given cipher <b>c</b>.</p>
<p><b>SSL_CIPHER_description()</b> returns a textual description of the cipher used into the buffer <b>buf</b> of length <b>len</b> provided. If <b>buf</b> is provided, it must be at least 128 bytes. If <b>buf</b> is NULL it will be allocated using <b>OPENSSL_malloc()</b>. If the provided buffer is too small, or the allocation fails, <b>NULL</b> is returned.</p>
<p>The string returned by <b>SSL_CIPHER_description()</b> consists of several fields separated by whitespace:</p>
<dl> 
<dt>&lt;ciphername&gt;</dt> 
<dd>Textual representation of the cipher name.</dd> 
<dt>&lt;protocol version&gt;</dt> 
<dd>The minimum protocol version that the ciphersuite supports, such as <b>TLSv1.2</b>. Note that this is not always the same as the protocol version in which the ciphersuite was first defined because some ciphersuites are backwards compatible with earlier protocol versions.</dd> 
<dt>Kx=&lt;key exchange&gt;</dt> 
<dd>Key exchange method such as <b>RSA</b>, <b>ECDHE</b>, etc.</dd> 
<dt>Au=&lt;authentication&gt;</dt> 
<dd>Authentication method such as <b>RSA</b>, <b>None</b>, etc.. None is the representation of anonymous ciphers.</dd> 
<dt>Enc=&lt;symmetric encryption method&gt;</dt> 
<dd>Encryption method, with number of secret bits, such as <b>AESGCM(128)</b>.</dd> 
<dt>Mac=&lt;message authentication code&gt;</dt> 
<dd>Message digest, such as <b>SHA256</b>.</dd>
</dl>
<p>Some examples for the output of <b>SSL_CIPHER_description()</b>:</p>

<pre> ECDHE-RSA-AES256-GCM-SHA256 TLSv1.2 Kx=ECDH     Au=RSA  Enc=AESGCM(256) Mac=AEAD
 RSA-PSK-AES256-CBC-SHA384 TLSv1.0 Kx=RSAPSK   Au=RSA  Enc=AES(256)  Mac=SHA384
</pre> <h2>RETURN VALUES</h2>
<p><b>SSL_CIPHER_get_name()</b>, <b>SSL_CIPHER_standard_name()</b>, <b>OPENSSL_cipher_name()</b>, <b>SSL_CIPHER_get_version()</b> and <b>SSL_CIPHER_description()</b> return the corresponding value in a NUL-terminated string for a specific cipher or &quot;(NONE)&quot; if the cipher is not found.</p>
<p><b>SSL_CIPHER_get_bits()</b> returns a positive integer representing the number of secret bits or 0 if an error occurred.</p>
<p><b>SSL_CIPHER_get_cipher_nid()</b>, <b>SSL_CIPHER_get_digest_nid()</b>, <b>SSL_CIPHER_get_kx_nid()</b> and <b>SSL_CIPHER_get_auth_nid()</b> return the NID value or <b>NID_undef</b> if an error occurred.</p>
<p><b>SSL_CIPHER_get_handshake_digest()</b> returns a valid <b>EVP_MD</b> structure or NULL if an error occurred.</p>
<p><b>SSL_CIPHER_is_aead()</b> returns 1 if the cipher is AEAD or 0 otherwise.</p>
<p><b>SSL_CIPHER_find()</b> returns a valid <b>SSL_CIPHER</b> structure or NULL if an error occurred.</p>
<p><b>SSL_CIPHER_get_id()</b> returns a 4-byte integer representing the OpenSSL-specific ID.</p>
<p><b>SSL_CIPHER_get_protocol_id()</b> returns a 2-byte integer representing the TLS protocol-specific ID.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_current_cipher</b>(3), <b>SSL_get_ciphers</b>(3), <b>openssl-ciphers</b>(1)</p> <h2>HISTORY</h2>
<p>The <b>SSL_CIPHER_get_version()</b> function was updated to always return the correct protocol string in OpenSSL 1.1.0.</p>
<p>The <b>SSL_CIPHER_description()</b> function was changed to return <b>NULL</b> on error, rather than a fixed string, in OpenSSL 1.1.0.</p>
<p>The <b>SSL_CIPHER_get_handshake_digest()</b> function was added in OpenSSL 1.1.1.</p>
<p>The <b>SSL_CIPHER_standard_name()</b> function was globally available in OpenSSL 1.1.1. <br/> Before OpenSSL 1.1.1, tracing (<b>enable-ssl-trace</b> argument to Configure) was required to enable this function.</p>
<p>The <b>OPENSSL_cipher_name()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
