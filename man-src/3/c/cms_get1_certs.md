---
title: "CMS_get1_certs(3)"
name: "cms_get1_certs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_get1_certs/"
description: "CMS_add0_cert, CMS_add1_cert, CMS_get1_certs, CMS_add0_crl, CMS_add1_crl, CMS_get1_crls – CMS certificate and CRL utility functions"
---

<p>CMS_add0_cert, CMS_add1_cert, CMS_get1_certs, CMS_add0_crl, CMS_add1_crl, CMS_get1_crls – CMS certificate and CRL utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_add0_cert(CMS_ContentInfo *cms, X509 *cert);
 int CMS_add1_cert(CMS_ContentInfo *cms, X509 *cert);
 STACK_OF(X509) *CMS_get1_certs(CMS_ContentInfo *cms);
 int CMS_add0_crl(CMS_ContentInfo *cms, X509_CRL *crl);
 int CMS_add1_crl(CMS_ContentInfo *cms, X509_CRL *crl);
 STACK_OF(X509_CRL) *CMS_get1_crls(CMS_ContentInfo *cms);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_add0_cert()</b> and <b>CMS_add1_cert()</b> add certificate <i>cert</i> to <i>cms</i> unless it is already present. This is used by <b>CMS_sign_ex</b>(3) and <b>CMS_sign</b>(3) and may be used before calling <b>CMS_verify</b>(3) to help chain building in certificate validation. As the 0 implies, <b>CMS_add0_cert()</b> adds <i>cert</i> internally to <i>cms</i> and on success it must not be freed up by the caller. In contrast, the caller of <b>CMS_add1_cert()</b> must free <i>cert</i>. <i>cms</i> must be of type signed data or (authenticated) enveloped data. For signed data, such a certificate can be used when signing or verifying to fill in the signer certificate or to provide an extra CA certificate that may be needed for chain building in certificate validation.</p>
<p><b>CMS_get1_certs()</b> returns all certificates in <i>cms</i>.</p>
<p><b>CMS_add0_crl()</b> and <b>CMS_add1_crl()</b> add CRL <i>crl</i> to <i>cms</i>. <i>cms</i> must be of type signed data or (authenticated) enveloped data. For signed data, such a CRL may be used in certificate validation with <b>CMS_verify</b>(3). It may be given both for inclusion when signing a CMS message and when verifying a signed CMS message.</p>
<p><b>CMS_get1_crls()</b> returns all CRLs in <i>cms</i>.</p> <h2>NOTES</h2>
<p>The CMS_ContentInfo structure <i>cms</i> must be of type signed data or enveloped data or authenticated enveloped data or an error will be returned.</p>
<p>For signed data, certificates and CRLs are added to the <i>certificates</i> and <i>crls</i> fields of SignedData structure. For enveloped data they are added to <b>OriginatorInfo</b>.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_add0_cert()</b>, <b>CMS_add1_cert()</b> and <b>CMS_add0_crl()</b> and <b>CMS_add1_crl()</b> return 1 for success and 0 for failure.</p>
<p><b>CMS_get1_certs()</b> and <b>CMS_get1_crls()</b> return the STACK of certificates or CRLs or NULL if there are none or an error occurs. Besides out-of-memory, the only error which will occur in practice is if the <i>cms</i> type is invalid.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_sign_ex</b>(3), <b>CMS_verify</b>(3), <b>CMS_encrypt</b>(3)</p> <h2>HISTORY</h2>
<p><b>CMS_add0_cert()</b> and <b>CMS_add1_cert()</b> have been changed in OpenSSL 3.2 not to throw an error if a certificate to be added is already present.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
