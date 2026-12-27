---
title: "RSA_verify_ASN1_OCTET_STRING(3)"
name: "rsa_verify_asn1_octet_string"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_verify_asn1_octet_string/"
description: "RSA_sign_ASN1_OCTET_STRING, RSA_verify_ASN1_OCTET_STRING – RSA signatures"
---

<p>RSA_sign_ASN1_OCTET_STRING, RSA_verify_ASN1_OCTET_STRING – RSA signatures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_sign_ASN1_OCTET_STRING(int dummy, unsigned char *m,
                                unsigned int m_len, unsigned char *sigret,
                                unsigned int *siglen, RSA *rsa);
 int RSA_verify_ASN1_OCTET_STRING(int dummy, unsigned char *m,
                                  unsigned int m_len, unsigned char *sigbuf,
                                  unsigned int siglen, RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use EVP PKEY APIs.</p>
<p><b>RSA_sign_ASN1_OCTET_STRING()</b> signs the octet string <b>m</b> of size <b>m_len</b> using the private key <b>rsa</b> represented in DER using PKCS #1 padding. It stores the signature in <b>sigret</b> and the signature size in <b>siglen</b>. <b>sigret</b> must point to <b>RSA_size(rsa)</b> bytes of memory.</p>
<p><b>dummy</b> is ignored.</p>
<p>The random number generator must be seeded when calling <b>RSA_sign_ASN1_OCTET_STRING()</b>. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p>
<p><b>RSA_verify_ASN1_OCTET_STRING()</b> verifies that the signature <b>sigbuf</b> of size <b>siglen</b> is the DER representation of a given octet string <b>m</b> of size <b>m_len</b>. <b>dummy</b> is ignored. <b>rsa</b> is the signer's public key.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_sign_ASN1_OCTET_STRING()</b> returns 1 on success, 0 otherwise. <b>RSA_verify_ASN1_OCTET_STRING()</b> returns 1 on successful verification, 0 otherwise.</p>
<p>The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>BUGS</h2>
<p>These functions serve no recognizable purpose.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RSA_sign</b>(3), <b>RSA_verify</b>(3), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
