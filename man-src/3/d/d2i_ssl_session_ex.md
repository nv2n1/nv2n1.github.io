---
title: "d2i_SSL_SESSION_ex(3)"
name: "d2i_ssl_session_ex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d2i_ssl_session_ex/"
description: "d2i_SSL_SESSION, d2i_SSL_SESSION_ex, i2d_SSL_SESSION – convert SSL_SESSION object from/to ASN1 representation"
---

<p>d2i_SSL_SESSION, d2i_SSL_SESSION_ex, i2d_SSL_SESSION – convert SSL_SESSION object from/to ASN1 representation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL_SESSION *d2i_SSL_SESSION(SSL_SESSION **a, const unsigned char **pp,
                              long length);
 SSL_SESSION *d2i_SSL_SESSION_ex(SSL_SESSION **a, const unsigned char **pp,
                                 long length, OSSL_LIB_CTX *libctx,
                                 const char *propq);
 int i2d_SSL_SESSION(SSL_SESSION *in, unsigned char **pp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions decode and encode an SSL_SESSION object. For encoding details see <b>d2i_X509</b>(3).</p>
<p>SSL_SESSION objects keep internal link information about the session cache list, when being inserted into one SSL_CTX object's session cache. One SSL_SESSION object, regardless of its reference count, must therefore only be used with one SSL_CTX object (and the SSL objects created from this SSL_CTX object).</p> <h2>RETURN VALUES</h2>
<p><b>d2i_SSL_SESSION()</b> and <b>d2i_SSL_SESSION_ex()</b> return a pointer to the newly allocated SSL_SESSION object. In case of failure the NULL-pointer is returned and the error message can be retrieved from the error stack.</p>
<p><b>i2d_SSL_SESSION()</b> returns the size of the ASN1 representation in bytes. When the session is not valid, <b>0</b> is returned and no operation is performed.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_SESSION_free</b>(3), <b>SSL_CTX_sess_set_get_cb</b>(3), <b>d2i_X509</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>d2i_SSL_SESSION_ex()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
