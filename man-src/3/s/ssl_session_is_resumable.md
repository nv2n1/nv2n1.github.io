---
title: "SSL_SESSION_is_resumable(3)"
name: "ssl_session_is_resumable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_is_resumable/"
description: "SSL_SESSION_is_resumable – determine whether an SSL_SESSION object can be used for resumption"
---

<p>SSL_SESSION_is_resumable – determine whether an SSL_SESSION object can be used for resumption</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_SESSION_is_resumable(const SSL_SESSION *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_is_resumable()</b> determines whether an SSL_SESSION object can be used to resume a session or not. Returns 1 if it can or 0 if not. Note that attempting to resume with a non-resumable session will result in a full handshake.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_is_resumable()</b> returns 1 if the session is resumable or 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_session</b>(3), <b>SSL_CTX_sess_set_new_cb</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_is_resumable()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
