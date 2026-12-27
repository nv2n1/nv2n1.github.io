---
title: "SSL_CONF_CTX_set_ssl_ctx(3)"
name: "ssl_conf_ctx_set_ssl_ctx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_conf_ctx_set_ssl_ctx/"
description: "SSL_CONF_CTX_finish, SSL_CONF_CTX_set_ssl_ctx, SSL_CONF_CTX_set_ssl – set context to configure"
---

<p>SSL_CONF_CTX_finish, SSL_CONF_CTX_set_ssl_ctx, SSL_CONF_CTX_set_ssl – set context to configure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CONF_CTX_set_ssl_ctx(SSL_CONF_CTX *cctx, SSL_CTX *ctx);
 void SSL_CONF_CTX_set_ssl(SSL_CONF_CTX *cctx, SSL *ssl);
 int SSL_CONF_CTX_finish(SSL_CONF_CTX *cctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CONF_CTX_set_ssl_ctx()</b> sets the context associated with <b>cctx</b> to the <b>SSL_CTX</b> structure <b>ctx</b>. Any previous <b>SSL</b> or <b>SSL_CTX</b> associated with <b>cctx</b> is cleared. Subsequent calls to <b>SSL_CONF_cmd()</b> will be sent to <b>ctx</b>.</p>
<p><b>SSL_CONF_CTX_set_ssl()</b> sets the context associated with <b>cctx</b> to the <b>SSL</b> structure <b>ssl</b>. Any previous <b>SSL</b> or <b>SSL_CTX</b> associated with <b>cctx</b> is cleared. Subsequent calls to <b>SSL_CONF_cmd()</b> will be sent to <b>ssl</b>.</p>
<p>The function <b>SSL_CONF_CTX_finish()</b> must be called after all configuration operations have been completed. It is used to finalise any operations or to process defaults.</p> <h2>NOTES</h2>
<p>The context need not be set or it can be set to <b>NULL</b> in which case only syntax checking of commands is performed, where possible.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CONF_CTX_set_ssl_ctx()</b> and <b>SSL_CTX_set_ssl()</b> do not return a value.</p>
<p><b>SSL_CONF_CTX_finish()</b> returns 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CONF_CTX_new</b>(3), <b>SSL_CONF_CTX_set_flags</b>(3), <b>SSL_CONF_CTX_set1_prefix</b>(3), <b>SSL_CONF_cmd</b>(3), <b>SSL_CONF_cmd_argv</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
