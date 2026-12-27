---
title: "SSL_SESSION_get0_peer(3)"
name: "ssl_session_get0_peer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_get0_peer/"
description: "SSL_SESSION_get0_peer – get details about peer's certificate for a session"
---

<p>SSL_SESSION_get0_peer – get details about peer's certificate for a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 X509 *SSL_SESSION_get0_peer(SSL_SESSION *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get0_peer()</b> returns the peer certificate associated with the session <b>s</b> or NULL if no peer certificate is available. The caller should not free the returned value (unless <b>X509_up_ref</b>(3) has also been called).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get0_peer()</b> returns a pointer to the peer certificate or NULL if no peer certificate is available.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
