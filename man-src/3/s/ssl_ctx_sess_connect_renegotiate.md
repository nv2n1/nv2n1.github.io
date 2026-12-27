---
title: "SSL_CTX_sess_connect_renegotiate(3)"
name: "ssl_ctx_sess_connect_renegotiate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_sess_connect_renegotiate/"
description: "SSL_CTX_sess_number, SSL_CTX_sess_connect, SSL_CTX_sess_connect_good, SSL_CTX_sess_connect_renegotiate, SSL_CTX_sess_accept, SSL_CTX_sess_accept_good, SSL_CTX_sess_accept_renegotiate, SSL_CTX_sess_hits, SSL_CTX_sess_cb_hits, SSL_CTX_sess_misses, SSL_CTX_sess_timeouts, SSL_CTX_sess_cache_full – obtain session cache statistics"
---

<p>SSL_CTX_sess_number, SSL_CTX_sess_connect, SSL_CTX_sess_connect_good, SSL_CTX_sess_connect_renegotiate, SSL_CTX_sess_accept, SSL_CTX_sess_accept_good, SSL_CTX_sess_accept_renegotiate, SSL_CTX_sess_hits, SSL_CTX_sess_cb_hits, SSL_CTX_sess_misses, SSL_CTX_sess_timeouts, SSL_CTX_sess_cache_full - obtain session cache statistics</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_sess_number(SSL_CTX *ctx);
 long SSL_CTX_sess_connect(SSL_CTX *ctx);
 long SSL_CTX_sess_connect_good(SSL_CTX *ctx);
 long SSL_CTX_sess_connect_renegotiate(SSL_CTX *ctx);
 long SSL_CTX_sess_accept(SSL_CTX *ctx);
 long SSL_CTX_sess_accept_good(SSL_CTX *ctx);
 long SSL_CTX_sess_accept_renegotiate(SSL_CTX *ctx);
 long SSL_CTX_sess_hits(SSL_CTX *ctx);
 long SSL_CTX_sess_cb_hits(SSL_CTX *ctx);
 long SSL_CTX_sess_misses(SSL_CTX *ctx);
 long SSL_CTX_sess_timeouts(SSL_CTX *ctx);
 long SSL_CTX_sess_cache_full(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_sess_number()</b> returns the current number of sessions in the internal session cache.</p>
<p><b>SSL_CTX_sess_connect()</b> returns the number of started SSL/TLS handshakes in client mode.</p>
<p><b>SSL_CTX_sess_connect_good()</b> returns the number of successfully established SSL/TLS sessions in client mode.</p>
<p><b>SSL_CTX_sess_connect_renegotiate()</b> returns the number of started renegotiations in client mode.</p>
<p><b>SSL_CTX_sess_accept()</b> returns the number of started SSL/TLS handshakes in server mode.</p>
<p><b>SSL_CTX_sess_accept_good()</b> returns the number of successfully established SSL/TLS sessions in server mode.</p>
<p><b>SSL_CTX_sess_accept_renegotiate()</b> returns the number of started renegotiations in server mode.</p>
<p><b>SSL_CTX_sess_hits()</b> returns the number of successfully reused sessions. In client mode a session set with <b>SSL_set_session</b>(3) successfully reused is counted as a hit. In server mode a session successfully retrieved from internal or external cache is counted as a hit.</p>
<p><b>SSL_CTX_sess_cb_hits()</b> returns the number of successfully retrieved sessions from the external session cache in server mode.</p>
<p><b>SSL_CTX_sess_misses()</b> returns the number of sessions proposed by clients that were not found in the internal session cache in server mode.</p>
<p><b>SSL_CTX_sess_timeouts()</b> returns the number of sessions proposed by clients and either found in the internal or external session cache in server mode, <br/> but that were invalid due to timeout. These sessions are not included in the <b>SSL_CTX_sess_hits()</b> count.</p>
<p><b>SSL_CTX_sess_cache_full()</b> returns the number of sessions that were removed because the maximum session cache size was exceeded.</p> <h2>RETURN VALUES</h2>
<p>The functions return the values indicated in the DESCRIPTION section.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_set_session</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3) <b>SSL_CTX_sess_set_cache_size</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
