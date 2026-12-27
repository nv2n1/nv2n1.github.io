---
title: "SSL_CTX_remove_session(3)"
name: "ssl_ctx_remove_session"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_remove_session/"
description: "SSL_CTX_add_session, SSL_CTX_remove_session – manipulate session cache"
---

<p>SSL_CTX_add_session, SSL_CTX_remove_session – manipulate session cache</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_add_session(SSL_CTX *ctx, SSL_SESSION *c);
 int SSL_CTX_remove_session(SSL_CTX *ctx, SSL_SESSION *c);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_add_session()</b> adds the session <b>c</b> to the context <b>ctx</b>. The reference count for session <b>c</b> is incremented by 1. If a session with the same session id already exists, the old session is removed by calling <b>SSL_SESSION_free</b>(3).</p>
<p><b>SSL_CTX_remove_session()</b> removes the session <b>c</b> from the context <b>ctx</b> and marks it as non-resumable. <b>SSL_SESSION_free</b>(3) is called once for <b>c</b>.</p> <h2>NOTES</h2>
<p>When adding a new session to the internal session cache, it is examined whether a session with the same session id already exists. In this case it is assumed that both sessions are identical. If the same session is stored in a different SSL_SESSION object, The old session is removed and replaced by the new session. If the session is actually identical (the SSL_SESSION object is identical), <b>SSL_CTX_add_session()</b> is a no-op, and the return value is 0.</p>
<p>If a server SSL_CTX is configured with the SSL_SESS_CACHE_NO_INTERNAL_STORE flag then the internal cache will not be populated automatically by new sessions negotiated by the SSL/TLS implementation, even though the internal cache will be searched automatically for session-resume requests (the latter can be suppressed by SSL_SESS_CACHE_NO_INTERNAL_LOOKUP). So the application can use <b>SSL_CTX_add_session()</b> directly to have full control over the sessions that can be resumed if desired.</p> <h2>RETURN VALUES</h2>
<p>The following values are returned by all functions:</p>
<dl> 
<dt>0</dt> 
<dd>The operation failed. In case of the add operation, it was tried to add the same (identical) session twice. In case of the remove operation, the session was not found in the cache.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_SESSION_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
