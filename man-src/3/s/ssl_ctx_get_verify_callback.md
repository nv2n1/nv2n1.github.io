---
title: "SSL_CTX_get_verify_callback(3)"
name: "ssl_ctx_get_verify_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_verify_callback/"
description: "SSL_CTX_get_verify_mode, SSL_get_verify_mode, SSL_CTX_get_verify_depth, SSL_get_verify_depth, SSL_get_verify_callback, SSL_CTX_get_verify_callback – get currently set verification parameters"
---

<p>SSL_CTX_get_verify_mode, SSL_get_verify_mode, SSL_CTX_get_verify_depth, SSL_get_verify_depth, SSL_get_verify_callback, SSL_CTX_get_verify_callback – get currently set verification parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_get_verify_mode(const SSL_CTX *ctx);
 int SSL_get_verify_mode(const SSL *ssl);
 int SSL_CTX_get_verify_depth(const SSL_CTX *ctx);
 int SSL_get_verify_depth(const SSL *ssl);
 int (*SSL_CTX_get_verify_callback(const SSL_CTX *ctx))(int, X509_STORE_CTX *);
 int (*SSL_get_verify_callback(const SSL *ssl))(int, X509_STORE_CTX *);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_get_verify_mode()</b> returns the verification mode currently set in <b>ctx</b>.</p>
<p><b>SSL_get_verify_mode()</b> returns the verification mode currently set in <b>ssl</b>.</p>
<p><b>SSL_CTX_get_verify_depth()</b> returns the verification depth limit currently set in <b>ctx</b>. If no limit has been explicitly set, -1 is returned and the default value will be used.</p>
<p><b>SSL_get_verify_depth()</b> returns the verification depth limit currently set in <b>ssl</b>. If no limit has been explicitly set, -1 is returned and the default value will be used.</p>
<p><b>SSL_CTX_get_verify_callback()</b> returns a function pointer to the verification callback currently set in <b>ctx</b>. If no callback was explicitly set, the NULL pointer is returned and the default callback will be used.</p>
<p><b>SSL_get_verify_callback()</b> returns a function pointer to the verification callback currently set in <b>ssl</b>. If no callback was explicitly set, the NULL pointer is returned and the default callback will be used.</p> <h2>RETURN VALUES</h2>
<p>See DESCRIPTION</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_verify</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
