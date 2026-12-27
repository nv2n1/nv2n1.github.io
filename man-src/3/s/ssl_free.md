---
title: "SSL_free(3)"
name: "ssl_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_free/"
description: "SSL_free – free an allocated SSL structure"
---

<p>SSL_free – free an allocated SSL structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_free(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_free()</b> decrements the reference count of <b>ssl</b>, and removes the SSL structure pointed to by <b>ssl</b> and frees up the allocated memory if the reference count has reached 0. If <b>ssl</b> is NULL nothing is done.</p> <h2>NOTES</h2>
<p><b>SSL_free()</b> also calls the <b>free()</b>ing procedures for indirectly affected items, if applicable: the buffering BIO, the read and write BIOs, cipher lists specially created for this <b>ssl</b>, the <b>SSL_SESSION</b>. Do not explicitly free these indirectly freed up items before or after calling <b>SSL_free()</b>, as trying to free things twice may lead to program failure.</p>
<p>The ssl session has reference counts from two users: the SSL object, for which the reference count is removed by <b>SSL_free()</b> and the internal session cache. If the session is considered bad, because <b>SSL_shutdown</b>(3) was not called for the connection and <b>SSL_set_shutdown</b>(3) was not used to set the SSL_SENT_SHUTDOWN state, the session will also be removed from the session cache as required by RFC2246.</p>
<p>When used to free a QUIC stream SSL object, the respective sending and receiving parts of the stream are reset unless those parts have already been concluded normally:</p>
<ul> <li>If the stream has a sending part (in other words, if it is bidirectional or a locally-initiated unidirectional stream) and that part has not been concluded via a call to <b>SSL_stream_conclude</b>(3) or <b>SSL_stream_reset</b>(3) on the QUIC stream SSL object, a call to <b>SSL_free()</b> automatically resets the sending part of the stream as though <b>SSL_stream_reset</b>(3) were called with a QUIC application error code of 0.</li> <li>If the stream has a receiving part (in other words, if it is bidirectional or a remotely-initiated unidirectional stream), and the peer has not yet concluded that part of the stream normally (such as via a call to <b>SSL_stream_conclude</b>(3) on its own end), a call to <b>SSL_free()</b> automatically requests the reset of the receiving part of the stream using a QUIC STOP_SENDING frame with a QUIC application error code of 0. Note that as per the QUIC protocol, this will automatically cause the peer to reset that part of the stream in turn (which is its sending part).</li>
</ul>
<p>A QUIC stream SSL object maintains a reference to a QUIC connection SSL object internally, therefore a QUIC stream SSL object and its parent QUIC connection SSL object can be freed in either order.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_free()</b> does not provide diagnostic information.</p>
<p><b>SSL_new</b>(3), <b>SSL_clear</b>(3), <b>SSL_shutdown</b>(3), <b>SSL_set_shutdown</b>(3), <b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
