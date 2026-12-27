---
title: "PKCS7_add_certificate(3)"
name: "pkcs7_add_certificate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_add_certificate/"
description: "PKCS7_sign_add_signer, PKCS7_add_certificate, PKCS7_add_crl – add information to PKCS7 structure"
---

<p>PKCS7_sign_add_signer, PKCS7_add_certificate, PKCS7_add_crl – add information to PKCS7 structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 PKCS7_SIGNER_INFO *PKCS7_sign_add_signer(PKCS7 *p7, X509 *signcert,
                                          EVP_PKEY *pkey, const EVP_MD *md, int flags);
 int PKCS7_add_certificate(PKCS7 *p7, X509 *cert);
 int PKCS7_add_crl(PKCS7 *p7, X509_CRL *crl);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_sign_add_signer()</b> adds a signer with certificate <i>signcert</i> and private key <i>pkey</i> using message digest <i>md</i> to a PKCS7 signed data structure <i>p7</i>.</p>
<p>The <b>PKCS7</b> structure should be obtained from an initial call to <b>PKCS7_sign()</b> with the flag <b>PKCS7_PARTIAL</b> set or in the case or re-signing a valid PKCS#7 signed data structure.</p>
<p>If the <i>md</i> parameter is NULL then the default digest for the public key algorithm will be used.</p>
<p>Unless the <b>PKCS7_REUSE_DIGEST</b> flag is set the returned <b>PKCS7</b> structure is not complete and must be finalized either by streaming (if applicable) or a call to <b>PKCS7_final()</b>.</p> <h2>NOTES</h2>
<p>The main purpose of this function is to provide finer control over a PKCS#7 signed data structure where the simpler <b>PKCS7_sign()</b> function defaults are not appropriate. For example if multiple signers or non default digest algorithms are needed.</p>
<p>Any of the following flags (ored together) can be passed in the <i>flags</i> parameter.</p>
<p>If <b>PKCS7_REUSE_DIGEST</b> is set then an attempt is made to copy the content digest value from the <b>PKCS7</b> structure: to add a signer to an existing structure. An error occurs if a matching digest value cannot be found to copy. The returned <b>PKCS7</b> structure will be valid and finalized when this flag is set.</p>
<p>If <b>PKCS7_PARTIAL</b> is set in addition to <b>PKCS7_REUSE_DIGEST</b> then the <b>PKCS7_SIGNER_INO</b> structure will not be finalized so additional attributes can be added. In this case an explicit call to <b>PKCS7_SIGNER_INFO_sign()</b> is needed to finalize it.</p>
<p>If <b>PKCS7_NOCERTS</b> is set the signer's certificate will not be included in the <b>PKCS7</b> structure, the signer's certificate must still be supplied in the <i>signcert</i> parameter though. This can reduce the size of the signature if the signers certificate can be obtained by other means: for example a previously signed message.</p>
<p>The signedData structure includes several PKCS#7 authenticatedAttributes including the signing time, the PKCS#7 content type and the supported list of ciphers in an SMIMECapabilities attribute. If <b>PKCS7_NOATTR</b> is set then no authenticatedAttributes will be used. If <b>PKCS7_NOSMIMECAP</b> is set then just the SMIMECapabilities are omitted.</p>
<p>If present the SMIMECapabilities attribute indicates support for the following algorithms: triple DES, 128 bit RC2, 64 bit RC2, DES and 40 bit RC2. If any of these algorithms is disabled then it will not be included.</p>
<p><b>PKCS7_sign_add_signers()</b> returns an internal pointer to the <b>PKCS7_SIGNER_INFO</b> structure just added, which can be used to set additional attributes before it is finalized.</p>
<p><b>PKCS7_add_certificate()</b> adds to the <b>PKCS7</b> structure <i>p7</i> the certificate <i>cert</i>, which may be an end-entity (signer) certificate or a CA certificate useful for chain building. This is done internally by <b>PKCS7_sign_ex</b>(3) and similar signing functions. It may have to be used before calling <b>PKCS7_verify</b>(3) in order to provide any missing certificate(s) needed for verification.</p>
<p><b>PKCS7_add_crl()</b> adds the CRL <i>crl</i> to the <b>PKCS7</b> structure <i>p7</i>. This may be called to provide certificate status information to be included when signing or to use when verifying the <b>PKCS7</b> structure.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_sign_add_signers()</b> returns an internal pointer to the <b>PKCS7_SIGNER_INFO</b> structure just added or NULL if an error occurs.</p>
<p><b>PKCS7_add_certificate()</b> and <b>PKCS7_add_crl()</b> return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_sign_ex</b>(3), <b>PKCS7_final</b>(3), <b>PKCS7_verify</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>PPKCS7_sign_add_signer()</b> function was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
