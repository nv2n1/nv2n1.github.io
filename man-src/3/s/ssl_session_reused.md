---
title: "SSL_session_reused(3)"
name: "ssl_session_reused"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_reused/"
description: "SSL_session_reused – query whether a reused session was negotiated during handshake"
---

<p>SSL_session_reused – query whether a reused session was negotiated during handshake</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_session_reused(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>Query, whether a reused session was negotiated during the handshake.</p> <h2>NOTES</h2>
<p>During the negotiation, a client can propose to reuse a session. The server then looks up the session in its cache. If both client and server agree on the session, it will be reused and a flag is being set that can be queried by the application.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>A new session was negotiated.</dd> 
<dt>1</dt> 
<dd>A session was reused.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_set_session</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
