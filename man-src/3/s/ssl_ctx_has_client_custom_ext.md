---
title: "SSL_CTX_has_client_custom_ext(3)"
name: "ssl_ctx_has_client_custom_ext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_has_client_custom_ext/"
description: "SSL_CTX_has_client_custom_ext – check whether a handler exists for a particular client extension type"
---

<p>SSL_CTX_has_client_custom_ext – check whether a handler exists for a particular client extension type</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_has_client_custom_ext(const SSL_CTX *ctx, unsigned int ext_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_has_client_custom_ext()</b> checks whether a handler has been set for a client extension of type <b>ext_type</b> using <b>SSL_CTX_add_client_custom_ext()</b>.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 if a handler has been set, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_add_client_custom_ext</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
