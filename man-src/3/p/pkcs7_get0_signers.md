---
title: "PKCS7_get0_signers(3)"
name: "pkcs7_get0_signers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_get0_signers/"
description: "PKCS7_verify, PKCS7_dataVerify, PKCS7_get0_signers – verify a PKCS#7 signedData structure"
---

<p>PKCS7_verify, PKCS7_dataVerify, PKCS7_get0_signers – verify a PKCS#7 signedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int PKCS7_verify(PKCS7 *p7, const STACK_OF(X509) *certs, X509_STORE *store,
                  BIO *indata, BIO *out, int flags);
 int PKCS7_dataVerify(X509_STORE *cert_store, X509_STORE_CTX *ctx,
                  BIO *bio, PKCS7 *p7, PKCS7_SIGNER_INFO *si);
 STACK_OF(X509) *PKCS7_get0_signers(PKCS7 *p7, const STACK_OF(X509) *certs,
                                    int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_verify()</b> is very similar to <b>CMS_verify</b>(3). It verifies a PKCS#7 signedData structure given in <i>p7</i>. The optional <i>certs</i> parameter refers to a set of certificates in which to search for signer's certificates. It is also used as a source of untrusted intermediate CA certificates for chain building. <i>p7</i> may contain extra untrusted CA certificates that may be used for chain building as well as CRLs that may be used for certificate validation. <i>store</i> may be NULL or point to the trusted certificate store to use for chain verification. <i>indata</i> refers to the signed data if the content is detached from <i>p7</i>. Otherwise <i>indata</i> should be NULL, and then the signed data must be in <i>p7</i>. The content is written to the BIO <i>out</i> unless it is NULL. <i>flags</i> is an optional set of flags, which can be used to modify the operation.</p>
<p><b>PKCS7_get0_signers()</b> retrieves the signer certificates from <i>p7</i>, it does <b>not</b> check their validity or whether any signatures are valid. The <i>certs</i> and <i>flags</i> parameters have the same meanings as in <b>PKCS7_verify()</b>.</p>
<p><b>PKCS7_dataVerify()</b> operates in a similar fashion to PKCS7_verify, with a few notable exceptions:</p>
<dl> 
<dt>PKCS7_dataVerify does not support the passing of the <i>flags</i> parameter.</dt> 
 
<dt>PKCS7_dataVerify obtains its signer info from the passed in signer data via the <i>si</i> parameter, rather than parsing the signers from the PKCS7 object directly.</dt> 

</dl>
<p><b>PKCS7_dataVerify()</b> is available for backwards compatibility with older versions of OpenSSL, but it is generally recommended that users use the <b>PKCS7_verify()</b> API instead, as it offers greater flexibility in the verification process.</p> <h2>VERIFY PROCESS</h2>
<p>Normally the verify process proceeds as follows.</p>
<p>Initially some sanity checks are performed on <i>p7</i>. The type of <i>p7</i> must be SignedData. There must be at least one signature on the data and if the content is detached <i>indata</i> cannot be NULL. If the content is not detached and <i>indata</i> is not NULL then the structure has both embedded and external content. To treat this as an error, use the flag <b>PKCS7_NO_DUAL_CONTENT</b>. The default behavior allows this, for compatibility with older versions of OpenSSL.</p>
<p>An attempt is made to locate all the signer's certificates, first looking in the <i>certs</i> parameter (if it is not NULL). Then they are looked up in any certificates contained in the <i>p7</i> structure unless <b>PKCS7_NOINTERN</b> is set. If any signer's certificates cannot be located the operation fails.</p>
<p>Each signer's certificate is chain verified using the <b>smimesign</b> purpose and using the trusted certificate store <i>store</i> if supplied. Any internal certificates in the message, which may have been added using <b>PKCS7_add_certificate</b>(3), are used as untrusted CAs unless <b>PKCS7_NOCHAIN</b> is set. If CRL checking is enabled in <i>store</i> and <b>PKCS7_NOCRL</b> is not set, any internal CRLs, which may have been added using <b>PKCS7_add_crl</b>(3), are used in addition to attempting to look them up in <i>store</i>. If <i>store</i> is not NULL and any chain verify fails an error code is returned.</p>
<p>Finally the signed content is read (and written to <i>out</i> unless it is NULL) and the signature is checked.</p>
<p>If all signatures verify correctly then the function is successful.</p>
<p>Any of the following flags (ored together) can be passed in the <i>flags</i> parameter to change the default verify behaviour. Only the flag <b>PKCS7_NOINTERN</b> is meaningful to <b>PKCS7_get0_signers()</b>.</p>
<p>If <b>PKCS7_NOINTERN</b> is set the certificates in the message itself are not searched when locating the signer's certificates. This means that all the signer's certificates must be in the <i>certs</i> parameter.</p>
<p>If <b>PKCS7_NOCRL</b> is set and CRL checking is enabled in <i>store</i> then any CRLs in the message itself are ignored.</p>
<p>If the <b>PKCS7_TEXT</b> flag is set MIME headers for type &quot;text/plain&quot; are deleted from the content. If the content is not of type &quot;text/plain&quot; then an error is returned.</p>
<p>If <b>PKCS7_NOVERIFY</b> is set the signer's certificates are not chain verified.</p>
<p>If <b>PKCS7_NOCHAIN</b> is set then the certificates contained in the message are not used as untrusted CAs. This means that the whole verify chain (apart from the signer's certificates) must be contained in the trusted store.</p>
<p>If <b>PKCS7_NOSIGS</b> is set then the signatures on the data are not checked.</p> <h2>NOTES</h2>
<p>One application of <b>PKCS7_NOINTERN</b> is to only accept messages signed by a small number of certificates. The acceptable certificates would be passed in the <i>certs</i> parameter. In this case if the signer's certificate is not one of the certificates supplied in <i>certs</i> then the verify will fail because the signer cannot be found.</p>
<p>Care should be taken when modifying the default verify behaviour, for example setting &quot;PKCS7_NOVERIFY|PKCS7_NOSIGS&quot; will totally disable all verification and any signed message will be considered valid. This combination is however useful if one merely wishes to write the content to <i>out</i> and its validity is not considered important.</p>
<p>Chain verification should arguably be performed using the signing time rather than the current time. However, since the signing time is supplied by the signer it cannot be trusted without additional evidence (such as a trusted timestamp).</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_verify()</b> and <b>PKCS7_dataVerify()</b> return 1 for a successful verification and 0 if an error occurs.</p>
<p><b>PKCS7_get0_signers()</b> returns all signers or NULL if an error occurred.</p>
<p>The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>BUGS</h2>
<p>The trusted certificate store is not searched for the signer's certificates. This is primarily due to the inadequacies of the current <b>X509_STORE</b> functionality.</p>
<p>The lack of single pass processing means that the signed content must all be held in memory if it is not detached.</p> <h2>SEE ALSO</h2>
<p><b>CMS_verify</b>(3), <b>PKCS7_add_certificate</b>(3), <b>PKCS7_add_crl</b>(3), <b>ERR_get_error</b>(3), <b>PKCS7_sign</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
