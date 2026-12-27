---
title: "SSL_SESSION_set1_id(3)"
name: "ssl_session_set1_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set1_id/"
description: "SSL_SESSION_get_id, SSL_SESSION_set1_id – get and set the SSL session ID"
---

<p>SSL_SESSION_get_id, SSL_SESSION_set1_id – get and set the SSL session ID</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const unsigned char *SSL_SESSION_get_id(const SSL_SESSION *s,
                                         unsigned int *len);
 int SSL_SESSION_set1_id(SSL_SESSION *s, const unsigned char *sid,
                         unsigned int sid_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get_id()</b> returns a pointer to the internal session id value for the session <b>s</b>. The length of the id in bytes is stored in <b>*len</b>. The length may be 0. The caller should not free the returned pointer directly.</p>
<p><b>SSL_SESSION_set1_id()</b> sets the session ID for the <b>ssl</b> SSL/TLS session to <b>sid</b> of length <b>sid_len</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get_id()</b> returns a pointer to the session id value. <b>SSL_SESSION_set1_id()</b> returns 1 for success and 0 for failure, for example if the supplied session ID length exceeds <b>SSL_MAX_SSL_SESSION_ID_LENGTH</b>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_set1_id()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
