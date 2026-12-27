---
title: "SSL_set_session(3)"
name: "ssl_set_session"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_session/"
description: "SSL_set_session – set a TLS/SSL session to be used during TLS/SSL connect"
---

<p>SSL_set_session – set a TLS/SSL session to be used during TLS/SSL connect</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set_session(SSL *ssl, SSL_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_session()</b> sets <b>session</b> to be used when the TLS/SSL connection is to be established. <b>SSL_set_session()</b> is only useful for TLS/SSL clients. When the session is set, the reference count of <b>session</b> is incremented by 1. If the session is not reused, the reference count is decremented again during <b>SSL_connect()</b>. Whether the session was reused can be queried with the <b>SSL_session_reused</b>(3) call.</p>
<p>If there is already a session set inside <b>ssl</b> (because it was set with <b>SSL_set_session()</b> before or because the same <b>ssl</b> was already used for a connection), <b>SSL_SESSION_free()</b> will be called for that session. This is also the case when <b>session</b> is a NULL pointer. If that old session is still <b>open</b>, it is considered bad and will be removed from the session cache (if used). A session is considered open, if <b>SSL_shutdown</b>(3) was not called for the connection (or at least <b>SSL_set_shutdown</b>(3) was used to set the SSL_SENT_SHUTDOWN state).</p> <h2>NOTES</h2>
<p>SSL_SESSION objects keep internal link information about the session cache list, when being inserted into one SSL_CTX object's session cache. One SSL_SESSION object, regardless of its reference count, must therefore only be used with one SSL_CTX object (and the SSL objects created from this SSL_CTX object).</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>The operation failed; check the error stack to find out the reason.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_SESSION_free</b>(3), <b>SSL_get_session</b>(3), <b>SSL_session_reused</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
