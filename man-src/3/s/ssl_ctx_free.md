---
title: "SSL_CTX_free(3)"
name: "ssl_ctx_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_free/"
description: "SSL_CTX_free – free an allocated SSL_CTX object"
---

<p>SSL_CTX_free – free an allocated SSL_CTX object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_free(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_free()</b> decrements the reference count of <b>ctx</b>, and removes the SSL_CTX object pointed to by <b>ctx</b> and frees up the allocated memory if the reference count has reached 0.</p>
<p>It also calls the <b>free()</b>ing procedures for indirectly affected items, if applicable: the session cache, the list of ciphers, the list of Client CAs, the certificates and keys.</p>
<p>If <b>ctx</b> is NULL nothing is done.</p> <h2>WARNINGS</h2>
<p>If a session-remove callback is set (<b>SSL_CTX_sess_set_remove_cb()</b>), this callback will be called for each session being freed from <b>ctx</b>'s session cache. This implies, that all corresponding sessions from an external session cache are removed as well. If this is not desired, the user should explicitly unset the callback by calling SSL_CTX_sess_set_remove_cb(<b>ctx</b>, NULL) prior to calling <b>SSL_CTX_free()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_free()</b> does not provide diagnostic information.</p> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_new</b>(3), <b>ssl</b>(7), <b>SSL_CTX_sess_set_get_cb</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
