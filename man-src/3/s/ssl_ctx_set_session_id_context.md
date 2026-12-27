---
title: "SSL_CTX_set_session_id_context(3)"
name: "ssl_ctx_set_session_id_context"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_session_id_context/"
description: "SSL_CTX_set_session_id_context, SSL_set_session_id_context – set context within which session can be reused (server side only)"
---

<p>SSL_CTX_set_session_id_context, SSL_set_session_id_context – set context within which session can be reused (server side only)</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set_session_id_context(SSL_CTX *ctx, const unsigned char *sid_ctx,
                                    unsigned int sid_ctx_len);
 int SSL_set_session_id_context(SSL *ssl, const unsigned char *sid_ctx,
                                unsigned int sid_ctx_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_session_id_context()</b> sets the context <b>sid_ctx</b> of length <b>sid_ctx_len</b> within which a session can be reused for the <b>ctx</b> object.</p>
<p><b>SSL_set_session_id_context()</b> sets the context <b>sid_ctx</b> of length <b>sid_ctx_len</b> within which a session can be reused for the <b>ssl</b> object.</p> <h2>NOTES</h2>
<p>Sessions are generated within a certain context. When exporting/importing sessions with <b>i2d_SSL_SESSION</b>/<b>d2i_SSL_SESSION</b> it would be possible, to re-import a session generated from another context (e.g. another application), which might lead to malfunctions. Therefore, each application must set its own session id context <b>sid_ctx</b> which is used to distinguish the contexts and is stored in exported sessions. The <b>sid_ctx</b> can be any kind of binary data with a given length, it is therefore possible to use e.g. the name of the application and/or the hostname and/or service name ...</p>
<p>The session id context becomes part of the session. The session id context is set by the SSL/TLS server. The <b>SSL_CTX_set_session_id_context()</b> and <b>SSL_set_session_id_context()</b> functions are therefore only useful on the server side.</p>
<p>The maximum length of the <b>sid_ctx</b> is limited to <b>SSL_MAX_SID_CTX_LENGTH</b>.</p> <h2>WARNINGS</h2>
<p>If the session id context is not set on an SSL/TLS server and client certificates are used, stored sessions will not be reused but a fatal error will be flagged and the handshake will fail.</p>
<p>If a client attempts to resume a session and the server detects that the session id context associated with the session is different to the current session id context then the resumption will fail. The handshake will continue normally but no resumption will occur.</p>
<p>It is vital that the session id context is set before any session resumption occurs. Sessions get created early in the handshake. If the session id context is not set by the time the session gets created then the session will be associated with an empty session id context. The already created session will not get updated if the session id context is later set. In particular the callback set via the <b>SSL_CTX_set_tlsext_servername_callback</b>(3) function will be invoked after the session gets created, so if the session id context is set in the callback then this will be too late for the current handshake and the session id context setting will be ignored with respect to resumption. Typically the session id context should be set before the TLS handshake starts, but it may occur as late as in the callback set via the <b>SSL_CTX_set_client_hello_cb</b>(3) function.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_session_id_context()</b> and <b>SSL_set_session_id_context()</b> return the following values:</p>
<dl> 
<dt>0</dt> 
<dd>The length <b>sid_ctx_len</b> of the session id context <b>sid_ctx</b> exceeded the maximum allowed length of <b>SSL_MAX_SID_CTX_LENGTH</b>. The error is logged to the error stack.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
