---
title: "OSSL_CMP_validate_cert_path(3)"
name: "ossl_cmp_validate_cert_path"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_validate_cert_path/"
description: "OSSL_CMP_validate_msg, OSSL_CMP_validate_cert_path – functions for verifying CMP message protection"
---

<p>OSSL_CMP_validate_msg, OSSL_CMP_validate_cert_path – functions for verifying CMP message protection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 int OSSL_CMP_validate_msg(OSSL_CMP_CTX *ctx, OSSL_CMP_MSG *msg);
 int OSSL_CMP_validate_cert_path(const OSSL_CMP_CTX *ctx,
                                 X509_STORE *trusted_store, X509 *cert);</code></pre><h2>DESCRIPTION</h2>
<p>This is the API for validating the protection of CMP messages, which includes validating CMP message sender certificates and their paths while optionally checking the revocation status of the certificates(s).</p>
<p><b>OSSL_CMP_validate_msg()</b> validates the protection of the given <i>msg</i>, which must be signature-based or using password-based MAC (PBM). In the former case a suitable trust anchor must be given in the CMP context <i>ctx</i>, and in the latter case the matching secret must have been set there using <b>OSSL_CMP_CTX_set1_secretValue</b>(3).</p>
<p>In case of signature algorithm, the certificate to use for the signature check is preferably the one provided by a call to <b>OSSL_CMP_CTX_set1_srvCert</b>(3). If no such sender cert has been pinned then candidate sender certificates are taken from the list of certificates received in the <i>msg</i> extraCerts, then any certificates provided before via <b>OSSL_CMP_CTX_set1_untrusted</b>(3), and then all trusted certificates provided via <b>OSSL_CMP_CTX_set0_trusted</b>(3). A candidate certificate is acceptable only if it is currently valid (or the trust store contains a verification callback that overrides the verdict that the certificate is expired or not yet valid), its subject DN matches the <i>msg</i> sender DN (as far as present), and its subject key identifier is present and matches the senderKID (as far as the latter is present). Each acceptable cert is tried in the given order to see if the message signature check succeeds and the cert and its path can be verified using any trust store set via <b>OSSL_CMP_CTX_set0_trusted</b>(3).</p>
<p>If the option OSSL_CMP_OPT_PERMIT_TA_IN_EXTRACERTS_FOR_IR was set by calling <b>OSSL_CMP_CTX_set_option</b>(3), for an Initialization Response (IP) message any self-issued certificate from the <i>msg</i> extraCerts field may be used as a trust anchor for the path verification of an 'acceptable' cert if it can be used also to validate the issued certificate returned in the IP message. This is according to TS 33.310 [Network Domain Security (NDS); Authentication Framework (AF)] document specified by The 3rd Generation Partnership Project (3GPP). Note that using this option is dangerous as the certificate obtained this way has not been authenticated (at least not at CMP level). Taking it over as a trust anchor implements trust-on-first-use (TOFU).</p>
<p>Any cert that has been found as described above is cached and tried first when validating the signatures of subsequent messages in the same transaction.</p>
<p><b>OSSL_CMP_validate_cert_path()</b> attempts to validate the given certificate and its path using the given store of trusted certs (possibly including CRLs and a cert verification callback) and non-trusted intermediate certs from the <i>ctx</i>.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_validate_msg()</b> and <b>OSSL_CMP_validate_cert_path()</b> return 1 on success, 0 on error or validation failed.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_CMP_CTX_new</b>(3), <b>OSSL_CMP_exec_certreq</b>(3), <b>OSSL_CMP_CTX_set1_secretValue</b>(3), <b>OSSL_CMP_CTX_set1_srvCert</b>(3), <b>OSSL_CMP_CTX_set1_untrusted</b>(3), <b>OSSL_CMP_CTX_set0_trusted</b>(3)</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
