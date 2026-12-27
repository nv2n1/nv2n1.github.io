---
title: "SSL_get_peer_signature_type_nid(3)"
name: "ssl_get_peer_signature_type_nid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_peer_signature_type_nid/"
description: "SSL_get0_peer_signature_name, SSL_get_peer_signature_nid, SSL_get_peer_signature_type_nid, SSL_get0_signature_name, SSL_get_signature_nid, SSL_get_signature_type_nid – get TLS message signing types"
---

<p>SSL_get0_peer_signature_name, SSL_get_peer_signature_nid, SSL_get_peer_signature_type_nid, SSL_get0_signature_name, SSL_get_signature_nid, SSL_get_signature_type_nid – get TLS message signing types</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get0_peer_signature_name(const SSL *ssl, const char **sigalg);
 int SSL_get_peer_signature_nid(SSL *ssl, int *psig_nid);
 int SSL_get_peer_signature_type_nid(const SSL *ssl, int *psigtype_nid);
 int SSL_get0_signature_name(SSL *ssl, const char **sigalg);
 int SSL_get_signature_nid(SSL *ssl, int *psig_nid);
 int SSL_get_signature_type_nid(const SSL *ssl, int *psigtype_nid);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get0_peer_signature_name()</b> sets <i>*sigalg</i> to the IANA name of the signature scheme &lt;https://www.iana.org/assignments/tls-parameters/tls-parameters.xhtml#tls-signaturescheme&gt; used by the peer to sign the TLS handshake. The caller must not free the returned pointer. The returned string should be copied if it is to be retained beyond the lifetime of the SSL connection.</p>
<p><b>SSL_get_peer_signature_nid()</b> sets <b>*psig_nid</b> to the NID of the digest used by the peer to sign TLS messages. It is implemented as a macro.</p>
<p><b>SSL_get_peer_signature_type_nid()</b> sets <b>*psigtype_nid</b> to the signature type used by the peer to sign TLS messages. Currently the signature type is the NID of the public key type used for signing except for PSS signing where it is <b>EVP_PKEY_RSA_PSS</b>. To differentiate between <b>rsa_pss_rsae_*</b> and <b>rsa_pss_pss_*</b> signatures, it's necessary to check the type of public key in the peer's certificate.</p>
<p><b>SSL_get0_signature_name()</b>, <b>SSL_get_signature_nid()</b> and <b>SSL_get_signature_type_nid()</b> return the equivalent information for the local end of the connection.</p> <h2>RETURN VALUES</h2>
<p>These functions return 1 for success and 0 for failure. There are several possible reasons for failure: the peer or local end is a client and did not sign the handshake (did not use a client certificate), the cipher suite has no signature (e.g. it uses RSA key exchange or is anonymous), the TLS version is below 1.2 or the functions were called too early, e.g. before the peer signed a message.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_peer_certificate</b>(3),</p> <h2>HISTORY</h2>
<p>The <b>SSL_get0_peer_signature_name()</b> and <b>SSL_get0_signature_name()</b> functions were added in OpenSSL 3.5.</p>
<p><b>SSL_get_signature_nid()</b> was added in OpenSSL 1.1.1a.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
