---
title: "SSL_set_connect_state(3)"
name: "ssl_set_connect_state"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_connect_state/"
description: "SSL_set_connect_state, SSL_set_accept_state, SSL_is_server – functions for manipulating and examining the client or server mode of an SSL object"
---

<p>SSL_set_connect_state, SSL_set_accept_state, SSL_is_server – functions for manipulating and examining the client or server mode of an SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_set_connect_state(SSL *ssl);
 void SSL_set_accept_state(SSL *ssl);
 int SSL_is_server(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_connect_state()</b> sets <b>ssl</b> to work in client mode.</p>
<p><b>SSL_set_accept_state()</b> sets <b>ssl</b> to work in server mode.</p>
<p><b>SSL_is_server()</b> checks if <b>ssl</b> is working in server mode.</p> <h2>NOTES</h2>
<p>When the SSL_CTX object was created with <b>SSL_CTX_new</b>(3), it was either assigned a dedicated client method, a dedicated server method, or a generic method, that can be used for both client and server connections. (The method might have been changed with <b>SSL_CTX_set_ssl_version</b>(3) or <b>SSL_set_ssl_method</b>(3).)</p>
<p>When beginning a new handshake, the SSL engine must know whether it must call the connect (client) or accept (server) routines. Even though it may be clear from the method chosen, whether client or server mode was requested, the handshake routines must be explicitly set.</p>
<p>When using the <b>SSL_connect</b>(3) or <b>SSL_accept</b>(3) routines, the correct handshake routines are automatically set. When performing a transparent negotiation using <b>SSL_write_ex</b>(3), <b>SSL_write</b>(3), <b>SSL_read_ex</b>(3), or <b>SSL_read</b>(3), the handshake routines must be explicitly set in advance using either <b>SSL_set_connect_state()</b> or <b>SSL_set_accept_state()</b>.</p>
<p>If <b>SSL_is_server()</b> is called before <b>SSL_set_connect_state()</b> or <b>SSL_set_accept_state()</b> is called (either automatically or explicitly), the result depends on what method was used when SSL_CTX was created with <b>SSL_CTX_new</b>(3). If a generic method or a dedicated server method was passed to <b>SSL_CTX_new</b>(3), <b>SSL_is_server()</b> returns 1; otherwise, it returns 0.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_connect_state()</b> and <b>SSL_set_accept_state()</b> do not return diagnostic information.</p>
<p><b>SSL_is_server()</b> returns 1 if <b>ssl</b> is working in server mode or 0 for client mode.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_new</b>(3), <b>SSL_CTX_new</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3), <b>SSL_write_ex</b>(3), <b>SSL_write</b>(3), <b>SSL_read_ex</b>(3), <b>SSL_read</b>(3), <b>SSL_do_handshake</b>(3), <b>SSL_CTX_set_ssl_version</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
