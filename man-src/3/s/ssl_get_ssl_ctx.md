---
title: "SSL_get_SSL_CTX(3)"
name: "ssl_get_ssl_ctx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_ssl_ctx/"
description: "SSL_get_SSL_CTX – get the SSL_CTX from which an SSL is created"
---

<p>SSL_get_SSL_CTX – get the SSL_CTX from which an SSL is created</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL_CTX *SSL_get_SSL_CTX(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_SSL_CTX()</b> returns a pointer to the SSL_CTX object, from which <b>ssl</b> was created with <b>SSL_new</b>(3).</p> <h2>RETURN VALUES</h2>
<p>The pointer to the SSL_CTX object is returned. This is an internal pointer and the reference count is not incremented. The returned pointer should not be freed. If the caller needs to retain the SSL_CTX for longer than the SSL object, it should call <b>SSL_CTX_up_ref</b>(3) to increment the reference count.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
