---
title: "SSL_set_verify_result(3)"
name: "ssl_set_verify_result"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_verify_result/"
description: "SSL_set_verify_result – override result of peer certificate verification"
---

<p>SSL_set_verify_result – override result of peer certificate verification</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_set_verify_result(SSL *ssl, long verify_result);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_verify_result()</b> sets <b>verify_result</b> of the object <b>ssl</b> to be the result of the verification of the X509 certificate presented by the peer, if any.</p> <h2>NOTES</h2>
<p><b>SSL_set_verify_result()</b> overrides the verification result. It only changes the verification result of the <b>ssl</b> object. It does not become part of the established session, so if the session is to be reused later, the original value will reappear.</p>
<p>The valid codes for <b>verify_result</b> are documented in <b>openssl-verify</b>(1).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_verify_result()</b> does not provide a return value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_verify_result</b>(3), <b>SSL_get_peer_certificate</b>(3), <b>openssl-verify</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
