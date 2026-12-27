---
title: "SSL_CTX_set_timeout(3)"
name: "ssl_ctx_set_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_timeout/"
description: "SSL_CTX_set_timeout, SSL_CTX_get_timeout – manipulate timeout values for session caching"
---

<p>SSL_CTX_set_timeout, SSL_CTX_get_timeout – manipulate timeout values for session caching</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_set_timeout(SSL_CTX *ctx, long t);
 long SSL_CTX_get_timeout(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_timeout()</b> sets the timeout for newly created sessions for <b>ctx</b> to <b>t</b>. The timeout value <b>t</b> must be given in seconds.</p>
<p><b>SSL_CTX_get_timeout()</b> returns the currently set timeout value for <b>ctx</b>.</p> <h2>NOTES</h2>
<p>Whenever a new session is created, it is assigned a maximum lifetime. This lifetime is specified by storing the creation time of the session and the timeout value valid at this time. If the actual time is later than creation time plus timeout, the session is not reused.</p>
<p>Due to this realization, all sessions behave according to the timeout value valid at the time of the session negotiation. Changes of the timeout value do not affect already established sessions.</p>
<p>The expiration time of a single session can be modified using the <b>SSL_SESSION_get_time</b>(3) family of functions.</p>
<p>Expired sessions are removed from the internal session cache, whenever <b>SSL_CTX_flush_sessions</b>(3) is called, either directly by the application or automatically (see <b>SSL_CTX_set_session_cache_mode</b>(3))</p>
<p>The default value for session timeout is decided on a per protocol basis, see <b>SSL_get_default_timeout</b>(3). All currently supported protocols have the same default timeout value of 300 seconds.</p>
<p>This timeout value is used as the ticket lifetime hint for stateless session tickets. It is also used as the timeout value within the ticket itself.</p>
<p>For TLSv1.3, RFC8446 limits transmission of this value to 1 week (604800 seconds).</p>
<p>For TLSv1.2, tickets generated during an initial handshake use the value as specified. Tickets generated during a resumed handshake have a value of 0 for the ticket lifetime hint.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_timeout()</b> returns the previously set timeout value.</p>
<p><b>SSL_CTX_get_timeout()</b> returns the currently set timeout value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_SESSION_get_time</b>(3), <b>SSL_CTX_flush_sessions</b>(3), <b>SSL_get_default_timeout</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
