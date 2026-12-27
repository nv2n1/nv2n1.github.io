---
title: "SSL_set_session_secret_cb(3)"
name: "ssl_set_session_secret_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_session_secret_cb/"
description: "SSL_set_session_secret_cb, tls_session_secret_cb_fn – set the session secret callback"
---

<p>SSL_set_session_secret_cb, tls_session_secret_cb_fn – set the session secret callback</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 typedef int (*tls_session_secret_cb_fn)(SSL *s, void *secret, int *secret_len,
                                         STACK_OF(SSL_CIPHER) *peer_ciphers,
                                         const SSL_CIPHER **cipher, void *arg);
 int SSL_set_session_secret_cb(SSL *s,
                               tls_session_secret_cb_fn session_secret_cb,
                               void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_session_secret_cb()</b> sets the session secret callback to be used (<i>session_secret_cb</i>), and an optional argument (<i>arg</i>) to be passed to that callback when it is called. This is only useful for an implementation of EAP-FAST (RFC4851). The presence of the callback also modifies the internal OpenSSL TLS state machine to match the modified TLS behaviour as described in RFC4851. Therefore this callback should not be used except when implementing EAP-FAST.</p>
<p>The callback is expected to set the master secret to be used by filling in the data pointed to by <i>*secret</i>. The size of the secret buffer is initially available in <i>*secret_len</i> and may be updated by the callback (but must not be larger than the initial value).</p>
<p>On the server side the set of ciphersuites offered by the peer is provided in the <i>peer_ciphers</i> stack. Optionally the callback may select the preferred ciphersuite by setting it in <i>*cipher</i>.</p>
<p>On the client side the <i>peer_ciphers</i> stack will always be NULL. The callback may specify the preferred cipher in <i>*cipher</i> and this will be associated with the <b>SSL_SESSION</b> - but it does not affect the ciphersuite selected by the server.</p>
<p>The callback is also supplied with an additional argument in <i>arg</i> which is the argument that was provided to the original <b>SSL_set_session_secret_cb()</b> call.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_session_secret_cb()</b> returns 1 on success and 0 on failure.</p>
<p>If the callback returns 1 then this indicates it has successfully set the secret. A return value of 0 indicates that the secret has not been set. On the client this will cause an immediate abort of the handshake.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_session</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
