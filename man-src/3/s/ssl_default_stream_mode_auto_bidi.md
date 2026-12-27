---
title: "SSL_DEFAULT_STREAM_MODE_AUTO_BIDI(3)"
name: "ssl_default_stream_mode_auto_bidi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_default_stream_mode_auto_bidi/"
description: "SSL_set_default_stream_mode, SSL_DEFAULT_STREAM_MODE_NONE, SSL_DEFAULT_STREAM_MODE_AUTO_BIDI, SSL_DEFAULT_STREAM_MODE_AUTO_UNI – manage the default stream for a QUIC connection"
---

<p>SSL_set_default_stream_mode, SSL_DEFAULT_STREAM_MODE_NONE, SSL_DEFAULT_STREAM_MODE_AUTO_BIDI, SSL_DEFAULT_STREAM_MODE_AUTO_UNI – manage the default stream for a QUIC connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_DEFAULT_STREAM_MODE_NONE
 #define SSL_DEFAULT_STREAM_MODE_AUTO_BIDI
 #define SSL_DEFAULT_STREAM_MODE_AUTO_UNI
 int SSL_set_default_stream_mode(SSL *conn, uint32_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>A QUIC connection SSL object may have a default stream attached to it. A default stream is a QUIC stream to which calls to <b>SSL_read</b>(3) and <b>SSL_write</b>(3) made on a QUIC connection SSL object are redirected. Default stream handling allows legacy applications to use QUIC similarly to a traditional TLS connection.</p>
<p>When not disabled, a default stream is automatically created on an outgoing connection once <b>SSL_read</b>(3) or <b>SSL_write</b>(3) is called.</p>
<p>A QUIC stream must be explicitly designated as client-initiated or server-initiated up front. This broadly corresponds to whether an application protocol involves the client transmitting first, or the server transmitting first. As such, if <b>SSL_read</b>(3) is called first (before any call to <b>SSL_write</b>(3)) after establishing a connection, OpenSSL will wait for the server to open the first server-initiated stream, and then bind this as the default stream. Conversely, if <b>SSL_write</b>(3) is called before any call to <b>SSL_read</b>(3), OpenSSL assumes the client wishes to transmit first, creates a client-initiated stream, and binds this as the default stream.</p>
<p>By default, the default stream created is bidirectional. If a unidirectional stream is desired, or if the application wishes to disable default stream functionality, <b>SSL_set_default_stream_mode()</b> (discussed below) can be used to accomplish this.</p>
<p>When a QUIC connection SSL object has no default stream currently associated with it, for example because default stream functionality was disabled, calls to functions which require a stream on the QUIC connection SSL object (for example, <b>SSL_read</b>(3) and <b>SSL_write</b>(3)) will fail.</p>
<p>It is recommended that new applications and applications which rely on multiple streams forego use of the default stream functionality, which is intended for legacy applications.</p>
<p><b>SSL_set_default_stream_mode()</b> can be used to configure or disable default stream handling. It can only be called on a QUIC connection SSL object prior to any default stream being created. If used, it is recommended to call it immediately after calling <b>SSL_new</b>(3), prior to initiating a connection. The argument <i>mode</i> may be one of the following options:</p>
<dl> 
<dt>SSL_DEFAULT_STREAM_MODE_AUTO_BIDI</dt> 
<dd>This is the default setting. If <b>SSL_write</b>(3) is called prior to any call to <b>SSL_read</b>(3), a bidirectional client-initiated stream is created and bound as the default stream. If <b>SSL_read</b>(3) is called prior to any call to <b>SSL_write</b>(3), OpenSSL waits for an incoming stream from the peer (causing <b>SSL_read</b>(3) to block if the connection is in blocking mode), and then binds that stream as the default stream. Note that this incoming stream may be either bidirectional or unidirectional; thus, this setting does not guarantee the presence of a bidirectional stream when <b>SSL_read</b>(3) is called first. To determine the type of a stream after a call to <b>SSL_read</b>(3), use <b>SSL_get_stream_type</b>(3).</dd> 
<dt>SSL_DEFAULT_STREAM_MODE_AUTO_UNI</dt> 
<dd>In this mode, if <b>SSL_write</b>(3) is called prior to any call to <b>SSL_read</b>(3), a unidirectional client-initiated stream is created and bound as the default stream. The behaviour is otherwise identical to that of <b>SSL_DEFAULT_STREAM_MODE_AUTO_BIDI</b>. The behaviour when <b>SSL_read</b>(3) is called prior to any call to <b>SSL_write</b>(3) is unchanged.</dd> 
<dt>SSL_DEFAULT_STREAM_MODE_NONE</dt> 
<dd>Default stream creation is inhibited. This is the recommended mode of operation. <b>SSL_read</b>(3) and <b>SSL_write</b>(3) calls cannot be made on the QUIC connection SSL object directly. You must obtain streams using <b>SSL_new_stream</b>(3) or <b>SSL_accept_stream</b>(3) in order to communicate with the peer.</dd>
</dl>
<p>A default stream will not be automatically created on a QUIC connection SSL object if the default stream mode is set to <b>SSL_DEFAULT_STREAM_MODE_NONE</b>.</p>
<p><b>SSL_set_incoming_stream_policy</b>(3) interacts significantly with the default stream functionality.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_default_stream_mode()</b> returns 1 on success and 0 on failure.</p>
<p><b>SSL_set_default_stream_mode()</b> fails if it is called after a default stream has already been established.</p>
<p>These functions fail if called on a QUIC stream SSL object or on a non-QUIC SSL object.</p> <h2>SEE ALSO</h2>
<p><b>SSL_new_stream</b>(3), <b>SSL_accept_stream</b>(3), <b>SSL_free</b>(3), <b>SSL_set_incoming_stream_policy</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
