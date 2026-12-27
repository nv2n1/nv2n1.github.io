---
title: "OSSL_CMP_MSG_get0_certreq_publickey(3)"
name: "ossl_cmp_msg_get0_certreq_publickey"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_msg_get0_certreq_publickey/"
description: "OSSL_CMP_MSG_get0_header, OSSL_CMP_MSG_get_bodytype, OSSL_CMP_MSG_get0_certreq_publickey, OSSL_CMP_MSG_update_transactionID, OSSL_CMP_MSG_update_recipNonce, OSSL_CMP_CTX_setup_CRM, OSSL_CMP_MSG_read, OSSL_CMP_MSG_write, d2i_OSSL_CMP_MSG_bio, i2d_OSSL_CMP_MSG_bio – function(s) manipulating CMP messages"
---

<p>OSSL_CMP_MSG_get0_header, OSSL_CMP_MSG_get_bodytype, OSSL_CMP_MSG_get0_certreq_publickey, OSSL_CMP_MSG_update_transactionID, OSSL_CMP_MSG_update_recipNonce, OSSL_CMP_CTX_setup_CRM, OSSL_CMP_MSG_read, OSSL_CMP_MSG_write, d2i_OSSL_CMP_MSG_bio, i2d_OSSL_CMP_MSG_bio - function(s) manipulating CMP messages</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;openssl/cmp.h&gt;
  OSSL_CMP_PKIHEADER *OSSL_CMP_MSG_get0_header(const OSSL_CMP_MSG *msg);
  int OSSL_CMP_MSG_get_bodytype(const OSSL_CMP_MSG *msg);
  X509_PUBKEY *OSSL_CMP_MSG_get0_certreq_publickey(const OSSL_CMP_MSG *msg);
  int OSSL_CMP_MSG_update_transactionID(OSSL_CMP_CTX *ctx, OSSL_CMP_MSG *msg);
  int OSSL_CMP_MSG_update_recipNonce(OSSL_CMP_CTX *ctx, OSSL_CMP_MSG *msg);
  OSSL_CRMF_MSG *OSSL_CMP_CTX_setup_CRM(OSSL_CMP_CTX *ctx, int for_KUR, int rid);
  OSSL_CMP_MSG *OSSL_CMP_MSG_read(const char *file, OSSL_LIB_CTX *libctx, const char *propq);
  int OSSL_CMP_MSG_write(const char *file, const OSSL_CMP_MSG *msg);
  OSSL_CMP_MSG *d2i_OSSL_CMP_MSG_bio(BIO *bio, OSSL_CMP_MSG **msg);
  int i2d_OSSL_CMP_MSG_bio(BIO *bio, const OSSL_CMP_MSG *msg);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CMP_MSG_get0_header()</b> returns the header of the given CMP message.</p>
<p><b>OSSL_CMP_MSG_get_bodytype()</b> returns the body type of the given CMP message.</p>
<p><b>OSSL_CMP_MSG_get0_certreq_publickey()</b> expects that <i>msg</i> is a certificate request message and returns the public key in its certificate template if present.</p>
<p><b>OSSL_CMP_MSG_update_transactionID()</b> updates the transactionID field in the header of the given message according to the CMP_CTX. If <i>ctx</i> does not contain a transaction ID, a fresh one is created before. The message gets re-protected (if protecting requests is required).</p>
<p><b>OSSL_CMP_MSG_update_recipNonce()</b> updates the recipNonce field in the header of the given message according to the CMP_CTX. The message gets re-protected (if protecting requests is required).</p>
<p><b>OSSL_CMP_CTX_setup_CRM()</b> creates a CRMF certificate request message from various information provided in the CMP context argument <i>ctx</i> for inclusion in a CMP request message based on details contained in <i>ctx</i>. The <i>rid</i> argument defines the request identifier to use, which typically is 0.</p>
<p>The subject DN included in the certificate template is the first available value of these:</p>
<dl> 
<dt>any subject name in <i>ctx</i> set via <b>OSSL_CMP_CTX_set1_subjectName</b>(3) - if it is the NULL-DN (i.e., any empty sequence of RDNs), no subject is included,</dt> 
 
<dt>the subject field of any PKCS#10 CSR set in <i>ctx</i> via <b>OSSL_CMP_CTX_set1_p10CSR</b>(3),</dt> 
 
<dt>the subject field of any reference certificate given in <i>ctx</i> (see <b>OSSL_CMP_CTX_set1_oldCert</b>(3)), but only if <i>for_KUR</i> is nonzero or the <i>ctx</i> does not include a Subject Alternative Name.</dt> 

</dl>
<p>The public key included is the first available value of these:</p>
<dl> 
<dt>the public key derived from any key set via <b>OSSL_CMP_CTX_set0_newPkey</b>(3),</dt> 
 
<dt>the public key of any PKCS#10 CSR given in <i>ctx</i>,</dt> 
 
<dt>the public key of any reference certificate given in <i>ctx</i> (see <b>OSSL_CMP_CTX_set1_oldCert</b>(3)),</dt> 
 
<dt>the public key derived from any client's private key set via <b>OSSL_CMP_CTX_set1_pkey</b>(3).</dt> 

</dl>
<p>The set of X.509 extensions to include is computed as follows. If a PKCS#10 CSR is present in <i>ctx</i>, default extensions are taken from there, otherwise the empty set is taken as the initial value. If there is a reference certificate in <i>ctx</i> and contains Subject Alternative Names (SANs) and <b>OSSL_CMP_OPT_SUBJECTALTNAME_NODEFAULT</b> is not set, these override any SANs from the PKCS#10 CSR. The extensions are further augmented or overridden by any extensions with the same OIDs included in the <i>ctx</i> via <b>OSSL_CMP_CTX_set0_reqExtensions</b>(3). The SANs are further overridden by any SANs included in <i>ctx</i> via <b>OSSL_CMP_CTX_push1_subjectAltName</b>(3). Finally, policies are overridden by any policies included in <i>ctx</i> via <b>OSSL_CMP_CTX_push0_policy</b>(3).</p>
<p><b>OSSL_CMP_CTX_setup_CRM()</b> also sets the sets the regToken control <b>oldCertID</b> for KUR messages using the issuer name and serial number of the reference certificate, if present.</p>
<p><b>OSSL_CMP_MSG_read()</b> loads a DER-encoded OSSL_CMP_MSG from <i>file</i>.</p>
<p><b>OSSL_CMP_MSG_write()</b> stores the given OSSL_CMP_MSG to <i>file</i> in DER encoding.</p>
<p><b>d2i_OSSL_CMP_MSG_bio()</b> parses an ASN.1-encoded OSSL_CMP_MSG from the BIO <i>bio</i>. It assigns a pointer to the new structure to <i>*msg</i> if <i>msg</i> is not NULL.</p>
<p><b>i2d_OSSL_CMP_MSG_bio()</b> writes the OSSL_CMP_MSG <i>msg</i> in ASN.1 encoding to BIO <i>bio</i>.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_MSG_get0_header()</b> returns the intended pointer value as described above or NULL if the respective entry does not exist and on error.</p>
<p><b>OSSL_CMP_MSG_get_bodytype()</b> returns the body type or -1 on error.</p>
<p><b>OSSL_CMP_MSG_get0_certreq_publickey()</b> returns a public key or NULL on error.</p>
<p><b>OSSL_CMP_CTX_setup_CRM()</b> returns a pointer to a <b>OSSL_CRMF_MSG</b> on success, NULL on error.</p>
<p><b>d2i_OSSL_CMP_MSG_bio()</b> returns the parsed message or NULL on error.</p>
<p><b>OSSL_CMP_MSG_read()</b> and <b>d2i_OSSL_CMP_MSG_bio()</b> return the parsed CMP message or NULL on error.</p>
<p><b>OSSL_CMP_MSG_write()</b> returns the number of bytes successfully encoded or a negative value if an error occurs.</p>
<p><b>i2d_OSSL_CMP_MSG_bio()</b>, <b>OSSL_CMP_MSG_update_transactionID()</b>, and <b>OSSL_CMP_MSG_update_recipNonce()</b> return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_CMP_CTX_set1_subjectName</b>(3), <b>OSSL_CMP_CTX_set1_p10CSR</b>(3), <b>OSSL_CMP_CTX_set1_oldCert</b>(3), <b>OSSL_CMP_CTX_set0_newPkey</b>(3), <b>OSSL_CMP_CTX_set1_pkey</b>(3), <b>OSSL_CMP_CTX_set0_reqExtensions</b>(3), <b>OSSL_CMP_CTX_push1_subjectAltName</b>(3), <b>OSSL_CMP_CTX_push0_policy</b>(3)</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p>
<p><b>OSSL_CMP_MSG_update_recipNonce()</b> was added in OpenSSL 3.0.9.</p>
<p><b>OSSL_CMP_MSG_get0_certreq_publickey()</b> was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
