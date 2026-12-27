---
title: "OSSL_CMP_ITAV_new0_certReqTemplate(3)"
name: "ossl_cmp_itav_new0_certreqtemplate"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_itav_new0_certreqtemplate/"
description: "OSSL_CMP_ITAV_new_caCerts, OSSL_CMP_ITAV_get0_caCerts, OSSL_CMP_ITAV_new_rootCaCert, OSSL_CMP_ITAV_get0_rootCaCert, OSSL_CMP_ITAV_new_rootCaKeyUpdate, OSSL_CMP_ITAV_get0_rootCaKeyUpdate, OSSL_CMP_CRLSTATUS_new1, OSSL_CMP_CRLSTATUS_create, OSSL_CMP_CRLSTATUS_get0, OSSL_CMP_ITAV_new0_crlStatusList, OSSL_CMP_ITAV_get0_crlStatusList, OSSL_CMP_ITAV_new_crls, OSSL_CMP_ITAV_get0_crls, OSSL_CMP_ITAV_new0_certReqTemplate, OSSL_CMP_ITAV_get1_certReqTemplate – CMP utility functions for handling specific genm and genp messages"
---

<p>OSSL_CMP_ITAV_new_caCerts, OSSL_CMP_ITAV_get0_caCerts, OSSL_CMP_ITAV_new_rootCaCert, OSSL_CMP_ITAV_get0_rootCaCert, OSSL_CMP_ITAV_new_rootCaKeyUpdate, OSSL_CMP_ITAV_get0_rootCaKeyUpdate, OSSL_CMP_CRLSTATUS_new1, OSSL_CMP_CRLSTATUS_create, OSSL_CMP_CRLSTATUS_get0, OSSL_CMP_ITAV_new0_crlStatusList, OSSL_CMP_ITAV_get0_crlStatusList, OSSL_CMP_ITAV_new_crls, OSSL_CMP_ITAV_get0_crls, OSSL_CMP_ITAV_new0_certReqTemplate, OSSL_CMP_ITAV_get1_certReqTemplate - CMP utility functions for handling specific genm and genp messages</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 OSSL_CMP_ITAV *OSSL_CMP_ITAV_new_caCerts(const STACK_OF(X509) *caCerts);
 int OSSL_CMP_ITAV_get0_caCerts(const OSSL_CMP_ITAV *itav, STACK_OF(X509) **out);
 OSSL_CMP_ITAV *OSSL_CMP_ITAV_new_rootCaCert(const X509 *rootCaCert);
 int OSSL_CMP_ITAV_get0_rootCaCert(const OSSL_CMP_ITAV *itav, X509 **out);
 OSSL_CMP_ITAV *OSSL_CMP_ITAV_new_rootCaKeyUpdate(const X509 *newWithNew,
                                                  const X509 *newWithOld,
                                                  const X509 *oldWithNew);
 int OSSL_CMP_ITAV_get0_rootCaKeyUpdate(const OSSL_CMP_ITAV *itav,
                                        X509 **newWithNew,
                                        X509 **newWithOld,
                                        X509 **oldWithNew);
 OSSL_CMP_CRLSTATUS *OSSL_CMP_CRLSTATUS_new1(const DIST_POINT_NAME *dpn,
                                             const GENERAL_NAMES *issuer,
                                             const ASN1_TIME *thisUpdate);
 OSSL_CMP_CRLSTATUS *OSSL_CMP_CRLSTATUS_create(const X509_CRL *crl,
                                               const X509 *cert, int only_DN);
 int OSSL_CMP_CRLSTATUS_get0(const OSSL_CMP_CRLSTATUS *crlstatus,
                             DIST_POINT_NAME **dpn, GENERAL_NAMES **issuer,
                             ASN1_TIME **thisUpdate);
 OSSL_CMP_ITAV
 *OSSL_CMP_ITAV_new0_crlStatusList(STACK_OF(OSSL_CMP_CRLSTATUS) *crlStatusList);
 int OSSL_CMP_ITAV_get0_crlStatusList(const OSSL_CMP_ITAV *itav,
                                      STACK_OF(OSSL_CMP_CRLSTATUS) **out);
 OSSL_CMP_ITAV *OSSL_CMP_ITAV_new_crls(const X509_CRL *crl);
 int OSSL_CMP_ITAV_get0_crls(const OSSL_CMP_ITAV *itav, STACK_OF(X509_CRL) **out);
 OSSL_CMP_ITAV
 *OSSL_CMP_ITAV_new0_certReqTemplate(OSSL_CRMF_CERTTEMPLATE *certTemplate,
                                     OSSL_CMP_ATAVS *keySpec);
 int OSSL_CMP_ITAV_get1_certReqTemplate(const OSSL_CMP_ITAV *itav,
                                        OSSL_CRMF_CERTTEMPLATE **certTemplate,
                                        OSSL_CMP_ATAVS **keySpec);</code></pre><h2>DESCRIPTION</h2>
<p>ITAV is short for InfoTypeAndValue.</p>
<p><b>OSSL_CMP_ITAV_new_caCerts()</b> creates an <b>OSSL_CMP_ITAV</b> structure of type <b>caCerts</b> and fills it with a copy of the provided list of certificates. The <i>caCerts</i> argument may be NULL or contain any number of certificates.</p>
<p><b>OSSL_CMP_ITAV_get0_caCerts()</b> requires that <i>itav</i> has type <b>caCerts</b>. It assigns NULL to <i>*out</i> if there are no CA certificates in <i>itav</i>, otherwise the internal pointer of type <b>STACK_OF(X509)</b> with the certificates present.</p>
<p><b>OSSL_CMP_ITAV_new_rootCaCert()</b> creates a new <b>OSSL_CMP_ITAV</b> structure of type <b>rootCaCert</b> that includes the optionally given certificate.</p>
<p><b>OSSL_CMP_ITAV_get0_rootCaCert()</b> requires that <i>itav</i> has type <b>rootCaCert</b>. It assigns NULL to <i>*out</i> if no certificate is included in <i>itav</i>, otherwise the internal pointer to the certificate contained in the infoValue field.</p>
<p><b>OSSL_CMP_ITAV_new_rootCaKeyUpdate()</b> creates a new <b>OSSL_CMP_ITAV</b> structure of type <b>rootCaKeyUpdate</b> that includes an RootCaKeyUpdateContent structure with the optional <i>newWithNew</i>, <i>newWithOld</i>, and <i>oldWithNew</i> certificates. An RootCaKeyUpdateContent structure is included only if <i>newWithNew</i> is not NULL.</p>
<p><b>OSSL_CMP_ITAV_get0_rootCaKeyUpdate()</b> requires that <i>itav</i> has infoType <b>rootCaKeyUpdate</b>. If an update of a root CA certificate is included, it assigns to <i>*newWithNew</i> the internal pointer to the certificate contained in the newWithNew infoValue sub-field of <i>itav</i>. If <i>newWithOld</i> is not NULL, it assigns to <i>*newWithOld</i> the internal pointer to the certificate contained in the newWithOld infoValue sub-field of <i>itav</i>. If <i>oldWithNew</i> is not NULL, it assigns to <i>*oldWithNew</i> the internal pointer to the certificate contained in the oldWithNew infoValue sub-field of <i>itav</i>. Each of these pointers will be set to NULL if no root CA certificate update is present or the respective sub-field is not included.</p>
<p><b>OSSL_CMP_CRLSTATUS_new1()</b> allocates a new <b>OSSL_CMP_CRLSTATUS</b> structure that contains either a copy of the distribution point name <i>dpn</i> or a copy of the certificate issuer <i>issuer</i>, while giving both is an error. If given, a copy of the CRL issuance time <i>thisUpdate</i> is also included.</p>
<p><b>OSSL_CMP_CRLSTATUS_create()</b> is a high-level variant of <b>OSSL_CMP_CRLSTATUS_new1()</b>. It fills the thisUpdate field with a copy of the thisUpdate field of <i>crl</i> if present. It fills the CRLSource field with a copy of the first data item found using the <i>crl</i> and/or <i>cert</i> parameters as follows. Any available distribution point name is preferred over issuer names. Data from <i>cert</i>, if present, is preferred over data from <i>crl</i>. If no distribution point names are available, candidate issuer names are taken from following sources, as far as present:</p>
<dl> 
<dt>the list of distribution points in the first cRLDistributionPoints extension of <i>cert</i>,</dt> 
 
<dt>the issuer field of the authority key identifier of <i>cert</i>,</dt> 
 
<dt>the issuer DN of <i>cert</i>,</dt> 
 
<dt>the issuer field of the authority key identifier of <i>crl</i>, and</dt> 
 
<dt>the issuer DN of <i>crl</i>.</dt> 

</dl>
<p>If &lt;only_DN&gt; is set, a candidate issuer name of type <b>GENERAL_NAMES</b> is accepted only if it contains exactly one general name of type directoryName.</p>
<p><b>OSSL_CMP_CRLSTATUS_get0()</b> reads the fields of <i>crlstatus</i> and assigns them to <i>*dpn</i>, <i>*issuer</i>, and <i>*thisUpdate</i>. <i>*thisUpdate</i> is assigned only if the <i>thisUpdate</i> argument is not NULL. Depending on the choice present, either <i>*dpn</i> or <i>*issuer</i> will be NULL. <i>*thisUpdate</i> can also be NULL if the field is not present.</p>
<p><b>OSSL_CMP_ITAV_new0_crlStatusList()</b> creates a new <b>OSSL_CMP_ITAV</b> structure of type <b>crlStatusList</b> that includes the optionally given list of CRL status data, each of which is of type <b>OSSL_CMP_CRLSTATUS</b>.</p>
<p><b>OSSL_CMP_ITAV_get0_crlStatusList()</b> on success assigns to <i>*out</i> an internal pointer to the list of CRL status data in the infoValue field of <i>itav</i>. The pointer may be NULL if no CRL status data is included. It is an error if the infoType of <i>itav</i> is not <b>crlStatusList</b>.</p>
<p><b>OSSL_CMP_ITAV_new_crls()</b> creates a new <b>OSSL_CMP_ITAV</b> structure of type <b>crls</b> including an empty list of CRLs if the <i>crl</i> argument is NULL or including a singleton list a with copy of the provided CRL otherwise.</p>
<p><b>OSSL_CMP_ITAV_get0_crls()</b> on success assigns to <i>*out</i> an internal pointer to the list of CRLs contained in the infoValue field of <i>itav</i>. The pointer may be NULL if no CRL is included. It is an error if the infoType of <i>itav</i> is not <b>crls</b>.</p>
<p><b>OSSL_CMP_ITAV_new0_certReqTemplate()</b> creates an <b>OSSL_CMP_ITAV</b> structure of type <b>certReqTemplate</b>. If <i>certTemplate</i> is NULL then also <i>keySpec</i> must be NULL, and the resulting ITAV can be used in a <b>genm</b> message to obtain the requirements a PKI has on the certificate template used to request certificates, or in a <b>genp</b> message stating that there are no such requirements. Otherwise the resulting ITAV includes a CertReqTemplateValue structure with <i>certTemplate</i> of type <b>OSSL_CRMF_CERTTEMPLATE</b> and an optional list of key specifications <i>keySpec</i>, each being of type <b>OSSL_CMP_ATAV</b>, and the resulting ATAV can be used in a <b>genp</b> message to provide requirements.</p>
<p><b>OSSL_CMP_ITAV_get1_certReqTemplate()</b> requires that <i>itav</i> has type <b>certReqTemplate</b>. If assigns NULL to <i>*certTemplate</i> if no <b>OSSL_CRMF_CERTTEMPLATE</b> structure with a certificate template value is in <i>itav</i>, otherwise a copy of the certTemplate field value. If <i>keySpec</i> is not NULL, it is assigned NULL if the structure is not present in <i>itav</i> or the keySpec field is absent. Otherwise, the function checks that all elements of keySpec field are of type <b>algId</b> or <b>rsaKeyLen</b> and assigns to <i>*keySpec</i> a copy of the keySpec field.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_ITAV_new_caCerts()</b>, <b>OSSL_CMP_ITAV_new_rootCaCert()</b>, <b>OSSL_CMP_ITAV_new_rootCaKeyUpdate()</b>, <b>OSSL_CMP_CRLSTATUS_new1()</b>, <b>OSSL_CMP_CRLSTATUS_create()</b>, <b>OSSL_CMP_ITAV_new0_crlStatusList()</b>, <b>OSSL_CMP_ITAV_new_crls()</b> and <b>OSSL_CMP_ITAV_new0_certReqTemplate()</b> return a pointer to the new ITAV structure on success, or NULL on error.</p>
<p><b>OSSL_CMP_ITAV_get0_caCerts()</b>, <b>OSSL_CMP_ITAV_get0_rootCaCert()</b>, <b>OSSL_CMP_ITAV_get0_rootCaKeyUpdate()</b>, <b>OSSL_CMP_CRLSTATUS_get0()</b>, <b>OSSL_CMP_ITAV_get0_crlStatusList()</b>, <b>OSSL_CMP_ITAV_get0_crls()</b> and <b>OSSL_CMP_ITAV_get1_certReqTemplate()</b> return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_CMP_ITAV_create</b>(3) and <b>OSSL_CMP_ITAV_get0_type</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_CMP_ITAV_new_caCerts()</b>, <b>OSSL_CMP_ITAV_get0_caCerts()</b>, <b>OSSL_CMP_ITAV_new_rootCaCert()</b>, <b>OSSL_CMP_ITAV_get0_rootCaCert()</b>, <b>OSSL_CMP_ITAV_new_rootCaKeyUpdate()</b>, and <b>OSSL_CMP_ITAV_get0_rootCaKeyUpdate()</b> were added in OpenSSL 3.2.</p>
<p><b>OSSL_CMP_CRLSTATUS_new1()</b>, <b>OSSL_CMP_CRLSTATUS_create()</b>, <b>OSSL_CMP_CRLSTATUS_get0()</b>, <b>OSSL_CMP_ITAV_new0_crlStatusList()</b>, <b>OSSL_CMP_ITAV_get0_crlStatusList()</b>, <b>OSSL_CMP_ITAV_new_crls()</b>, <b>OSSL_CMP_ITAV_get0_crls()</b>, <b>OSSL_CMP_ITAV_new0_certReqTemplate()</b> and <b>OSSL_CMP_ITAV_get1_certReqTemplate()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
