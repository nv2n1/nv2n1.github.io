---
title: "SSL_CTX_sess_get_remove_cb(3)"
name: "ssl_ctx_sess_get_remove_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_sess_get_remove_cb/"
description: "SSL_CTX_sess_set_new_cb, SSL_CTX_sess_set_remove_cb, SSL_CTX_sess_set_get_cb, SSL_CTX_sess_get_new_cb, SSL_CTX_sess_get_remove_cb, SSL_CTX_sess_get_get_cb – provide callback functions for server side external session caching"
---

<p>SSL_CTX_sess_set_new_cb, SSL_CTX_sess_set_remove_cb, SSL_CTX_sess_set_get_cb, SSL_CTX_sess_get_new_cb, SSL_CTX_sess_get_remove_cb, SSL_CTX_sess_get_get_cb – provide callback functions for server side external session caching</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_sess_set_new_cb(SSL_CTX *ctx,
                              int (*new_session_cb)(SSL *, SSL_SESSION *));
 void SSL_CTX_sess_set_remove_cb(SSL_CTX *ctx,
                                 void (*remove_session_cb)(SSL_CTX *ctx,
                                                           SSL_SESSION *));
 void SSL_CTX_sess_set_get_cb(SSL_CTX *ctx,
                              SSL_SESSION (*get_session_cb)(SSL *,
                                                            const unsigned char *,
                                                            int, int *));
 int (*SSL_CTX_sess_get_new_cb(SSL_CTX *ctx))(struct ssl_st *ssl,
                                              SSL_SESSION *sess);
 void (*SSL_CTX_sess_get_remove_cb(SSL_CTX *ctx))(struct ssl_ctx_st *ctx,
                                                  SSL_SESSION *sess);
 SSL_SESSION *(*SSL_CTX_sess_get_get_cb(SSL_CTX *ctx))(struct ssl_st *ssl,
                                                       const unsigned char *data,
                                                       int len, int *copy);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_sess_set_new_cb()</b> sets the callback function that is called whenever a new session was negotiated.</p>
<p><b>SSL_CTX_sess_set_remove_cb()</b> sets the callback function that is called whenever a session is removed by the SSL engine. For example, this can occur because a session is considered faulty or has become obsolete because of exceeding the timeout value.</p>
<p><b>SSL_CTX_sess_set_get_cb()</b> sets the callback function that is called whenever a TLS client proposed to resume a session but the session could not be found in the internal session cache (see <b>SSL_CTX_set_session_cache_mode</b>(3)). (TLS server only.)</p>
<p><b>SSL_CTX_sess_get_new_cb()</b>, <b>SSL_CTX_sess_get_remove_cb()</b>, and <b>SSL_CTX_sess_get_get_cb()</b> retrieve the function pointers set by the corresponding set callback functions. If a callback function has not been set, the NULL pointer is returned.</p> <h2>NOTES</h2>
<p>In order to allow external session caching, synchronization with the internal session cache is realized via callback functions. Inside these callback functions, session can be saved to disk or put into a database using the <b>d2i_SSL_SESSION</b>(3) interface.</p>
<p>The <b>new_session_cb()</b> is called whenever a new session has been negotiated and session caching is enabled (see <b>SSL_CTX_set_session_cache_mode</b>(3)). The <b>new_session_cb()</b> is passed the <b>ssl</b> connection and the nascent ssl session <b>sess</b>. Since sessions are reference-counted objects, the reference count on the session is incremented before the callback, on behalf of the application. If the callback returns <b>0</b>, the session will be immediately removed from the internal cache and the reference count released. If the callback returns <b>1</b>, the application retains the reference (for an entry in the application-maintained &quot;external session cache&quot;), and is responsible for calling <b>SSL_SESSION_free()</b> when the session reference is no longer in use.</p>
<p>Note that in TLSv1.3, sessions are established after the main handshake has completed. The server decides when to send the client the session information and this may occur some time after the end of the handshake (or not at all). This means that applications should expect the <b>new_session_cb()</b> function to be invoked during the handshake (for &lt;= TLSv1.2) or after the handshake (for TLSv1.3). It is also possible in TLSv1.3 for multiple sessions to be established with a single connection. In these case the <b>new_session_cb()</b> function will be invoked multiple times.</p>
<p>In TLSv1.3 it is recommended that each SSL_SESSION object is only used for resumption once. One way of enforcing that is for applications to call <b>SSL_CTX_remove_session</b>(3) after a session has been used.</p>
<p>The <b>remove_session_cb()</b> is called whenever the SSL engine removes a session from the internal cache. This can happen when the session is removed because it is expired or when a connection was not shutdown cleanly. It also happens for all sessions in the internal session cache when <b>SSL_CTX_free</b>(3) is called. The <b>remove_session_cb()</b> is passed the <b>ctx</b> and the ssl session <b>sess</b>. It does not provide any feedback.</p>
<p>The <b>get_session_cb()</b> is only called on SSL/TLS servers, and is given the session id proposed by the client. The <b>get_session_cb()</b> is always called, even when session caching was disabled. The <b>get_session_cb()</b> is passed the <b>ssl</b> connection and the session id of length <b>length</b> at the memory location <b>data</b>. By setting the parameter <b>copy</b> to <b>1</b>, the callback can require the SSL engine to increment the reference count of the SSL_SESSION object; setting <b>copy</b> to <b>0</b> causes the reference count to remain unchanged. If the <b>get_session_cb()</b> does not write to <b>copy</b>, the reference count is incremented and the session must be explicitly freed with <b>SSL_SESSION_free</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_sess_get_new_cb()</b>, <b>SSL_CTX_sess_get_remove_cb()</b> and <b>SSL_CTX_sess_get_get_cb()</b> return different callback function pointers respectively.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>d2i_SSL_SESSION</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_CTX_flush_sessions</b>(3), <b>SSL_SESSION_free</b>(3), <b>SSL_CTX_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
