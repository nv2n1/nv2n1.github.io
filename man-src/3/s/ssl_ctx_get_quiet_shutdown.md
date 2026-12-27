---
title: "SSL_CTX_get_quiet_shutdown(3)"
name: "ssl_ctx_get_quiet_shutdown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_quiet_shutdown/"
description: "SSL_CTX_set_quiet_shutdown, SSL_CTX_get_quiet_shutdown, SSL_set_quiet_shutdown, SSL_get_quiet_shutdown – manipulate shutdown behaviour"
---

<p>SSL_CTX_set_quiet_shutdown, SSL_CTX_get_quiet_shutdown, SSL_set_quiet_shutdown, SSL_get_quiet_shutdown – manipulate shutdown behaviour</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_quiet_shutdown(SSL_CTX *ctx, int mode);
 int SSL_CTX_get_quiet_shutdown(const SSL_CTX *ctx);
 void SSL_set_quiet_shutdown(SSL *ssl, int mode);
 int SSL_get_quiet_shutdown(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_quiet_shutdown()</b> sets the &quot;quiet shutdown&quot; flag for <b>ctx</b> to be <b>mode</b>. SSL objects created from <b>ctx</b> inherit the <b>mode</b> valid at the time <b>SSL_new</b>(3) is called. <b>mode</b> may be 0 or 1.</p>
<p><b>SSL_CTX_get_quiet_shutdown()</b> returns the &quot;quiet shutdown&quot; setting of <b>ctx</b>.</p>
<p><b>SSL_set_quiet_shutdown()</b> sets the &quot;quiet shutdown&quot; flag for <b>ssl</b> to be <b>mode</b>. The setting stays valid until <b>ssl</b> is removed with <b>SSL_free</b>(3) or <b>SSL_set_quiet_shutdown()</b> is called again. It is not changed when <b>SSL_clear</b>(3) is called. <b>mode</b> may be 0 or 1.</p>
<p><b>SSL_get_quiet_shutdown()</b> returns the &quot;quiet shutdown&quot; setting of <b>ssl</b>.</p>
<p>These functions are not supported for QUIC SSL objects. <b>SSL_set_quiet_shutdown()</b> has no effect if called on a QUIC SSL object.</p> <h2>NOTES</h2>
<p>Normally when an SSL connection is finished, the parties must send out close_notify alert messages using <b>SSL_shutdown</b>(3) for a clean shutdown.</p>
<p>When setting the &quot;quiet shutdown&quot; flag to 1, <b>SSL_shutdown</b>(3) will set the internal flags to SSL_SENT_SHUTDOWN|SSL_RECEIVED_SHUTDOWN. (<b>SSL_shutdown</b>(3) then behaves like <b>SSL_set_shutdown</b>(3) called with SSL_SENT_SHUTDOWN|SSL_RECEIVED_SHUTDOWN.) The session is thus considered to be shutdown, but no close_notify alert is sent to the peer. This behaviour violates the TLS standard.</p>
<p>The default is normal shutdown behaviour as described by the TLS standard.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_quiet_shutdown()</b> and <b>SSL_set_quiet_shutdown()</b> do not return diagnostic information.</p>
<p><b>SSL_CTX_get_quiet_shutdown()</b> and <b>SSL_get_quiet_shutdown()</b> return the current setting.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_shutdown</b>(3), <b>SSL_set_shutdown</b>(3), <b>SSL_new</b>(3), <b>SSL_clear</b>(3), <b>SSL_free</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
