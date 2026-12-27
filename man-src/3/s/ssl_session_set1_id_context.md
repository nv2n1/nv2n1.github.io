---
title: "SSL_SESSION_set1_id_context(3)"
name: "ssl_session_set1_id_context"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set1_id_context/"
description: "SSL_SESSION_get0_id_context, SSL_SESSION_set1_id_context – get and set the SSL ID context associated with a session"
---

<p>SSL_SESSION_get0_id_context, SSL_SESSION_set1_id_context – get and set the SSL ID context associated with a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const unsigned char *SSL_SESSION_get0_id_context(const SSL_SESSION *s,
                                                  unsigned int *len);
 int SSL_SESSION_set1_id_context(SSL_SESSION *s, const unsigned char *sid_ctx,
                                unsigned int sid_ctx_len);</code></pre><h2>DESCRIPTION</h2>
<p>See <b>SSL_CTX_set_session_id_context</b>(3) for further details on session ID contexts.</p>
<p><b>SSL_SESSION_get0_id_context()</b> returns the ID context associated with the SSL/TLS session <b>s</b>. The length of the ID context is written to <b>*len</b> if <b>len</b> is not NULL.</p>
<p>The value returned is a pointer to an object maintained within <b>s</b> and should not be released.</p>
<p><b>SSL_SESSION_set1_id_context()</b> takes a copy of the provided ID context given in <b>sid_ctx</b> and associates it with the session <b>s</b>. The length of the ID context is given by <b>sid_ctx_len</b> which must not exceed SSL_MAX_SID_CTX_LENGTH bytes.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_set1_id_context()</b> returns 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_set_session_id_context</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_get0_id_context()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
