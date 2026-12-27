---
title: "SSL_CTX_set_session_cache_mode(3)"
name: "ssl_ctx_set_session_cache_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_session_cache_mode/"
description: "SSL_CTX_set_session_cache_mode, SSL_CTX_get_session_cache_mode – enable/disable session caching"
---

<p>SSL_CTX_set_session_cache_mode, SSL_CTX_get_session_cache_mode – enable/disable session caching</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_set_session_cache_mode(SSL_CTX *ctx, long mode);
 long SSL_CTX_get_session_cache_mode(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_session_cache_mode()</b> enables/disables session caching by setting the operational mode for <b>ctx</b> to &lt;mode&gt;.</p>
<p><b>SSL_CTX_get_session_cache_mode()</b> returns the currently used cache mode.</p> <h2>NOTES</h2>
<p>The OpenSSL library can store/retrieve SSL/TLS sessions for later reuse. The sessions can be held in memory for each <b>ctx</b>, if more than one SSL_CTX object is being maintained, the sessions are unique for each SSL_CTX object.</p>
<p>In order to reuse a session, a client must send the session's id to the server. It can only send exactly one id. The server then either agrees to reuse the session or it starts a full handshake (to create a new session).</p>
<p>A server will look up the session in its internal session storage. If the session is not found in internal storage or lookups for the internal storage have been deactivated (SSL_SESS_CACHE_NO_INTERNAL_LOOKUP), the server will try the external storage if available.</p>
<p>Since a client may try to reuse a session intended for use in a different context, the session id context must be set by the server (see <b>SSL_CTX_set_session_id_context</b>(3)).</p>
<p>The following session cache modes and modifiers are available:</p>
<dl> 
<dt>SSL_SESS_CACHE_OFF</dt> 
<dd>No session caching for client or server takes place.</dd> 
<dt>SSL_SESS_CACHE_CLIENT</dt> 
<dd>Client sessions are added to the session cache. As there is no reliable way for the OpenSSL library to know whether a session should be reused or which session to choose (due to the abstract BIO layer the SSL engine does not have details about the connection), the application must select the session to be reused by using the <b>SSL_set_session</b>(3) function. This option is not activated by default.</dd> 
<dt>SSL_SESS_CACHE_SERVER</dt> 
<dd>Server sessions are added to the session cache. When a client proposes a session to be reused, the server looks for the corresponding session in (first) the internal session cache (unless SSL_SESS_CACHE_NO_INTERNAL_LOOKUP is set), then (second) in the external cache if available. If the session is found, the server will try to reuse the session. This is the default.</dd> 
<dt>SSL_SESS_CACHE_BOTH</dt> 
<dd>Enable both SSL_SESS_CACHE_CLIENT and SSL_SESS_CACHE_SERVER at the same time.</dd> 
<dt>SSL_SESS_CACHE_NO_AUTO_CLEAR</dt> 
<dd>Normally the session cache is checked for expired sessions every 255 connections using the <b>SSL_CTX_flush_sessions</b>(3) function. Since this may lead to a delay which cannot be controlled, the automatic flushing may be disabled and <b>SSL_CTX_flush_sessions</b>(3) can be called explicitly by the application.</dd> 
<dt>SSL_SESS_CACHE_NO_INTERNAL_LOOKUP</dt> 
<dd>By setting this flag, session-resume operations in an SSL/TLS server will not automatically look up sessions in the internal cache, even if sessions are automatically stored there. If external session caching callbacks are in use, this flag guarantees that all lookups are directed to the external cache. As automatic lookup only applies for SSL/TLS servers, the flag has no effect on clients.</dd> 
<dt>SSL_SESS_CACHE_NO_INTERNAL_STORE</dt> 
<dd>Depending on the presence of SSL_SESS_CACHE_CLIENT and/or SSL_SESS_CACHE_SERVER, sessions negotiated in an SSL/TLS handshake may be cached for possible reuse. Normally a new session is added to the internal cache as well as any external session caching (callback) that is configured for the SSL_CTX. This flag will prevent sessions being stored in the internal cache (though the application can add them manually using <b>SSL_CTX_add_session</b>(3)). Note: in any SSL/TLS servers where external caching is configured, any successful session lookups in the external cache (i.e. for session-resume requests) would normally be copied into the local cache before processing continues - this flag prevents these additions to the internal cache as well.</dd> 
<dt>SSL_SESS_CACHE_NO_INTERNAL</dt> 
<dd>Enable both SSL_SESS_CACHE_NO_INTERNAL_LOOKUP and SSL_SESS_CACHE_NO_INTERNAL_STORE at the same time.</dd> 
<dt>SSL_SESS_CACHE_UPDATE_TIME</dt> 
<dd>Updates the timestamp of the session when it is used, increasing the lifespan of the session. The session timeout applies to last use, rather then creation time.</dd>
</dl>
<p>The default mode is SSL_SESS_CACHE_SERVER.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_session_cache_mode()</b> returns the previously set cache mode.</p>
<p><b>SSL_CTX_get_session_cache_mode()</b> returns the currently set cache mode.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_set_session</b>(3), <b>SSL_session_reused</b>(3), <b>SSL_CTX_add_session</b>(3), <b>SSL_CTX_sess_number</b>(3), <b>SSL_CTX_sess_set_cache_size</b>(3), <b>SSL_CTX_sess_set_get_cb</b>(3), <b>SSL_CTX_set_session_id_context</b>(3), <b>SSL_CTX_set_timeout</b>(3), <b>SSL_CTX_flush_sessions</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
