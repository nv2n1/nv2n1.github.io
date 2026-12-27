---
title: "SSL_clear(3)"
name: "ssl_clear"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_clear/"
description: "SSL_clear – reset SSL object to allow another connection"
---

<p>SSL_clear – reset SSL object to allow another connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_clear(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>Reset <b>ssl</b> to allow another connection. All settings (method, ciphers, BIOs) are kept.</p> <h2>NOTES</h2>
<p>SSL_clear is used to prepare an SSL object for a new connection. While all settings are kept, a side effect is the handling of the current SSL session. If a session is still <b>open</b>, it is considered bad and will be removed from the session cache, as required by RFC2246. A session is considered open, if <b>SSL_shutdown</b>(3) was not called for the connection or at least <b>SSL_set_shutdown</b>(3) was used to set the SSL_SENT_SHUTDOWN state.</p>
<p>If a session was closed cleanly, the session object will be kept and all settings corresponding. This explicitly means, that e.g. the special method used during the session will be kept for the next handshake. So if the session was a TLSv1 session, an SSL client object will use a TLSv1 client method for the next handshake and an SSL server object will use a TLSv1 server method, even if TLS_*_methods were chosen on startup. This will might lead to connection failures (see <b>SSL_new</b>(3)) for a description of the method's properties.</p>
<p>This function is not supported on QUIC SSL objects and returns failure if called on such an object.</p> <h2>WARNINGS</h2>
<p><b>SSL_clear()</b> resets the SSL object to allow for another connection. The reset operation however keeps several settings of the last sessions (some of these settings were made automatically during the last handshake). It only makes sense for a new connection with the exact same peer that shares these settings, and may fail if that peer changes its settings between connections. Use the sequence <b>SSL_get_session</b>(3); <b>SSL_new</b>(3); <b>SSL_set_session</b>(3); <b>SSL_free</b>(3) instead to avoid such failures (or simply <b>SSL_free</b>(3); <b>SSL_new</b>(3) if session reuse is not desired).</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>The <b>SSL_clear()</b> operation could not be performed. Check the error stack to find out the reason.</dd> 
<dt>1</dt> 
<dd>The <b>SSL_clear()</b> operation was successful.</dd>
</dl>
<p><b>SSL_new</b>(3), <b>SSL_free</b>(3), <b>SSL_shutdown</b>(3), <b>SSL_set_shutdown</b>(3), <b>SSL_CTX_set_options</b>(3), <b>ssl</b>(7), <b>SSL_CTX_set_client_cert_cb</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
