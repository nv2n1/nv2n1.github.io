---
title: "CMS_SignerInfo_set1_signer_cert(3)"
name: "cms_signerinfo_set1_signer_cert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_signerinfo_set1_signer_cert/"
description: "CMS_SignerInfo_set1_signer_cert, CMS_get0_SignerInfos, CMS_SignerInfo_get0_signer_id, CMS_SignerInfo_get0_signature, CMS_SignerInfo_cert_cmp – CMS signedData signer functions"
---

<p>CMS_SignerInfo_set1_signer_cert, CMS_get0_SignerInfos, CMS_SignerInfo_get0_signer_id, CMS_SignerInfo_get0_signature, CMS_SignerInfo_cert_cmp – CMS signedData signer functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 STACK_OF(CMS_SignerInfo) *CMS_get0_SignerInfos(CMS_ContentInfo *cms);
 int CMS_SignerInfo_get0_signer_id(CMS_SignerInfo *si, ASN1_OCTET_STRING **keyid,
                                   X509_NAME **issuer, ASN1_INTEGER **sno);
 ASN1_OCTET_STRING *CMS_SignerInfo_get0_signature(CMS_SignerInfo *si);
 int CMS_SignerInfo_cert_cmp(CMS_SignerInfo *si, X509 *cert);
 void CMS_SignerInfo_set1_signer_cert(CMS_SignerInfo *si, X509 *signer);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>CMS_get0_SignerInfos()</b> returns all the CMS_SignerInfo structures associated with a CMS signedData structure.</p>
<p><b>CMS_SignerInfo_get0_signer_id()</b> retrieves the certificate signer identifier associated with a specific CMS_SignerInfo structure <b>si</b>. Either the keyidentifier will be set in <b>keyid</b> or <b>both</b> issuer name and serial number in <b>issuer</b> and <b>sno</b>.</p>
<p><b>CMS_SignerInfo_get0_signature()</b> retrieves the signature associated with <b>si</b> in a pointer to an ASN1_OCTET_STRING structure. This pointer returned corresponds to the internal signature value if <b>si</b> so it may be read or modified.</p>
<p><b>CMS_SignerInfo_cert_cmp()</b> compares the certificate <b>cert</b> against the signer identifier <b>si</b>. It returns zero if the comparison is successful and non zero if not.</p>
<p><b>CMS_SignerInfo_set1_signer_cert()</b> sets the signer's certificate of <b>si</b> to <b>signer</b>.</p> <h2>NOTES</h2>
<p>The main purpose of these functions is to enable an application to lookup signers certificates using any appropriate technique when the simpler method of <b>CMS_verify()</b> is not appropriate.</p>
<p>In typical usage and application will retrieve all CMS_SignerInfo structures using <b>CMS_get0_SignerInfo()</b> and retrieve the identifier information using CMS. It will then obtain the signer certificate by some unspecified means (or return and error if it cannot be found) and set it using <b>CMS_SignerInfo_set1_signer_cert()</b>.</p>
<p>Once all signer certificates have been set <b>CMS_verify()</b> can be used.</p>
<p>Although <b>CMS_get0_SignerInfos()</b> can return NULL if an error occurs <b>or</b> if there are no signers this is not a problem in practice because the only error which can occur is if the <b>cms</b> structure is not of type signedData due to application error.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_get0_SignerInfos()</b> returns all CMS_SignerInfo structures, or NULL there are no signers or an error occurs.</p>
<p><b>CMS_SignerInfo_get0_signer_id()</b> returns 1 for success and 0 for failure.</p>
<p><b>CMS_SignerInfo_cert_cmp()</b> returns 0 for a successful comparison and non zero otherwise.</p>
<p><b>CMS_SignerInfo_set1_signer_cert()</b> does not return a value.</p>
<p>Any error can be obtained from <b>ERR_get_error</b>(3)</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_verify</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
