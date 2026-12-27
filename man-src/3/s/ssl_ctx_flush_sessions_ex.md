---
title: "SSL_CTX_flush_sessions_ex(3)"
name: "ssl_ctx_flush_sessions_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_flush_sessions_ex/"
description: "SSL_CTX_flush_sessions_ex, SSL_CTX_flush_sessions – remove expired sessions"
---

<p>SSL_CTX_flush_sessions_ex, SSL_CTX_flush_sessions – remove expired sessions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_flush_sessions_ex(SSL_CTX *ctx, time_t tm);</code></pre><p>The following functions have been deprecated since OpenSSL 3.4, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void SSL_CTX_flush_sessions(SSL_CTX *ctx, long tm);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_flush_sessions_ex()</b> causes a run through the session cache of <b>ctx</b> to remove sessions expired at time <b>tm</b>.</p>
<p><b>SSL_CTX_flush_sessions()</b> is an older variant of the function that is not Y2038 safe due to usage of long datatype instead of time_t.</p> <h2>NOTES</h2>
<p>If enabled, the internal session cache will collect all sessions established up to the specified maximum number (see <b>SSL_CTX_sess_set_cache_size()</b>). As sessions will not be reused ones they are expired, they should be removed from the cache to save resources. This can either be done automatically whenever 255 new sessions were established (see <b>SSL_CTX_set_session_cache_mode</b>(3)) or manually by calling <b>SSL_CTX_flush_sessions_ex()</b>.</p>
<p>The parameter <b>tm</b> specifies the time which should be used for the expiration test, in most cases the actual time given by <b>time</b>(0) will be used.</p>
<p><b>SSL_CTX_flush_sessions_ex()</b> will only check sessions stored in the internal cache. When a session is found and removed, the remove_session_cb is however called to synchronize with the external cache (see <b>SSL_CTX_sess_set_get_cb</b>(3)).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_flush_sessions_ex()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_CTX_set_timeout</b>(3), <b>SSL_CTX_sess_set_get_cb</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_flush_sessions_ex()</b> was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
