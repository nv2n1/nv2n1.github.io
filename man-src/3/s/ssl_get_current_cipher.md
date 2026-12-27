---
title: "SSL_get_current_cipher(3)"
name: "ssl_get_current_cipher"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_current_cipher/"
description: "SSL_get_current_cipher, SSL_get_cipher_name, SSL_get_cipher, SSL_get_cipher_bits, SSL_get_cipher_version, SSL_get_pending_cipher – get SSL_CIPHER of a connection"
---

<p>SSL_get_current_cipher, SSL_get_cipher_name, SSL_get_cipher, SSL_get_cipher_bits, SSL_get_cipher_version, SSL_get_pending_cipher – get SSL_CIPHER of a connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const SSL_CIPHER *SSL_get_current_cipher(const SSL *ssl);
 const SSL_CIPHER *SSL_get_pending_cipher(const SSL *ssl);
 const char *SSL_get_cipher_name(const SSL *s);
 const char *SSL_get_cipher(const SSL *s);
 int SSL_get_cipher_bits(const SSL *s, int *np);
 const char *SSL_get_cipher_version(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_current_cipher()</b> returns a pointer to an SSL_CIPHER object containing the description of the actually used cipher of a connection established with the <b>ssl</b> object. <b>ssl</b> <b>MUST NOT</b> be NULL. See <b>SSL_CIPHER_get_name</b>(3) for more details.</p>
<p><b>SSL_get_cipher_name()</b> obtains the name of the currently used cipher. <b>SSL_get_cipher()</b> is identical to <b>SSL_get_cipher_name()</b>. <b>SSL_get_cipher_bits()</b> is a macro to obtain the number of secret/algorithm bits used and <b>SSL_get_cipher_version()</b> returns the protocol name.</p>
<p><b>SSL_get_pending_cipher()</b> returns a pointer to an SSL_CIPHER object containing the description of the cipher (if any) that has been negotiated for future use on the connection established with the <b>ssl</b> object, but is not yet in use. This may be the case during handshake processing, when control flow can be returned to the application via any of several callback methods. The internal sequencing of handshake processing and callback invocation is not guaranteed to be stable from release to release, and at present only the callback set by <b>SSL_CTX_set_alpn_select_cb()</b> is guaranteed to have a non-NULL return value. Other callbacks may be added to this list over time.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_current_cipher()</b> returns the cipher actually used, or NULL if no session has been established.</p>
<p><b>SSL_get_pending_cipher()</b> returns the cipher to be used at the next change of cipher suite, or NULL if no such cipher is known.</p> <h2>NOTES</h2>
<p>SSL_get_cipher, SSL_get_cipher_bits, SSL_get_cipher_version, and SSL_get_cipher_name are implemented as macros.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CIPHER_get_name</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
