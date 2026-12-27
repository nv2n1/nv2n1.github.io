---
title: "OSSL_CRMF_MSG_set0_extensions(3)"
name: "ossl_crmf_msg_set0_extensions"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_crmf_msg_set0_extensions/"
description: "OSSL_CRMF_MSG_set0_validity, OSSL_CRMF_MSG_set_certReqId, OSSL_CRMF_CERTTEMPLATE_fill, OSSL_CRMF_MSG_set0_extensions, OSSL_CRMF_MSG_push0_extension, OSSL_CRMF_MSG_create_popo, OSSL_CRMF_MSGS_verify_popo – functions populating and verifying CRMF CertReqMsg structures"
---

<p>OSSL_CRMF_MSG_set0_validity, OSSL_CRMF_MSG_set_certReqId, OSSL_CRMF_CERTTEMPLATE_fill, OSSL_CRMF_MSG_set0_extensions, OSSL_CRMF_MSG_push0_extension, OSSL_CRMF_MSG_create_popo, OSSL_CRMF_MSGS_verify_popo - functions populating and verifying CRMF CertReqMsg structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crmf.h&gt;
 int OSSL_CRMF_MSG_set0_validity(OSSL_CRMF_MSG *crm,
                                 ASN1_TIME *notBefore, ASN1_TIME *notAfter);
 int OSSL_CRMF_MSG_set_certReqId(OSSL_CRMF_MSG *crm, int rid);
 int OSSL_CRMF_CERTTEMPLATE_fill(OSSL_CRMF_CERTTEMPLATE *tmpl,
                                 EVP_PKEY *pubkey,
                                 const X509_NAME *subject,
                                 const X509_NAME *issuer,
                                 const ASN1_INTEGER *serial);
 int OSSL_CRMF_MSG_set0_extensions(OSSL_CRMF_MSG *crm, X509_EXTENSIONS *exts);
 int OSSL_CRMF_MSG_push0_extension(OSSL_CRMF_MSG *crm, X509_EXTENSION *ext);
 int OSSL_CRMF_MSG_create_popo(int meth, OSSL_CRMF_MSG *crm,
                               EVP_PKEY *pkey, const EVP_MD *digest,
                               OSSL_LIB_CTX *libctx, const char *propq);
 int OSSL_CRMF_MSGS_verify_popo(const OSSL_CRMF_MSGS *reqs,
                                int rid, int acceptRAVerified,
                                OSSL_LIB_CTX *libctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CRMF_MSG_set0_validity()</b> sets the <i>notBefore</i> and <i>notAfter</i> fields as validity constraints in the certTemplate of <i>crm</i>. Any of the <i>notBefore</i> and <i>notAfter</i> parameters may be NULL, which means no constraint for the respective field. On success ownership of <i>notBefore</i> and <i>notAfter</i> is transferred to <i>crm</i>.</p>
<p><b>OSSL_CRMF_MSG_set_certReqId()</b> sets <i>rid</i> as the certReqId of <i>crm</i>.</p>
<p><b>OSSL_CRMF_CERTTEMPLATE_fill()</b> sets those fields of the certTemplate <i>tmpl</i> for which non-NULL values are provided: <i>pubkey</i>, <i>subject</i>, <i>issuer</i>, and/or <i>serial</i>. X.509 extensions may be set using <b>OSSL_CRMF_MSG_set0_extensions()</b>. On success the reference counter of the <i>pubkey</i> (if given) is incremented, while the <i>subject</i>, <i>issuer</i>, and <i>serial</i> structures (if given) are copied.</p>
<p><b>OSSL_CRMF_MSG_set0_extensions()</b> sets <i>exts</i> as the extensions in the certTemplate of <i>crm</i>. Frees any pre-existing ones and consumes <i>exts</i>.</p>
<p><b>OSSL_CRMF_MSG_push0_extension()</b> pushes the X509 extension <i>ext</i> to the extensions in the certTemplate of <i>crm</i>. Consumes <i>ext</i>.</p>
<p><b>OSSL_CRMF_MSG_create_popo()</b> creates and sets the Proof-of-Possession (POPO) according to the method <i>meth</i> in <i>crm</i>. The library context <i>libctx</i> and property query string <i>propq</i>, may be NULL to select the defaults. In case the method is OSSL_CRMF_POPO_SIGNATURE the POPO is calculated using the private key <i>pkey</i> and the digest method <i>digest</i>, where the <i>digest</i> argument is ignored if <i>pkey</i> is of a type (such as Ed25519 and Ed448) that is implicitly associated with a digest algorithm.</p>
<p><i>meth</i> can be one of the following:</p>
<ul> <li>OSSL_CRMF_POPO_NONE - RFC 4211, section 4, POP field omitted. CA/RA uses out-of-band method to verify POP. Note that servers may fail in this case, resulting for instance in HTTP error code 500 (Internal error).</li> <li>OSSL_CRMF_POPO_RAVERIFIED - RFC 4211, section 4, explicit indication that the RA has already verified the POP.</li> <li>OSSL_CRMF_POPO_SIGNATURE - RFC 4211, section 4.1, only case 3 supported so far.</li> <li>OSSL_CRMF_POPO_KEYENC - RFC 4211, section 4.2, only indirect method (subsequentMessage/enccert) supported, challenge-response exchange (challengeResp) not yet supported.</li> <li>OSSL_CRMF_POPO_KEYAGREE - RFC 4211, section 4.3, not yet supported.</li>
</ul>
<p>OSSL_CRMF_MSGS_verify_popo verifies the Proof-of-Possession of the request with the given <i>rid</i> in the list of <i>reqs</i>. Optionally accepts RAVerified. It can make use of the library context <i>libctx</i> and property query string <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p>All functions return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<p>RFC 4211</p> <h2>HISTORY</h2>
<p>The OpenSSL CRMF support was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
