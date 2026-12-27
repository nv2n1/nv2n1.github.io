---
title: "CMS_RecipientInfo_kari_set0_pkey_and_peer(3)"
name: "cms_recipientinfo_kari_set0_pkey_and_peer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_recipientinfo_kari_set0_pkey_and_peer/"
description: "CMS_get0_RecipientInfos, CMS_RecipientInfo_type, CMS_RecipientInfo_ktri_get0_signer_id, CMS_RecipientInfo_ktri_cert_cmp, CMS_RecipientInfo_set0_pkey, CMS_RecipientInfo_kekri_get0_id, CMS_RecipientInfo_kari_set0_pkey_and_peer, CMS_RecipientInfo_kari_set0_pkey, CMS_RecipientInfo_kari_get0_ctx, CMS_RecipientInfo_kekri_id_cmp, CMS_RecipientInfo_set0_key, CMS_RecipientInfo_kemri_cert_cmp, CMS_RecipientInfo_kemri_set0_pkey, CMS_RecipientInfo_kemri_get0_ctx, CMS_RecipientInfo_kemri_get0_kdf_alg, CMS_RecipientInfo_kemri_set_ukm, CMS_RecipientInfo_decrypt, CMS_RecipientInfo_encrypt – CMS envelopedData RecipientInfo routines"
---

<p>CMS_get0_RecipientInfos, CMS_RecipientInfo_type, CMS_RecipientInfo_ktri_get0_signer_id, CMS_RecipientInfo_ktri_cert_cmp, CMS_RecipientInfo_set0_pkey, CMS_RecipientInfo_kekri_get0_id, CMS_RecipientInfo_kari_set0_pkey_and_peer, CMS_RecipientInfo_kari_set0_pkey, CMS_RecipientInfo_kari_get0_ctx, CMS_RecipientInfo_kekri_id_cmp, CMS_RecipientInfo_set0_key, CMS_RecipientInfo_kemri_cert_cmp, CMS_RecipientInfo_kemri_set0_pkey, CMS_RecipientInfo_kemri_get0_ctx, CMS_RecipientInfo_kemri_get0_kdf_alg, CMS_RecipientInfo_kemri_set_ukm, CMS_RecipientInfo_decrypt, CMS_RecipientInfo_encrypt - CMS envelopedData RecipientInfo routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 STACK_OF(CMS_RecipientInfo) *CMS_get0_RecipientInfos(CMS_ContentInfo *cms);
 int CMS_RecipientInfo_type(CMS_RecipientInfo *ri);
 int CMS_RecipientInfo_ktri_get0_signer_id(CMS_RecipientInfo *ri,
                                           ASN1_OCTET_STRING **keyid,
                                           X509_NAME **issuer,
                                           ASN1_INTEGER **sno);
 int CMS_RecipientInfo_ktri_cert_cmp(CMS_RecipientInfo *ri, X509 *cert);
 int CMS_RecipientInfo_set0_pkey(CMS_RecipientInfo *ri, EVP_PKEY *pkey);
 int CMS_RecipientInfo_kari_set0_pkey_and_peer(CMS_RecipientInfo *ri,
                                               EVP_PKEY *pk, X509 *peer);
 int CMS_RecipientInfo_kari_set0_pkey(CMS_RecipientInfo *ri, EVP_PKEY *pk);
 EVP_CIPHER_CTX *CMS_RecipientInfo_kari_get0_ctx(CMS_RecipientInfo *ri);
 int CMS_RecipientInfo_kekri_get0_id(CMS_RecipientInfo *ri, X509_ALGOR **palg,
                                     ASN1_OCTET_STRING **pid,
                                     ASN1_GENERALIZEDTIME **pdate,
                                     ASN1_OBJECT **potherid,
                                     ASN1_TYPE **pothertype);
 int CMS_RecipientInfo_kekri_id_cmp(CMS_RecipientInfo *ri,
                                    const unsigned char *id, size_t idlen);
 int CMS_RecipientInfo_set0_key(CMS_RecipientInfo *ri,
                                unsigned char *key, size_t keylen);
 int CMS_RecipientInfo_kemri_cert_cmp(CMS_RecipientInfo *ri, X509 *cert);
 int CMS_RecipientInfo_kemri_set0_pkey(CMS_RecipientInfo *ri, EVP_PKEY *pk);
 EVP_CIPHER_CTX *CMS_RecipientInfo_kemri_get0_ctx(CMS_RecipientInfo *ri);
 X509_ALGOR *CMS_RecipientInfo_kemri_get0_kdf_alg(CMS_RecipientInfo *ri);
 int CMS_RecipientInfo_kemri_set_ukm(CMS_RecipientInfo *ri,
                                     const unsigned char *ukm,
                                     int ukmLength);
 int CMS_RecipientInfo_decrypt(CMS_ContentInfo *cms, CMS_RecipientInfo *ri);
 int CMS_RecipientInfo_encrypt(CMS_ContentInfo *cms, CMS_RecipientInfo *ri);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>CMS_get0_RecipientInfos()</b> returns all the CMS_RecipientInfo structures associated with a CMS EnvelopedData structure.</p>
<p><b>CMS_RecipientInfo_type()</b> returns the type of CMS_RecipientInfo structure <b>ri</b>. It will currently return CMS_RECIPINFO_TRANS, CMS_RECIPINFO_AGREE, CMS_RECIPINFO_KEK, CMS_RECIPINFO_PASS, CMS_RECIPINFO_KEM, or CMS_RECIPINFO_OTHER.</p>
<p><b>CMS_RecipientInfo_ktri_get0_signer_id()</b> retrieves the certificate recipient identifier associated with a specific CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_TRANS. Either the keyidentifier will be set in <b>keyid</b> or <b>both</b> issuer name and serial number in <b>issuer</b> and <b>sno</b>.</p>
<p><b>CMS_RecipientInfo_ktri_cert_cmp()</b> compares the certificate <b>cert</b> against the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_TRANS. It returns zero if the comparison is successful and non zero if not.</p>
<p><b>CMS_RecipientInfo_set0_pkey()</b> associates the private key <b>pkey</b> with the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_TRANS.</p>
<p><b>CMS_RecipientInfo_kari_set0_pkey_and_peer()</b> associates the private key <b>pkey</b> and peer certificate <b>peer</b> with the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_AGREE.</p>
<p><b>CMS_RecipientInfo_kari_set0_pkey()</b> associates the private key <b>pkey</b> with the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_AGREE.</p>
<p><b>CMS_RecipientInfo_kari_get0_ctx()</b> returns the EVP_CIPHER_CTX for the key encryption key, allowing the caller to specify the key wrap cipher. The CMS_RecipientInfo structure <b>ri</b> must be of type CMS_RECIPINFO_AGREE.</p>
<p><b>CMS_RecipientInfo_kekri_get0_id()</b> retrieves the key information from the CMS_RecipientInfo structure <b>ri</b> which must be of type CMS_RECIPINFO_KEK. Any of the remaining parameters can be NULL if the application is not interested in the value of a field. Where a field is optional and absent NULL will be written to the corresponding parameter. The keyEncryptionAlgorithm field is written to <b>palg</b>, the <b>keyIdentifier</b> field is written to <b>pid</b>, the <b>date</b> field if present is written to <b>pdate</b>, if the <b>other</b> field is present the components <b>keyAttrId</b> and <b>keyAttr</b> are written to parameters <b>potherid</b> and <b>pothertype</b>.</p>
<p><b>CMS_RecipientInfo_kekri_id_cmp()</b> compares the ID in the <b>id</b> and <b>idlen</b> parameters against the <b>keyIdentifier</b> CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_KEK. It returns zero if the comparison is successful and non zero if not.</p>
<p><b>CMS_RecipientInfo_set0_key()</b> associates the symmetric key <b>key</b> of length <b>keylen</b> with the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_KEK.</p>
<p><b>CMS_RecipientInfo_kemri_cert_cmp()</b> compares the certificate <b>cert</b> against the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_KEM. It returns zero if the comparison is successful and non zero if not.</p>
<p><b>CMS_RecipientInfo_kemri_set0_pkey()</b> associates the private key <b>pkey</b> with the CMS_RecipientInfo structure <b>ri</b>, which must be of type CMS_RECIPINFO_KEM.</p>
<p><b>CMS_RecipientInfo_kemri_get0_ctx()</b> returns the EVP_CIPHER_CTX for the key encryption key, allowing the caller to specify the key wrap cipher. The CMS_RecipientInfo structure <b>ri</b> must be of type CMS_RECIPINFO_KEM.</p>
<p><b>CMS_RecipientInfo_kemri_get0_kdf_alg()</b> returns the X509_ALGOR for the RecipientInfo's KDF, allowing the caller to specify the KDF algorithm. The CMS_RecipientInfo structure <b>ri</b> must be of type CMS_RECIPINFO_KEM. If the caller doesn't specify a KDF algorithm, <b>HKDF-SHA256</b> will be used.</p>
<p><b>CMS_RecipientInfo_kemri_set_ukm()</b> sets the RecipientInfo's optional user keying material (UKM). The UKM is encoded, along with other information, into the <b>OSSL_KDF_PARAM_INFO</b> parameter of the RecipientInfo's KDF. The CMS_RecipientInfo structure <b>ri</b> must be of type CMS_RECIPINFO_KEM.</p>
<p><b>CMS_RecipientInfo_decrypt()</b> attempts to decrypt CMS_RecipientInfo structure <b>ri</b> in structure <b>cms</b>. A key must have been associated with the structure first.</p>
<p><b>CMS_RecipientInfo_encrypt()</b> attempts to encrypt CMS_RecipientInfo structure <b>ri</b> in structure <b>cms</b>. A key must have been associated with the structure first and the content encryption key must be available: for example by a previous call to <b>CMS_RecipientInfo_decrypt()</b>.</p> <h2>NOTES</h2>
<p>The main purpose of these functions is to enable an application to lookup recipient keys using any appropriate technique when the simpler method of <b>CMS_decrypt()</b> is not appropriate.</p>
<p>In typical usage and application will retrieve all CMS_RecipientInfo structures using <b>CMS_get0_RecipientInfos()</b> and check the type of each using <b>CMS_RecipientInfo_type()</b>. Depending on the type the CMS_RecipientInfo structure can be ignored or its key identifier data retrieved using an appropriate function. Then if the corresponding secret or private key can be obtained by any appropriate means it can then associated with the structure and <b>CMS_RecipientInfo_decrypt()</b> called. If successful <b>CMS_decrypt()</b> can be called with a NULL key to decrypt the enveloped content.</p>
<p>The <b>CMS_RecipientInfo_encrypt()</b> can be used to add a new recipient to an existing enveloped data structure. Typically an application will first decrypt an appropriate CMS_RecipientInfo structure to make the content encrypt key available, it will then add a new recipient using a function such as <b>CMS_add1_recipient_cert()</b> and finally encrypt the content encryption key using <b>CMS_RecipientInfo_encrypt()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_get0_RecipientInfos()</b> returns all CMS_RecipientInfo structures, or NULL if an error occurs.</p>
<p><b>CMS_RecipientInfo_ktri_get0_signer_id()</b>, <b>CMS_RecipientInfo_set0_pkey()</b>, <b>CMS_RecipientInfo_kekri_get0_id()</b>, <b>CMS_RecipientInfo_set0_key()</b>, <b>CMS_RecipientInfo_kemri_set0_pkey()</b>, <b>CMS_RecipientInfo_kemri_set_ukm()</b>, <b>CMS_RecipientInfo_decrypt()</b> and <b>CMS_RecipientInfo_encrypt()</b> return 1 for success or 0 if an error occurs.</p>
<p><b>CMS_RecipientInfo_ktri_cert_cmp()</b>, <b>CMS_RecipientInfo_kemri_cert_cmp()</b> and <b>CMS_RecipientInfo_kekri_cmp()</b> return 0 for a successful comparison and non zero otherwise.</p>
<p><b>CMS_RecipientInfo_kemri_get0_ctx()</b> and CMS_RecipientInfo_kari_get0_ctx return the RecipientInfo's EVP_CIPHER_CTX or NULL if an error occurred.</p>
<p><b>CMS_RecipientInfo_kemri_get0_kdf_alg()</b> returns the RecipientInfo's KDF's X509_ALGOR or NULL if an error occurred.</p>
<p>Any error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p><b>CMS_RecipientInfo_kari_set0_pkey_and_peer</b> and <b>CMS_RecipientInfo_kari_set0_pkey</b> were added in OpenSSL 3.0.</p>
<p><b>CMS_RecipientInfo_kemri_cert_cmp</b>, <b>CMS_RecipientInfo_kemri_set0_pkey</b>, <b>CMS_RecipientInfo_kemri_get0_ctx</b>, <b>CMS_RecipientInfo_kemri_get0_kdf_alg</b> and <b>CMS_RecipientInfo_kemri_set_ukm</b> were added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
