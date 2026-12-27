---
title: "SSL_CTX_set_stateless_cookie_generate_cb(3)"
name: "ssl_ctx_set_stateless_cookie_generate_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_stateless_cookie_generate_cb/"
description: "SSL_CTX_set_stateless_cookie_generate_cb, SSL_CTX_set_stateless_cookie_verify_cb, SSL_CTX_set_cookie_generate_cb, SSL_CTX_set_cookie_verify_cb – Callback functions for stateless TLS1.3 cookies"
---

<p>SSL_CTX_set_stateless_cookie_generate_cb, SSL_CTX_set_stateless_cookie_verify_cb, SSL_CTX_set_cookie_generate_cb, SSL_CTX_set_cookie_verify_cb – Callback functions for stateless TLS1.3 cookies</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_stateless_cookie_generate_cb(
     SSL_CTX *ctx,
     int (*gen_stateless_cookie_cb) (SSL *ssl,
                                     unsigned char *cookie,
                                     size_t *cookie_len));
 void SSL_CTX_set_stateless_cookie_verify_cb(
     SSL_CTX *ctx,
     int (*verify_stateless_cookie_cb) (SSL *ssl,
                                        const unsigned char *cookie,
                                        size_t cookie_len));
 void SSL_CTX_set_cookie_generate_cb(SSL_CTX *ctx,
                                     int (*app_gen_cookie_cb) (SSL *ssl,
                                                               unsigned char
                                                               *cookie,
                                                               unsigned int
                                                               *cookie_len));
 void SSL_CTX_set_cookie_verify_cb(SSL_CTX *ctx,
                                   int (*app_verify_cookie_cb) (SSL *ssl,
                                                                const unsigned
                                                                char *cookie,
                                                                unsigned int
                                                                cookie_len));</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_stateless_cookie_generate_cb()</b> sets the callback used by <b>SSL_stateless</b>(3) to generate the application-controlled portion of the cookie provided to clients in the HelloRetryRequest transmitted as a response to a ClientHello with a missing or invalid cookie. <b>gen_stateless_cookie_cb()</b> must write at most SSL_COOKIE_LENGTH bytes into <b>cookie</b>, and must write the number of bytes written to <b>cookie_len</b>. If a cookie cannot be generated, a zero return value can be used to abort the handshake.</p>
<p><b>SSL_CTX_set_stateless_cookie_verify_cb()</b> sets the callback used by <b>SSL_stateless</b>(3) to determine whether the application-controlled portion of a ClientHello cookie is valid. The cookie data is pointed to by <b>cookie</b> and is of length <b>cookie_len</b>. A nonzero return value from <b>verify_stateless_cookie_cb()</b> communicates that the cookie is valid. The integrity of the entire cookie, including the application-controlled portion, is automatically verified by HMAC before <b>verify_stateless_cookie_cb()</b> is called.</p>
<p><b>SSL_CTX_set_cookie_generate_cb()</b> sets the callback used by <b>DTLSv1_listen</b>(3) to generate the cookie provided to clients in the HelloVerifyRequest transmitted as a response to a ClientHello with a missing or invalid cookie. <b>app_gen_cookie_cb()</b> must write at most DTLS1_COOKIE_LENGTH bytes into <b>cookie</b>, and must write the number of bytes written to <b>cookie_len</b>. If a cookie cannot be generated, a zero return value can be used to abort the handshake.</p>
<p><b>SSL_CTX_set_cookie_verify_cb()</b> sets the callback used by <b>DTLSv1_listen</b>(3) to determine whether the cookie in a ClientHello is valid. The cookie data is pointed to by <b>cookie</b> and is of length <b>cookie_len</b>. A nonzero return value from <b>app_verify_cookie_cb()</b> communicates that the cookie is valid. The integrity of the cookie is not verified by OpenSSL. This is an application responsibility.</p> <h2>RETURN VALUES</h2>
<p>Neither function returns a value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_stateless</b>(3), <b>DTLSv1_listen</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_set_stateless_cookie_generate_cb()</b> and <b>SSL_CTX_set_stateless_cookie_verify_cb()</b> were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
