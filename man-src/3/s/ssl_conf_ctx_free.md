---
title: "SSL_CONF_CTX_free(3)"
name: "ssl_conf_ctx_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_conf_ctx_free/"
description: "SSL_CONF_CTX_new, SSL_CONF_CTX_free – SSL configuration allocation functions"
---

<p>SSL_CONF_CTX_new, SSL_CONF_CTX_free – SSL configuration allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL_CONF_CTX *SSL_CONF_CTX_new(void);
 void SSL_CONF_CTX_free(SSL_CONF_CTX *cctx);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>SSL_CONF_CTX_new()</b> allocates and initialises an <b>SSL_CONF_CTX</b> structure for use with the SSL_CONF functions.</p>
<p>The function <b>SSL_CONF_CTX_free()</b> frees up the context <b>cctx</b>. If <b>cctx</b> is NULL nothing is done.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CONF_CTX_new()</b> returns either the newly allocated <b>SSL_CONF_CTX</b> structure or <b>NULL</b> if an error occurs.</p>
<p><b>SSL_CONF_CTX_free()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CONF_CTX_set_flags</b>(3), <b>SSL_CONF_CTX_set_ssl_ctx</b>(3), <b>SSL_CONF_CTX_set1_prefix</b>(3), <b>SSL_CONF_cmd</b>(3), <b>SSL_CONF_cmd_argv</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
