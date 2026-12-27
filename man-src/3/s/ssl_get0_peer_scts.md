---
title: "SSL_get0_peer_scts(3)"
name: "ssl_get0_peer_scts"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_peer_scts/"
description: "SSL_get0_peer_scts – get SCTs received"
---

<p>SSL_get0_peer_scts – get SCTs received</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const STACK_OF(SCT) *SSL_get0_peer_scts(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get0_peer_scts()</b> returns the signed certificate timestamps (SCTs) that have been received. If this is the first time that this function has been called for a given <b>SSL</b> instance, it will examine the TLS extensions, OCSP response and the peer's certificate for SCTs. Future calls will return the same SCTs.</p> <h2>RESTRICTIONS</h2>
<p>If no Certificate Transparency validation callback has been set (using <b>SSL_CTX_set_ct_validation_callback</b> or <b>SSL_set_ct_validation_callback</b>), this function is not guaranteed to return all of the SCTs that the peer is capable of sending.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get0_peer_scts()</b> returns a list of SCTs found, or NULL if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_ct_validation_callback</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
