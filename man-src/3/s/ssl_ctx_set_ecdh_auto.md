---
title: "SSL_CTX_set_ecdh_auto(3)"
name: "ssl_ctx_set_ecdh_auto"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_ecdh_auto/"
description: "SSL_CTX_set_tmp_ecdh, SSL_set_tmp_ecdh, SSL_CTX_set_ecdh_auto, SSL_set_ecdh_auto – handle ECDH keys for ephemeral key exchange"
---

<p>SSL_CTX_set_tmp_ecdh, SSL_set_tmp_ecdh, SSL_CTX_set_ecdh_auto, SSL_set_ecdh_auto – handle ECDH keys for ephemeral key exchange</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_set_tmp_ecdh(SSL_CTX *ctx, const EC_KEY *ecdh);
 long SSL_set_tmp_ecdh(SSL *ssl, const EC_KEY *ecdh);
 long SSL_CTX_set_ecdh_auto(SSL_CTX *ctx, int state);
 long SSL_set_ecdh_auto(SSL *ssl, int state);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_tmp_ecdh()</b> sets ECDH parameters to be used to be <b>ecdh</b>. The key is inherited by all <b>ssl</b> objects created from <b>ctx</b>. This macro is deprecated in favor of <b>SSL_CTX_set1_groups</b>(3).</p>
<p><b>SSL_set_tmp_ecdh()</b> sets the parameters only for <b>ssl</b>. This macro is deprecated in favor of <b>SSL_set1_groups</b>(3).</p>
<p><b>SSL_CTX_set_ecdh_auto()</b> and <b>SSL_set_ecdh_auto()</b> are deprecated and have no effect.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_tmp_ecdh()</b> and <b>SSL_set_tmp_ecdh()</b> return 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set1_curves</b>(3), <b>SSL_CTX_set_cipher_list</b>(3), <b>SSL_CTX_set_options</b>(3), <b>SSL_CTX_set_tmp_dh_callback</b>(3), <b>openssl-ciphers</b>(1), <b>openssl-ecparam</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
