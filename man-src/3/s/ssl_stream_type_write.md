---
title: "SSL_STREAM_TYPE_WRITE(3)"
name: "ssl_stream_type_write"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_stream_type_write/"
description: "SSL_get_stream_id, SSL_get_stream_type, SSL_STREAM_TYPE_NONE, SSL_STREAM_TYPE_READ, SSL_STREAM_TYPE_WRITE, SSL_STREAM_TYPE_BIDI, SSL_is_stream_local – get QUIC stream ID and stream type information"
---

<p>SSL_get_stream_id, SSL_get_stream_type, SSL_STREAM_TYPE_NONE, SSL_STREAM_TYPE_READ, SSL_STREAM_TYPE_WRITE, SSL_STREAM_TYPE_BIDI, SSL_is_stream_local – get QUIC stream ID and stream type information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 uint64_t SSL_get_stream_id(SSL *ssl);
 #define SSL_STREAM_TYPE_NONE
 #define SSL_STREAM_TYPE_BIDI
 #define SSL_STREAM_TYPE_READ
 #define SSL_STREAM_TYPE_WRITE
 int SSL_get_stream_type(SSL *ssl);
 int SSL_is_stream_local(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_get_stream_id()</b> function returns the QUIC stream ID for a QUIC stream SSL object, or for a QUIC connection SSL object which has a default stream attached.</p>
<p>The <b>SSL_get_stream_type()</b> function identifies what operations can be performed on the stream, and returns one of the following values:</p>
<dl> 
<dt><b>SSL_STREAM_TYPE_NONE</b></dt> 
<dd>The SSL object is a QUIC connection SSL object without a default stream attached.</dd> 
<dt><b>SSL_STREAM_TYPE_BIDI</b></dt> 
<dd>The SSL object is a non-QUIC SSL object, or is a QUIC stream object (or QUIC connection SSL object with a default stream attached), and that stream is a bidirectional QUIC stream.</dd> 
<dt><b>SSL_STREAM_TYPE_READ</b></dt> 
<dd>The SSL object is a QUIC stream object (or QUIC connection SSL object with a default stream attached), and that stream is a unidirectional QUIC stream which was initiated by the remote peer; thus, it can be read from, but not written to.</dd> 
<dt><b>SSL_STREAM_TYPE_WRITE</b></dt> 
<dd>The SSL object is a QUIC stream object (or QUIC connection SSL object with a default stream attached), and that stream is a unidirectional QUIC stream which was initiated by the local application; thus, it can be written to, but not read from.</dd>
</dl>
<p>The <b>SSL_is_stream_local()</b> function determines whether a stream was locally created.</p> <h2>NOTES</h2>
<p>While QUICv1 assigns specific meaning to the low two bits of a QUIC stream ID, QUIC stream IDs in future versions of QUIC are not required to have the same semantics. Do not determine stream properties using these bits. Instead, use <b>SSL_get_stream_type()</b> to determine the stream type and <b>SSL_get_stream_is_local()</b> to determine the stream initiator.</p>
<p>The <b>SSL_get_stream_type()</b> identifies the type of a QUIC stream based on its identity, and does not indicate whether an operation can currently be successfully performed on a stream. For example, you might locally initiate a unidirectional stream, write to it, and then conclude the stream using <b>SSL_stream_conclude</b>(3), meaning that it can no longer be written to, but <b>SSL_get_stream_type()</b> would still return <b>SSL_STREAM_TYPE_WRITE</b>. The value returned by <b>SSL_get_stream_type()</b> does not vary over the lifespan of a stream.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_stream_id()</b> returns a QUIC stream ID, or <b>UINT64_MAX</b> if called on an SSL object which is not a QUIC SSL object, or if called on a QUIC connection SSL object without a default stream attached. Note that valid QUIC stream IDs are always below 2**62.</p>
<p><b>SSL_get_stream_type()</b> returns one of the <b>SSL_STREAM_TYPE</b> values.</p>
<p><b>SSL_is_stream_local()</b> returns 1 if called on a QUIC stream SSL object which represents a stream which was locally initiated. It returns 0 if called on a QUIC stream SSL object which represents a stream which was remotely initiated by a peer, and -1 if called on any other kind of SSL object.</p> <h2>SEE ALSO</h2>
<p><b>SSL_new_stream</b>(3), <b>SSL_accept_stream</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
