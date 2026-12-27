---
title: "X509_REQ_verify_ex(3)"
name: "x509_req_verify_ex"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_req_verify_ex/"
description: "X509_verify, X509_self_signed, X509_REQ_verify_ex, X509_REQ_verify, X509_CRL_verify, X509_ACERT_verify – verify certificate, certificate request, or CRL signature"
---

<p>X509_verify, X509_self_signed, X509_REQ_verify_ex, X509_REQ_verify, X509_CRL_verify, X509_ACERT_verify – verify certificate, certificate request, or CRL signature</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_verify(X509 *x, EVP_PKEY *pkey);
 int X509_self_signed(const X509 *cert, int verify_signature);
 int X509_REQ_verify_ex(X509_REQ *a, EVP_PKEY *pkey, OSSL_LIB_CTX *libctx,
                        const char *propq);
 int X509_REQ_verify(X509_REQ *a, EVP_PKEY *r);
 int X509_CRL_verify(X509_CRL *a, EVP_PKEY *r);
 #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_verify(X509_CRL *a, EVP_PKEY *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_verify()</b> verifies the signature of certificate <i>x</i> using public key <i>pkey</i>. Only the signature is checked: no other checks (such as certificate chain validity) are performed.</p>
<p><b>X509_self_signed()</b> checks whether certificate <i>cert</i> is self-signed. For success the issuer and subject names must match, the components of the authority key identifier (if present) must match the subject key identifier etc. The signature itself is actually verified only if <b>verify_signature</b> is 1, as for explicitly trusted certificates this verification is not worth the effort.</p>
<p><b>X509_REQ_verify_ex()</b>, <b>X509_REQ_verify()</b>, <b>X509_CRL_verify()</b> and <b>X509_ACERT_verify()</b> verify the signatures of certificate requests, CRLs and attribute certificates respectively.</p> <h2>RETURN VALUES</h2>
<p><b>X509_verify()</b>, <b>X509_REQ_verify_ex()</b>, <b>X509_REQ_verify()</b> and <b>X509_CRL_verify()</b> return 1 if the signature is valid and 0 if the signature check fails. If the signature could not be checked at all because it was ill-formed, the certificate or the request was not complete or some other error occurred then -1 is returned.</p>
<p><b>X509_self_signed()</b> returns the same values but also returns 1 if all respective fields match and <b>verify_signature</b> is 0.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3), <b>OSSL_LIB_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_verify()</b>, <b>X509_REQ_verify()</b>, and <b>X509_CRL_verify()</b> functions are available in all versions of OpenSSL.</p>
<p><b>X509_REQ_verify_ex()</b>, and <b>X509_self_signed()</b> were added in OpenSSL 3.0.</p>
<p><b>X509_ACERT_verify()</b> was added in OpenSSL 3.4.</p>
<p><b>X509_self_signed()</b> had its cert parameter modified to be <i>const</i> in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
