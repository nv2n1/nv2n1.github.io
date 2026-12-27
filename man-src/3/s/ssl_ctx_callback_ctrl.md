---
title: "SSL_CTX_callback_ctrl(3)"
name: "ssl_ctx_callback_ctrl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_callback_ctrl/"
description: "SSL_CTX_ctrl, SSL_CTX_callback_ctrl, SSL_ctrl, SSL_callback_ctrl – internal handling functions for SSL_CTX and SSL objects"
---

<p>SSL_CTX_ctrl, SSL_CTX_callback_ctrl, SSL_ctrl, SSL_callback_ctrl – internal handling functions for SSL_CTX and SSL objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_ctrl(SSL_CTX *ctx, int cmd, long larg, void *parg);
 long SSL_CTX_callback_ctrl(SSL_CTX *, int cmd, void (*fp)());
 long SSL_ctrl(SSL *ssl, int cmd, long larg, void *parg);
 long SSL_callback_ctrl(SSL *, int cmd, void (*fp)());</code></pre><h2>DESCRIPTION</h2>
<p>The SSL_*<b>_ctrl()</b> family of functions is used to manipulate settings of the SSL_CTX and SSL objects. Depending on the command <b>cmd</b> the arguments <b>larg</b>, <b>parg</b>, or <b>fp</b> are evaluated. These functions should never be called directly. All functionalities needed are made available via other functions or macros.</p> <h2>RETURN VALUES</h2>
<p>The return values of the SSL*<b>_ctrl()</b> functions depend on the command supplied via the <b>cmd</b> parameter.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
