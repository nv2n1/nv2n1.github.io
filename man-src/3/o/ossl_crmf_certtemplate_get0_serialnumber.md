---
title: "OSSL_CRMF_CERTTEMPLATE_get0_serialNumber(3)"
name: "ossl_crmf_certtemplate_get0_serialnumber"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_crmf_certtemplate_get0_serialnumber/"
description: "OSSL_CRMF_MSG_get0_tmpl, OSSL_CRMF_CERTTEMPLATE_get0_publicKey, OSSL_CRMF_CERTTEMPLATE_get0_subject, OSSL_CRMF_CERTTEMPLATE_get0_issuer, OSSL_CRMF_CERTTEMPLATE_get0_serialNumber, OSSL_CRMF_CERTTEMPLATE_get0_extensions, OSSL_CRMF_CERTID_get0_serialNumber, OSSL_CRMF_CERTID_get0_issuer, OSSL_CRMF_ENCRYPTEDKEY_get1_encCert, OSSL_CRMF_ENCRYPTEDKEY_get1_pkey, OSSL_CRMF_ENCRYPTEDKEY_init_envdata, OSSL_CRMF_ENCRYPTEDVALUE_decrypt, OSSL_CRMF_ENCRYPTEDVALUE_get1_encCert, OSSL_CRMF_MSG_get_certReqId, OSSL_CRMF_MSG_centralkeygen_requested – functions reading from CRMF CertReqMsg structures"
---

<p>OSSL_CRMF_MSG_get0_tmpl, OSSL_CRMF_CERTTEMPLATE_get0_publicKey, OSSL_CRMF_CERTTEMPLATE_get0_subject, OSSL_CRMF_CERTTEMPLATE_get0_issuer, OSSL_CRMF_CERTTEMPLATE_get0_serialNumber, OSSL_CRMF_CERTTEMPLATE_get0_extensions, OSSL_CRMF_CERTID_get0_serialNumber, OSSL_CRMF_CERTID_get0_issuer, OSSL_CRMF_ENCRYPTEDKEY_get1_encCert, OSSL_CRMF_ENCRYPTEDKEY_get1_pkey, OSSL_CRMF_ENCRYPTEDKEY_init_envdata, OSSL_CRMF_ENCRYPTEDVALUE_decrypt, OSSL_CRMF_ENCRYPTEDVALUE_get1_encCert, OSSL_CRMF_MSG_get_certReqId, OSSL_CRMF_MSG_centralkeygen_requested - functions reading from CRMF CertReqMsg structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crmf.h&gt;
 OSSL_CRMF_CERTTEMPLATE *OSSL_CRMF_MSG_get0_tmpl(const OSSL_CRMF_MSG *crm);
 X509_PUBKEY
 *OSSL_CRMF_CERTTEMPLATE_get0_publicKey(const OSSL_CRMF_CERTTEMPLATE *tmpl);
 const X509_NAME
 *OSSL_CRMF_CERTTEMPLATE_get0_subject(const OSSL_CRMF_CERTTEMPLATE *tmpl);
 const X509_NAME
 *OSSL_CRMF_CERTTEMPLATE_get0_issuer(const OSSL_CRMF_CERTTEMPLATE *tmpl);
 const ASN1_INTEGER
 *OSSL_CRMF_CERTTEMPLATE_get0_serialNumber(const OSSL_CRMF_CERTTEMPLATE *tmpl);
 X509_EXTENSIONS
 *OSSL_CRMF_CERTTEMPLATE_get0_extensions(const OSSL_CRMF_CERTTEMPLATE *tmpl);
 const ASN1_INTEGER
 *OSSL_CRMF_CERTID_get0_serialNumber(const OSSL_CRMF_CERTID *cid);
 const X509_NAME *OSSL_CRMF_CERTID_get0_issuer(const OSSL_CRMF_CERTID *cid);
 X509 *OSSL_CRMF_ENCRYPTEDKEY_get1_encCert(const OSSL_CRMF_ENCRYPTEDKEY *ecert,
                                           OSSL_LIB_CTX *libctx, const char *propq,
                                           EVP_PKEY *pkey, unsigned int flags);
 EVP_PKEY
 *OSSL_CRMF_ENCRYPTEDKEY_get1_pkey(OSSL_CRMF_ENCRYPTEDKEY *encryptedKey,
                                   X509_STORE *ts, STACK_OF(X509) *extra,
                                   EVP_PKEY *pkey, X509 *cert,
                                   ASN1_OCTET_STRING *secret,
                                   OSSL_LIB_CTX *libctx, const char *propq);
 OSSL_CRMF_ENCRYPTEDKEY
 *OSSL_CRMF_ENCRYPTEDKEY_init_envdata(CMS_EnvelopedData *envdata);
 unsigned char
 *OSSL_CRMF_ENCRYPTEDVALUE_decrypt(const OSSL_CRMF_ENCRYPTEDVALUE *enc,
                                   OSSL_LIB_CTX *libctx, const char *propq,
                                   EVP_PKEY *pkey, int *outlen);
 X509
 *OSSL_CRMF_ENCRYPTEDVALUE_get1_encCert(const OSSL_CRMF_ENCRYPTEDVALUE *ecert,
                                        OSSL_LIB_CTX *libctx, const char *propq,
                                        EVP_PKEY *pkey);
 int OSSL_CRMF_MSG_get_certReqId(const OSSL_CRMF_MSG *crm);
 int OSSL_CRMF_MSG_centralkeygen_requested(const OSSL_CRMF_MSG *crm,
                                           const X509_REQ *p10);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CRMF_MSG_get0_tmpl()</b> retrieves the certificate template of <i>crm</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_publicKey()</b> retrieves the public key of the given certificate template <i>tmpl</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_subject()</b> retrieves the subject name of the given certificate template <i>tmpl</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_issuer()</b> retrieves the issuer name of the given certificate template <i>tmpl</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_serialNumber()</b> retrieves the serialNumber of the given certificate template <i>tmpl</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_extensions()</b> retrieves the X.509 extensions of the given certificate template <i>tmpl</i>, or NULL if not present.</p>
<p>OSSL_CRMF_CERTID_get0_serialNumber retrieves the serialNumber of the given CertId <i>cid</i>.</p>
<p>OSSL_CRMF_CERTID_get0_issuer retrieves the issuer name of the given CertId <i>cid</i>, which must be of ASN.1 type GEN_DIRNAME.</p>
<p><b>OSSL_CRMF_ENCRYPTEDKEY_get1_encCert()</b> decrypts the certificate in the given encryptedKey <i>ecert</i>, using the private key <i>pkey</i>, library context <i>libctx</i> and property query string <i>propq</i> (see <b>OSSL_LIB_CTX</b>(3)). This is needed for the indirect POPO method as in RFC 9810 section 5.2.8.3.2. The function returns the decrypted certificate as a copy, leaving its ownership with the caller, who is responsible for freeing it.</p>
<p><b>OSSL_CRMF_ENCRYPTEDKEY_get1_pkey()</b> decrypts the private key in <i>encryptedKey</i>. If <i>encryptedKey</i> is not of type <b>OSSL_CRMF_ENCRYPTEDKEY_ENVELOPEDDATA</b>, decryption uses the private key <i>pkey</i>. The library context <i>libctx</i> and property query <i>propq</i> are taken into account as usual. The rest of this paragraph is relevant only if CMS support not disabled for the OpenSSL build and <i>encryptedKey</i> is of type case <b>OSSL_CRMF_ENCRYPTEDKEY_ENVELOPEDDATA</b>. Decryption uses the <i>secret</i> parameter if not NULL; otherwise uses the private key &lt;pkey&gt; and the certificate <i>cert</i> related to <i>pkey</i>, where <i>cert</i> is recommended to be given if available. On success, the function verifies the decrypted data as signed data, using the trust store <i>ts</i> and any untrusted certificates in <i>extra</i>. Doing so, it checks for the purpose &quot;CMP Key Generation Authority&quot; (cmKGA).</p>
<p><b>OSSL_CRMF_ENCRYPTEDKEY_init_envdata()</b> returns <i>OSSL_CRMF_ENCRYPTEDKEY</i>, initialized with the enveloped data <i>envdata</i>.</p>
<p><b>OSSL_CRMF_ENCRYPTEDVALUE_decrypt()</b> decrypts the encrypted value in the given encryptedValue <i>enc</i>, using the private key <i>pkey</i>, library context <i>libctx</i> and property query string <i>propq</i> (see <b>OSSL_LIB_CTX</b>(3)).</p>
<p><b>OSSL_CRMF_ENCRYPTEDVALUE_get1_encCert()</b> decrypts the certificate in the given encryptedValue <i>ecert</i>, using the private key <i>pkey</i>, library context <i>libctx</i> and property query string <i>propq</i> (see <b>OSSL_LIB_CTX</b>(3)). This is needed for the indirect POPO method as in RFC 9810 section 5.2.8.3.2. The function returns the decrypted certificate as a copy, leaving its ownership with the caller, who is responsible for freeing it.</p>
<p><b>OSSL_CRMF_MSG_get_certReqId()</b> retrieves the certReqId of <i>crm</i>.</p>
<p><b>OSSL_CRMF_MSG_centralkeygen_requested()</b> returns 1 if central key generation is requested i.e., the public key in the certificate request (<i>crm</i> is taken if it is non-NULL, otherwise <i>p10</i>) is NULL or has an empty key value (with length zero). In case <i>crm</i> is non-NULL, this is checked for consistency with its <b>popo</b> field (must be NULL if and only if central key generation is requested). Otherwise it returns 0, and on error a negative value.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CRMF_MSG_get_certReqId()</b> returns the certificate request ID as a nonnegative integer or -1 on error.</p>
<p><b>OSSL_CRMF_MSG_centralkeygen_requested()</b> returns 1 if central key generation is requested, 0 if it is not requested, and a negative value on error.</p>
<p>All other functions return a pointer with the intended result or NULL on error.</p> <h2>SEE ALSO</h2>
<p>RFC 4211</p> <h2>HISTORY</h2>
<p>The OpenSSL CRMF support was added in OpenSSL 3.0.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_get0_publicKey()</b> was added in OpenSSL 3.2.</p>
<p><b>OSSL_CRMF_ENCRYPTEDKEY_get1_encCert()</b>, <b>OSSL_CRMF_ENCRYPTEDKEY_get1_pkey()</b>, <b>OSSL_CRMF_ENCRYPTEDKEY_init_envdata()</b>, <b>OSSL_CRMF_ENCRYPTEDVALUE_decrypt()</b> and <b>OSSL_CRMF_MSG_centralkeygen_requested()</b> were added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
