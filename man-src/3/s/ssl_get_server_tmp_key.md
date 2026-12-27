---
title: "SSL_get_server_tmp_key(3)"
name: "ssl_get_server_tmp_key"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_server_tmp_key/"
description: "SSL_get_peer_tmp_key, SSL_get_server_tmp_key, SSL_get_tmp_key – get information about temporary keys used during a handshake"
---

<p>SSL_get_peer_tmp_key, SSL_get_server_tmp_key, SSL_get_tmp_key – get information about temporary keys used during a handshake</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_get_peer_tmp_key(SSL *ssl, EVP_PKEY **key);
 long SSL_get_server_tmp_key(SSL *ssl, EVP_PKEY **key);
 long SSL_get_tmp_key(SSL *ssl, EVP_PKEY **key);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_peer_tmp_key()</b> returns the temporary key provided by the peer and used during key exchange. For example, if ECDHE is in use, then this represents the peer's public ECDHE key. On success a pointer to the key is stored in <b>*key</b>. It is the caller's responsibility to free this key after use using <b>EVP_PKEY_free</b>(3).</p>
<p><b>SSL_get_server_tmp_key()</b> is a backwards compatibility alias for <b>SSL_get_peer_tmp_key()</b>. Under that name it worked just on the client side of the connection, its behaviour on the server end is release-dependent.</p>
<p><b>SSL_get_tmp_key()</b> returns the equivalent information for the local end of the connection.</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 on success and 0 otherwise.</p> <h2>NOTES</h2>
<p>This function is implemented as a macro.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>EVP_PKEY_free</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_get_peer_tmp_key()</b>, <b>SSL_get_tmp_key()</b> were added in OpenSSL 1.1.1a.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
