---
title: "X509_ACERT_sign_ctx(3)"
name: "x509_acert_sign_ctx"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_sign_ctx/"
description: "X509_sign, X509_sign_ctx, X509_REQ_sign, X509_REQ_sign_ctx, X509_ACERT_sign, X509_ACERT_sign_ctx, X509_CRL_sign, X509_CRL_sign_ctx – sign certificate, certificate request, or CRL signature"
---

<p>X509_sign, X509_sign_ctx, X509_REQ_sign, X509_REQ_sign_ctx, X509_ACERT_sign, X509_ACERT_sign_ctx, X509_CRL_sign, X509_CRL_sign_ctx – sign certificate, certificate request, or CRL signature</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_sign(X509 *x, EVP_PKEY *pkey, const EVP_MD *md);
 int X509_sign_ctx(X509 *x, EVP_MD_CTX *ctx);
 int X509_REQ_sign(X509_REQ *x, EVP_PKEY *pkey, const EVP_MD *md);
 int X509_REQ_sign_ctx(X509_REQ *x, EVP_MD_CTX *ctx);
 int X509_CRL_sign(X509_CRL *x, EVP_PKEY *pkey, const EVP_MD *md);
 int X509_CRL_sign_ctx(X509_CRL *x, EVP_MD_CTX *ctx);
 #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_sign(X509_ACERT *x, EVP_PKEY *pkey, const EVP_MD *md);
 int X509_ACERT_sign_ctx(X509_ACERT *x, EVP_MD_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_sign()</b> signs certificate <i>x</i> using private key <i>pkey</i> and message digest <i>md</i> and sets the signature in <i>x</i>. <b>X509_sign_ctx()</b> also signs certificate <i>x</i> but uses the parameters contained in digest context <i>ctx</i>. If the certificate information includes X.509 extensions, these two functions make sure that the certificate bears X.509 version 3.</p>
<p><b>X509_REQ_sign()</b>, <b>X509_REQ_sign_ctx()</b>, <b>X509_ACERT_sign()</b>, <b>X509_ACERT_sign_ctx()</b>, <b>X509_CRL_sign()</b>, and <b>X509_CRL_sign_ctx()</b> sign certificate requests and CRLs, respectively.</p> <h2>NOTES</h2>
<p><b>X509_sign_ctx()</b> is used where the default parameters for the corresponding public key and digest are not suitable. It can be used to sign keys using RSA-PSS for example.</p>
<p>For efficiency reasons and to work around ASN.1 encoding issues the encoding of the signed portion of a certificate, certificate request and CRL is cached internally. If the signed portion of the structure is modified the encoding is not always updated meaning a stale version is sometimes used. This is not normally a problem because modifying the signed portion will invalidate the signature and signing will always update the encoding.</p>
<p>When signing X509 certificates and certificate requests, any <b>empty</b> subjectKeyIdentifier (empty string) or authorityKeyIdentifier (empty sequence) extensions are flagged as an error and the signature operation fails.</p> <h2>RETURN VALUES</h2>
<p>All functions return the size of the signature in bytes for success and zero for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_new</b>(3), <b>X509_verify_cert</b>(3), <b>X509_verify</b>(3), <b>X509_REQ_verify_ex</b>(3), <b>X509_REQ_verify</b>(3), <b>X509_CRL_verify</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_sign()</b>, <b>X509_REQ_sign()</b> and <b>X509_CRL_sign()</b> functions are available in all versions of OpenSSL.</p>
<p>The <b>X509_sign_ctx()</b>, <b>X509_REQ_sign_ctx()</b> and <b>X509_CRL_sign_ctx()</b> functions were added in OpenSSL 1.0.1.</p>
<p>The <b>X509_ACERT_sign()</b> and <b>X509_ACERT_sign_ctx()</b> functions were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
