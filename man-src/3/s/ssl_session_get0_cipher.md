---
title: "SSL_SESSION_get0_cipher(3)"
name: "ssl_session_get0_cipher"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_get0_cipher/"
description: "SSL_SESSION_get0_cipher, SSL_SESSION_set_cipher – set and retrieve the SSL cipher associated with a session"
---

<p>SSL_SESSION_get0_cipher, SSL_SESSION_set_cipher – set and retrieve the SSL cipher associated with a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const SSL_CIPHER *SSL_SESSION_get0_cipher(const SSL_SESSION *s);
 int SSL_SESSION_set_cipher(SSL_SESSION *s, const SSL_CIPHER *cipher);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get0_cipher()</b> retrieves the cipher that was used by the connection when the session was created, or NULL if it cannot be determined.</p>
<p>The value returned is a pointer to an object maintained within <b>s</b> and should not be released.</p>
<p><b>SSL_SESSION_set_cipher()</b> can be used to set the ciphersuite associated with the SSL_SESSION <b>s</b> to <b>cipher</b>. For example, this could be used to set up a session based PSK (see <b>SSL_CTX_set_psk_use_session_callback</b>(3)).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get0_cipher()</b> returns the SSL_CIPHER associated with the SSL_SESSION or NULL if it cannot be determined.</p>
<p><b>SSL_SESSION_set_cipher()</b> returns 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>d2i_SSL_SESSION</b>(3), <b>SSL_SESSION_get_time</b>(3), <b>SSL_SESSION_get0_hostname</b>(3), <b>SSL_SESSION_free</b>(3), <b>SSL_CTX_set_psk_use_session_callback</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_get0_cipher()</b> function was added in OpenSSL 1.1.0. The <b>SSL_SESSION_set_cipher()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
