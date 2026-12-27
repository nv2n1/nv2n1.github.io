---
title: "SSL_CTX_sess_set_cache_size(3)"
name: "ssl_ctx_sess_set_cache_size"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_sess_set_cache_size/"
description: "SSL_CTX_sess_set_cache_size, SSL_CTX_sess_get_cache_size – manipulate session cache size"
---

<p>SSL_CTX_sess_set_cache_size, SSL_CTX_sess_get_cache_size – manipulate session cache size</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_sess_set_cache_size(SSL_CTX *ctx, long t);
 long SSL_CTX_sess_get_cache_size(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_sess_set_cache_size()</b> sets the size of the internal session cache of context <b>ctx</b> to <b>t</b>. This value is a hint and not an absolute; see the notes below.</p>
<p><b>SSL_CTX_sess_get_cache_size()</b> returns the currently valid session cache size.</p> <h2>NOTES</h2>
<p>The internal session cache size is SSL_SESSION_CACHE_MAX_SIZE_DEFAULT, currently 1024*20, so that up to 20000 sessions can be held. This size can be modified using the <b>SSL_CTX_sess_set_cache_size()</b> call. A special case is the size 0, which is used for unlimited size.</p>
<p>If adding the session makes the cache exceed its size, then unused sessions are dropped from the end of the cache. Cache space may also be reclaimed by calling <b>SSL_CTX_flush_sessions</b>(3) to remove expired sessions.</p>
<p>If the size of the session cache is reduced and more sessions are already in the session cache, old session will be removed at the next time a session shall be added. This removal is not synchronized with the expiration of sessions.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_sess_set_cache_size()</b> returns the previously valid size.</p>
<p><b>SSL_CTX_sess_get_cache_size()</b> returns the currently valid size.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_CTX_sess_number</b>(3), <b>SSL_CTX_flush_sessions</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
