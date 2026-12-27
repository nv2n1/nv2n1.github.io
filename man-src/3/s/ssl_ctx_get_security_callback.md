---
title: "SSL_CTX_get_security_callback(3)"
name: "ssl_ctx_get_security_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_security_callback/"
description: "SSL_CTX_set_security_level, SSL_set_security_level, SSL_CTX_get_security_level, SSL_get_security_level, SSL_CTX_set_security_callback, SSL_set_security_callback, SSL_CTX_get_security_callback, SSL_get_security_callback, SSL_CTX_set0_security_ex_data, SSL_set0_security_ex_data, SSL_CTX_get0_security_ex_data, SSL_get0_security_ex_data – SSL/TLS security framework"
---

<p>SSL_CTX_set_security_level, SSL_set_security_level, SSL_CTX_get_security_level, SSL_get_security_level, SSL_CTX_set_security_callback, SSL_set_security_callback, SSL_CTX_get_security_callback, SSL_get_security_callback, SSL_CTX_set0_security_ex_data, SSL_set0_security_ex_data, SSL_CTX_get0_security_ex_data, SSL_get0_security_ex_data - SSL/TLS security framework</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_security_level(SSL_CTX *ctx, int level);
 void SSL_set_security_level(SSL *s, int level);
 int SSL_CTX_get_security_level(const SSL_CTX *ctx);
 int SSL_get_security_level(const SSL *s);
 void SSL_CTX_set_security_callback(SSL_CTX *ctx,
                                    int (*cb)(const SSL *s, const SSL_CTX *ctx,
                                              int op, int bits, int nid,
                                              void *other, void *ex));
 void SSL_set_security_callback(SSL *s,
                                int (*cb)(const SSL *s, const SSL_CTX *ctx,
                                          int op, int bits, int nid,
                                          void *other, void *ex));
 int (*SSL_CTX_get_security_callback(const SSL_CTX *ctx))(const SSL *s,
                                                          const SSL_CTX *ctx,
                                                          int op, int bits,
                                                          int nid, void *other,
                                                          void *ex);
 int (*SSL_get_security_callback(const SSL *s))(const SSL *s,
                                                const SSL_CTX *ctx, int op,
                                                int bits, int nid, void *other,
                                                void *ex);
 void SSL_CTX_set0_security_ex_data(SSL_CTX *ctx, void *ex);
 void SSL_set0_security_ex_data(SSL *s, void *ex);
 void *SSL_CTX_get0_security_ex_data(const SSL_CTX *ctx);
 void *SSL_get0_security_ex_data(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>SSL_CTX_set_security_level()</b> and <b>SSL_set_security_level()</b> set the security level to <b>level</b>. If not set the library default security level is used.</p>
<p>The functions <b>SSL_CTX_get_security_level()</b> and <b>SSL_get_security_level()</b> retrieve the current security level.</p>
<p><b>SSL_CTX_set_security_callback()</b>, <b>SSL_set_security_callback()</b>, <b>SSL_CTX_get_security_callback()</b> and <b>SSL_get_security_callback()</b> get or set the security callback associated with <b>ctx</b> or <b>s</b>. If not set a default security callback is used. The meaning of the parameters and the behaviour of the default callbacks is described below.</p>
<p><b>SSL_CTX_set0_security_ex_data()</b>, <b>SSL_set0_security_ex_data()</b>, <b>SSL_CTX_get0_security_ex_data()</b> and <b>SSL_get0_security_ex_data()</b> set the extra data pointer passed to the <b>ex</b> parameter of the callback. This value is passed to the callback verbatim and can be set to any convenient application specific value.</p> <h2>DEFAULT CALLBACK BEHAVIOUR</h2>
<p>If an application doesn't set its own security callback the default callback is used. It is intended to provide sane defaults. The meaning of each level is described below.</p>
<dl> 
<dt><b>Level 0</b></dt> 
<dd>Everything is permitted. This retains compatibility with previous versions of OpenSSL.</dd> 
<dt><b>Level 1</b></dt> 
<dd>The security level corresponds to a minimum of 80 bits of security. Any parameters offering below 80 bits of security are excluded. As a result RSA, DSA and DH keys shorter than 1024 bits and ECC keys shorter than 160 bits are prohibited. Any cipher suite using MD5 for the MAC is also prohibited. Any cipher suites using CCM with a 64 bit authentication tag are prohibited. Note that signatures using SHA1 and MD5 are also forbidden at this level as they have less than 80 security bits. Additionally, SSLv3, TLS 1.0, TLS 1.1 and DTLS 1.0 are all disabled at this level.</dd> 
<dt><b>Level 2</b></dt> 
<dd>Security level set to 112 bits of security. As a result RSA, DSA and DH keys shorter than 2048 bits and ECC keys shorter than 224 bits are prohibited. In addition to the level 1 exclusions any cipher suite using RC4 is also prohibited. Compression is disabled.</dd> 
<dt><b>Level 3</b></dt> 
<dd>Security level set to 128 bits of security. As a result RSA, DSA and DH keys shorter than 3072 bits and ECC keys shorter than 256 bits are prohibited. In addition to the level 2 exclusions cipher suites not offering forward secrecy are prohibited. Session tickets are disabled.</dd> 
<dt><b>Level 4</b></dt> 
<dd>Security level set to 192 bits of security. As a result RSA, DSA and DH keys shorter than 7680 bits and ECC keys shorter than 384 bits are prohibited. Cipher suites using SHA1 for the MAC are prohibited.</dd> 
<dt><b>Level 5</b></dt> 
<dd>Security level set to 256 bits of security. As a result RSA, DSA and DH keys shorter than 15360 bits and ECC keys shorter than 512 bits are prohibited.</dd>
</dl> <h2>APPLICATION DEFINED SECURITY CALLBACKS</h2>
<p>An application defined security callback is installed with <b>SSL_CTX_set_security_callback()</b> or <b>SSL_set_security_callback()</b> and replaces the default callback. It is consulted whenever the library needs to decide whether an algorithm, key, parameter or protocol version meets the configured security level. It should return 1 to permit the operation and 0 to reject it. A rejected parameter is not advertised or used, as appropriate.</p>
<p>The callback arguments are:</p>
<dl> 
<dt><b>s</b>, <b>ctx</b></dt> 
<dd>The <b>SSL</b> or <b>SSL_CTX</b> the check applies to. One of the two is NULL: checks originating from a connection pass <b>s</b> (with <b>ctx</b> NULL), and checks originating from a context pass <b>ctx</b> (with <b>s</b> NULL).</dd> 
<dt><b>op</b></dt> 
<dd>The operation being checked, one of the <b>SSL_SECOP_*</b> values below.</dd> 
<dt><b>bits</b></dt> 
<dd>The number of bits of security the parameter provides, or 0 when not meaningful for <b>op</b>.</dd> 
<dt><b>nid</b></dt> 
<dd>An identifier whose meaning depends on <b>op</b>, or <b>NID_undef</b> when not applicable.</dd> 
<dt><b>other</b></dt> 
<dd>A pointer to the object being checked, whose type depends on <b>op</b> as listed below. It is NULL when no object is associated with the operation.</dd> 
<dt><b>ex</b></dt> 
<dd>The extra data pointer previously set with <b>SSL_CTX_set0_security_ex_data()</b> or <b>SSL_set0_security_ex_data()</b>, or NULL.</dd>
</dl>
<p>Several operations have <b>_SUPPORTED</b>, <b>_SHARED</b> and <b>_CHECK</b> variants. The <i>supported</i> variant checks a parameter before advertising support for it. The <i>shared</i> variant checks a parameter when selecting from the options offered by both peers. The <i>check</i> variant checks a parameter the peer has selected before accepting it.</p>
<p>The defined operations, and the corresponding type of <b>other</b>, are:</p>
<dl> 
<dt><b>SSL_SECOP_CIPHER_SUPPORTED</b>, <b>SSL_SECOP_CIPHER_SHARED</b>, <b>SSL_SECOP_CIPHER_CHECK</b></dt> 
<dd>Advertise/select/accept a TLS cipher suite. <b>other</b> is the <b>SSL_CIPHER</b>.</dd> 
<dt><b>SSL_SECOP_CURVE_SUPPORTED</b>, <b>SSL_SECOP_CURVE_SHARED</b>, <b>SSL_SECOP_CURVE_CHECK</b></dt> 
<dd>Advertise/select/accept a named group used for key exchange, either an elliptic curve or a finite-field DH group. <b>nid</b> is the group and <b>other</b> points to its two byte TLS codepoint.</dd> 
<dt><b>SSL_SECOP_SIGALG_SUPPORTED</b>, <b>SSL_SECOP_SIGALG_SHARED</b>, <b>SSL_SECOP_SIGALG_CHECK</b>, <b>SSL_SECOP_SIGALG_MASK</b></dt> 
<dd>Advertise/select/accept a signature algorithm used in the handshake; <b>SSL_SECOP_SIGALG_MASK</b> is used when building the mask of permitted signature algorithms. <b>nid</b> is its hash and <b>other</b> points to its two byte TLS codepoint.</dd> 
<dt><b>SSL_SECOP_VERSION</b></dt> 
<dd>Negotiate a protocol version. <b>nid</b> is the version, for example <b>TLS1_2_VERSION</b>, and <b>other</b> is NULL.</dd> 
<dt><b>SSL_SECOP_TMP_DH</b></dt> 
<dd>Use an ephemeral DH key. <b>other</b> is the <b>EVP_PKEY</b>.</dd> 
<dt><b>SSL_SECOP_EE_KEY</b>, <b>SSL_SECOP_CA_KEY</b></dt> 
<dd>Accept an end entity or CA certificate public key. <b>other</b> is the <b>X509</b> certificate.</dd> 
<dt><b>SSL_SECOP_TICKET</b>, <b>SSL_SECOP_COMPRESSION</b></dt> 
<dd>Issue or accept a session ticket, or enable record compression. <b>other</b> is NULL.</dd>
</dl> <h2>NOTES</h2>
<p>The default security level can be configured when OpenSSL is compiled by setting <b>-DOPENSSL_TLS_SECURITY_LEVEL=level</b>. If not set then 2 is used.</p>
<p>The security framework disables or reject parameters inconsistent with the set security level. In the past this was difficult as applications had to set a number of distinct parameters (supported ciphers, supported curves supported signature algorithms) to achieve this end and some cases (DH parameter size for example) could not be checked at all.</p>
<p>By setting an appropriate security level much of this complexity can be avoided.</p>
<p>The bits of security limits affect all relevant parameters including cipher suite encryption algorithms, supported ECC curves, supported signature algorithms, DH parameter sizes, certificate key sizes and signature algorithms. This limit applies no matter what other custom settings an application has set: so if the cipher suite is set to <b>ALL</b> then only cipher suites consistent with the security level are permissible.</p>
<p>See SP800-57 for how the security limits are related to individual algorithms.</p>
<p>Some security levels require large key sizes for non-ECC public key algorithms which can severely degrade performance. For example 256 bits of security requires the use of RSA keys of at least 15360 bits in size.</p>
<p>Some restrictions can be gracefully handled: for example cipher suites offering insufficient security are not sent by the client and will not be selected by the server. Other restrictions such as the peer certificate key size or the DH parameter size will abort the handshake with a fatal alert.</p>
<p>Attempts to set certificates or parameters with insufficient security are also blocked. For example trying to set a certificate using a 512 bit RSA key or a certificate with a signature with SHA1 digest at level 1 using <b>SSL_CTX_use_certificate()</b>. Applications which do not check the return values for errors will misbehave: for example it might appear that a certificate is not set at all because it had been rejected.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_security_level()</b> and <b>SSL_set_security_level()</b> do not return values.</p>
<p><b>SSL_CTX_get_security_level()</b> and <b>SSL_get_security_level()</b> return a integer that represents the security level with <b>SSL_CTX</b> or <b>SSL</b>, respectively.</p>
<p><b>SSL_CTX_set_security_callback()</b> and <b>SSL_set_security_callback()</b> do not return values.</p>
<p><b>SSL_CTX_get_security_callback()</b> and <b>SSL_get_security_callback()</b> return the pointer to the security callback or NULL if the callback is not set.</p>
<p><b>SSL_CTX_get0_security_ex_data()</b> and <b>SSL_get0_security_ex_data()</b> return the extra data pointer or NULL if the ex data is not set.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
