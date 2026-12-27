---
title: "SSL_get0_verified_chain(3)"
name: "ssl_get0_verified_chain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_verified_chain/"
description: "SSL_get_peer_cert_chain, SSL_get0_verified_chain – get the X509 certificate chain of the peer"
---

<p>SSL_get_peer_cert_chain, SSL_get0_verified_chain – get the X509 certificate chain of the peer</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 STACK_OF(X509) *SSL_get_peer_cert_chain(const SSL *ssl);
 STACK_OF(X509) *SSL_get0_verified_chain(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_peer_cert_chain()</b> returns a pointer to STACK_OF(X509) certificates forming the certificate chain sent by the peer. If called on the client side, the stack also contains the peer's certificate; if called on the server side, the peer's certificate must be obtained separately using <b>SSL_get_peer_certificate</b>(3). If the peer did not present a certificate, NULL is returned.</p>
<p>NB: <b>SSL_get_peer_cert_chain()</b> returns the peer chain as sent by the peer: it only consists of certificates the peer has sent (in the order the peer has sent them) it is <b>not</b> a verified chain.</p>
<p><b>SSL_get0_verified_chain()</b> returns the <b>verified</b> certificate chain of the peer including the peer's end entity certificate. It must be called after a session has been successfully established. If peer verification was not successful (as indicated by <b>SSL_get_verify_result()</b> not returning X509_V_OK) the chain may be incomplete or invalid.</p> <h2>NOTES</h2>
<p>If the session is resumed peers do not send certificates so a NULL pointer is returned by these functions. Applications can call <b>SSL_session_reused()</b> to determine whether a session is resumed.</p>
<p>The reference count of each certificate in the returned STACK_OF(X509) object is not incremented and the returned stack may be invalidated by renegotiation. If applications wish to use any certificates in the returned chain indefinitely they must increase the reference counts using <b>X509_up_ref()</b> or obtain a copy of the whole chain with <b>X509_chain_up_ref()</b>.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>NULL</dt> 
<dd>No certificate was presented by the peer or no connection was established or the certificate chain is no longer available when a session is reused.</dd> 
<dt>Pointer to a STACK_OF(X509)</dt> 
<dd>The return value points to the certificate chain presented by the peer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_peer_certificate</b>(3), <b>X509_up_ref</b>(3), <b>X509_chain_up_ref</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
