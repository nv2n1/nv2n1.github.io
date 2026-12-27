---
title: "OCSP_id_issuer_cmp(3)"
name: "ocsp_id_issuer_cmp"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsp_id_issuer_cmp/"
description: "OCSP_cert_to_id, OCSP_cert_id_new, OCSP_CERTID_free, OCSP_id_issuer_cmp, OCSP_id_cmp, OCSP_id_get0_info – OCSP certificate ID utility functions"
---

<p>OCSP_cert_to_id, OCSP_cert_id_new, OCSP_CERTID_free, OCSP_id_issuer_cmp, OCSP_id_cmp, OCSP_id_get0_info – OCSP certificate ID utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ocsp.h&gt;
 OCSP_CERTID *OCSP_cert_to_id(const EVP_MD *dgst,
                              X509 *subject, X509 *issuer);
 OCSP_CERTID *OCSP_cert_id_new(const EVP_MD *dgst,
                               X509_NAME *issuerName,
                               ASN1_BIT_STRING *issuerKey,
                               ASN1_INTEGER *serialNumber);
 void OCSP_CERTID_free(OCSP_CERTID *id);
 int OCSP_id_issuer_cmp(const OCSP_CERTID *a, const OCSP_CERTID *b);
 int OCSP_id_cmp(const OCSP_CERTID *a, const OCSP_CERTID *b);
 int OCSP_id_get0_info(ASN1_OCTET_STRING **piNameHash, ASN1_OBJECT **pmd,
                       ASN1_OCTET_STRING **pikeyHash,
                       ASN1_INTEGER **pserial, OCSP_CERTID *cid);</code></pre><h2>DESCRIPTION</h2>
<p><b>OCSP_cert_to_id()</b> creates and returns a new <b>OCSP_CERTID</b> structure using message digest <b>dgst</b> for certificate <b>subject</b> with issuer <b>issuer</b>. If <b>dgst</b> is <b>NULL</b> then SHA1 is used.</p>
<p><b>OCSP_cert_id_new()</b> creates and returns a new <b>OCSP_CERTID</b> using <b>dgst</b> and issuer name <b>issuerName</b>, issuer key hash <b>issuerKey</b> and serial number <b>serialNumber</b>.</p>
<p><b>OCSP_CERTID_free()</b> frees up <b>id</b>. If the argument is NULL, nothing is done.</p>
<p><b>OCSP_id_cmp()</b> compares <b>OCSP_CERTID</b> <b>a</b> and <b>b</b>.</p>
<p><b>OCSP_id_issuer_cmp()</b> compares only the issuer name of <b>OCSP_CERTID</b> <b>a</b> and <b>b</b>.</p>
<p><b>OCSP_id_get0_info()</b> returns the issuer name hash, hash OID, issuer key hash and serial number contained in <b>cid</b>. If any of the values are not required the corresponding parameter can be set to <b>NULL</b>.</p> <h2>RETURN VALUES</h2>
<p><b>OCSP_cert_to_id()</b> and <b>OCSP_cert_id_new()</b> return either a pointer to a valid <b>OCSP_CERTID</b> structure or <b>NULL</b> if an error occurred.</p>
<p><b>OCSP_id_cmp()</b> and <b>OCSP_id_issuer_cmp()</b> returns zero for a match and nonzero otherwise.</p>
<p><b>OCSP_CERTID_free()</b> does not return a value.</p>
<p><b>OCSP_id_get0_info()</b> returns 1 for success and 0 for failure.</p> <h2>NOTES</h2>
<p>OCSP clients will typically only use <b>OCSP_cert_to_id()</b> or <b>OCSP_cert_id_new()</b>: the other functions are used by responder applications.</p>
<p>The values returned by <b>OCSP_id_get0_info()</b> are internal pointers and <b>MUST</b> <b>NOT</b> be freed up by an application: they will be freed when the corresponding <b>OCSP_CERTID</b> structure is freed.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>OCSP_request_add1_nonce</b>(3), <b>OCSP_REQUEST_new</b>(3), <b>OCSP_resp_find_status</b>(3), <b>OCSP_response_status</b>(3), <b>OCSP_sendreq_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
