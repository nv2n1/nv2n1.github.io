---
title: "SSL_CTX_sessions(3)"
name: "ssl_ctx_sessions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_sessions/"
description: "SSL_CTX_sessions – access internal session cache"
---

<p>SSL_CTX_sessions – access internal session cache</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 LHASH_OF(SSL_SESSION) *SSL_CTX_sessions(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_sessions()</b> returns a pointer to the lhash databases containing the internal session cache for <b>ctx</b>.</p> <h2>NOTES</h2>
<p>The sessions in the internal session cache are kept in an <b>LHASH</b>(3) type database. It is possible to directly access this database e.g. for searching. In parallel, the sessions form a linked list which is maintained separately from the <b>LHASH</b>(3) operations, so that the database must not be modified directly but by using the <b>SSL_CTX_add_session</b>(3) family of functions.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_sessions()</b> returns a pointer to the lhash of <b>SSL_SESSION</b>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>LHASH</b>(3), <b>SSL_CTX_add_session</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
