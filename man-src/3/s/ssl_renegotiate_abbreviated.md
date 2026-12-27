---
title: "SSL_renegotiate_abbreviated(3)"
name: "ssl_renegotiate_abbreviated"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_renegotiate_abbreviated/"
description: "SSL_key_update, SSL_get_key_update_type, SSL_renegotiate, SSL_renegotiate_abbreviated, SSL_renegotiate_pending – initiate and obtain information about updating connection keys"
---

<p>SSL_key_update, SSL_get_key_update_type, SSL_renegotiate, SSL_renegotiate_abbreviated, SSL_renegotiate_pending – initiate and obtain information about updating connection keys</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_key_update(SSL *s, int updatetype);
 int SSL_get_key_update_type(const SSL *s);
 int SSL_renegotiate(SSL *s);
 int SSL_renegotiate_abbreviated(SSL *s);
 int SSL_renegotiate_pending(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_key_update()</b> schedules an update of the keys for the current TLS connection. If the <b>updatetype</b> parameter is set to <b>SSL_KEY_UPDATE_NOT_REQUESTED</b> then the sending keys for this connection will be updated and the peer will be informed of the change. If the <b>updatetype</b> parameter is set to <b>SSL_KEY_UPDATE_REQUESTED</b> then the sending keys for this connection will be updated and the peer will be informed of the change along with a request for the peer to additionally update its sending keys. It is an error if <b>updatetype</b> is set to <b>SSL_KEY_UPDATE_NONE</b>.</p>
<p><b>SSL_key_update()</b> must only be called after the initial handshake has been completed and TLSv1.3 or QUIC has been negotiated, at the same time, the application needs to ensure that the writing of data has been completed. The key update will not take place until the next time an IO operation such as <b>SSL_read_ex()</b> or <b>SSL_write_ex()</b> takes place on the connection. Alternatively <b>SSL_do_handshake()</b> can be called to force the update to take place immediately.</p>
<p><b>SSL_get_key_update_type()</b> can be used to determine whether a key update operation has been scheduled but not yet performed. The type of the pending key update operation will be returned if there is one, or SSL_KEY_UPDATE_NONE otherwise.</p>
<p><b>SSL_renegotiate()</b> and <b>SSL_renegotiate_abbreviated()</b> should only be called for connections that have negotiated TLSv1.2 or less. Calling them on any other connection will result in an error.</p>
<p>When called from the client side, <b>SSL_renegotiate()</b> schedules a completely new handshake over an existing SSL/TLS connection. The next time an IO operation such as <b>SSL_read_ex()</b> or <b>SSL_write_ex()</b> takes place on the connection a check will be performed to confirm that it is a suitable time to start a renegotiation. If so, then it will be initiated immediately. OpenSSL will not attempt to resume any session associated with the connection in the new handshake. Note that some servers will respond to reneogitation attempts with a &quot;no_renegotiation&quot; alert. An OpenSSL will immediately fail the connection in this case.</p>
<p>When called from the client side, <b>SSL_renegotiate_abbreviated()</b> works in the same was as <b>SSL_renegotiate()</b> except that OpenSSL will attempt to resume the session associated with the current connection in the new handshake.</p>
<p>When called from the server side, <b>SSL_renegotiate()</b> and <b>SSL_renegotiate_abbreviated()</b> behave identically. They both schedule a request for a new handshake to be sent to the client. The next time an IO operation is performed then the same checks as on the client side are performed and then, if appropriate, the request is sent. The client may or may not respond with a new handshake and it may or may not attempt to resume an existing session. If a new handshake is started then this will be handled transparently by calling any OpenSSL IO function.</p>
<p>If an OpenSSL client receives a renegotiation request from a server then again this will be handled transparently through calling any OpenSSL IO function. For a TLS connection the client will attempt to resume the current session in the new handshake. For historical reasons, DTLS clients will not attempt to resume the session in the new handshake.</p>
<p>The <b>SSL_renegotiate_pending()</b> function returns 1 if a renegotiation or renegotiation request has been scheduled but not yet acted on, or 0 otherwise.</p> <h2>USAGE WITH QUIC</h2>
<p><b>SSL_key_update()</b> can also be used to perform a key update when using QUIC. The function must be called on a QUIC connection SSL object. This is normally done automatically when needed. Since a locally initiated QUIC key update always causes a peer to also trigger a key update, passing <b>SSL_KEY_UPDATE_NOT_REQUESTED</b> as <b>updatetype</b> has the same effect as passing <b>SSL_KEY_UPDATE_REQUESTED</b>.</p>
<p>The QUIC connection must have been fully established before a key update can be performed, and other QUIC protocol rules govern how frequently QUIC key update can be performed. <b>SSL_key_update()</b> will fail if these requirements are not met.</p>
<p>Because QUIC key updates are always handled immediately, <b>SSL_get_key_update_type()</b> always returns SSL_KEY_UPDATE_NONE when called on a QUIC connection SSL object.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_key_update()</b>, <b>SSL_renegotiate()</b> and <b>SSL_renegotiate_abbreviated()</b> return 1 on success or 0 on error.</p>
<p><b>SSL_get_key_update_type()</b> returns the update type of the pending key update operation or SSL_KEY_UPDATE_NONE if there is none.</p>
<p><b>SSL_renegotiate_pending()</b> returns 1 if a renegotiation or renegotiation request has been scheduled but not yet acted on, or 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_read_ex</b>(3), <b>SSL_write_ex</b>(3), <b>SSL_do_handshake</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_key_update()</b> and <b>SSL_get_key_update_type()</b> functions were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
