---
title: "X509_REVOKED_get0_extensions(3)"
name: "x509_revoked_get0_extensions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_revoked_get0_extensions/"
description: "X509V3_get_d2i, X509V3_add1_i2d, X509V3_EXT_d2i, X509V3_EXT_i2d, X509_get_ext_d2i, X509_add1_ext_i2d, X509_ACERT_get_ext_d2i, X509_ACERT_add1_ext_i2d, X509_CRL_get_ext_d2i, X509_CRL_add1_ext_i2d, X509_REVOKED_get_ext_d2i, X509_REVOKED_add1_ext_i2d, X509_get0_extensions, X509_ACERT_get0_extensions, X509_CRL_get0_extensions, X509_REVOKED_get0_extensions – X509 extension decode and encode functions"
---

<p>X509V3_get_d2i, X509V3_add1_i2d, X509V3_EXT_d2i, X509V3_EXT_i2d, X509_get_ext_d2i, X509_add1_ext_i2d, X509_ACERT_get_ext_d2i, X509_ACERT_add1_ext_i2d, X509_CRL_get_ext_d2i, X509_CRL_add1_ext_i2d, X509_REVOKED_get_ext_d2i, X509_REVOKED_add1_ext_i2d, X509_get0_extensions, X509_ACERT_get0_extensions, X509_CRL_get0_extensions, X509_REVOKED_get0_extensions - X509 extension decode and encode functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 void *X509V3_get_d2i(const STACK_OF(X509_EXTENSION) *x, int nid, int *crit,
                      int *idx);
 int X509V3_add1_i2d(STACK_OF(X509_EXTENSION) **x, int nid, void *value,
                     int crit, unsigned long flags);
 void *X509V3_EXT_d2i(const X509_EXTENSION *ext);
 X509_EXTENSION *X509V3_EXT_i2d(int ext_nid, int crit, void *ext_struc);
 void *X509_get_ext_d2i(const X509 *x, int nid, int *crit, int *idx);
 int X509_add1_ext_i2d(X509 *x, int nid, void *value, int crit,
                       unsigned long flags);
 void *X509_ACERT_get_ext_d2i(const X509_ACERT *x, int nid, int *crit, int *idx);
 int X509_ACERT_add1_ext_i2d(X509_ACERT *x, int nid, void *value, int crit,
                             unsigned long flags);
 void *X509_CRL_get_ext_d2i(const X509_CRL *crl, int nid, int *crit, int *idx);
 int X509_CRL_add1_ext_i2d(X509_CRL *crl, int nid, void *value, int crit,
                           unsigned long flags);
 void *X509_REVOKED_get_ext_d2i(const X509_REVOKED *r, int nid, int *crit, int *idx);
 int X509_REVOKED_add1_ext_i2d(X509_REVOKED *r, int nid, void *value, int crit,
                               unsigned long flags);
 const STACK_OF(X509_EXTENSION) *X509_get0_extensions(const X509 *x);
 const STACK_OF(X509_EXTENSION) *X509_ACERT_get0_extensions(const X509 *x);
 const STACK_OF(X509_EXTENSION) *X509_CRL_get0_extensions(const X509_CRL *crl);
 const STACK_OF(X509_EXTENSION) *X509_REVOKED_get0_extensions(const X509_REVOKED *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509V3_get_d2i()</b> looks for an extension with OID <i>nid</i> in the extensions <i>x</i> and, if found, decodes it. If <i>idx</i> is NULL then only one occurrence of an extension is permissible, otherwise the first extension after index <i>*idx</i> is returned and <i>*idx</i> updated to the location of the extension. If <i>crit</i> is not NULL then <i>*crit</i> is set to a status value: -2 if the extension occurs multiple times (this is only returned if <i>idx</i> is NULL), -1 if the extension could not be found, 0 if the extension is found and is not critical and 1 if critical. A pointer to an extension specific structure or NULL is returned.</p>
<p><b>X509V3_add1_i2d()</b> adds extension <i>value</i> to STACK <i>*x</i> (allocating a new STACK if necessary) using OID <i>nid</i> and criticality <i>crit</i> according to <i>flags</i>.</p>
<p><b>X509V3_EXT_d2i()</b> attempts to decode the ASN.1 data contained in extension <i>ext</i> and returns a pointer to an extension specific structure or NULL if the extension could not be decoded (invalid syntax or not supported).</p>
<p><b>X509V3_EXT_i2d()</b> encodes the extension specific structure <i>ext_struc</i> with OID <i>ext_nid</i> and criticality <i>crit</i>.</p>
<p><b>X509_get_ext_d2i()</b> and <b>X509_add1_ext_i2d()</b> operate on the extensions of certificate <i>x</i>. They are otherwise identical to <b>X509V3_get_d2i()</b> and <b>X509V3_add1_i2d()</b>.</p>
<p><b>X509_ACERT_get_ext_d2i()</b> and <b>X509_ACERT_add1_ext_i2d()</b> operate on the extensions of <b>X509_ACERT</b> structure <i>x</i>. They are otherwise identical to <b>X509V3_get_d2i()</b> and <b>X509V3_add1_i2d()</b>.</p>
<p><b>X509_CRL_get_ext_d2i()</b> and <b>X509_CRL_add1_ext_i2d()</b> operate on the extensions of CRL <i>crl</i>. They are otherwise identical to <b>X509V3_get_d2i()</b> and <b>X509V3_add1_i2d()</b>.</p>
<p><b>X509_REVOKED_get_ext_d2i()</b> and <b>X509_REVOKED_add1_ext_i2d()</b> operate on the extensions of <b>X509_REVOKED</b> structure <i>r</i> (i.e for CRL entry extensions). They are otherwise identical to <b>X509V3_get_d2i()</b> and <b>X509V3_add1_i2d()</b>.</p>
<p><b>X509_get0_extensions()</b>, <b>X509_ACERT_get0_extensions()</b>, <b>X509_CRL_get0_extensions()</b> and <b>X509_REVOKED_get0_extensions()</b> return a STACK of all the extensions of a certificate, an attribute certificate, a CRL or a CRL entry respectively.</p> <h2>NOTES</h2>
<p>In almost all cases an extension can occur at most once and multiple occurrences is an error. Therefore, the <i>idx</i> parameter is usually NULL.</p>
<p>The <i>flags</i> parameter may be one of the following values.</p>
<p><b>X509V3_ADD_DEFAULT</b> appends a new extension only if the extension does not exist. An error is returned if the extension exists.</p>
<p><b>X509V3_ADD_APPEND</b> appends a new extension, ignoring whether the extension exists.</p>
<p><b>X509V3_ADD_REPLACE</b> replaces an existing extension. If the extension does not exist, appends a new extension.</p>
<p><b>X509V3_ADD_REPLACE_EXISTING</b> replaces an existing extension. If the extension does not exist, returns an error.</p>
<p><b>X509V3_ADD_KEEP_EXISTING</b> appends a new extension only if the extension does not exist. An error is <b>not</b> returned if the extension exists.</p>
<p><b>X509V3_ADD_DELETE</b> deletes and frees an existing extension. If the extension does not exist, returns an error. No new extension is added.</p>
<p>If <b>X509V3_ADD_SILENT</b> is bitwise ORed with <i>flags</i>: any error returned will not be added to the error queue.</p>
<p>The function <b>X509V3_get_d2i()</b> and its variants will return NULL if the extension is not found, occurs multiple times or cannot be decoded. It is possible to determine the precise reason by checking the value of <i>*crit</i>. The returned pointer must be explicitly freed.</p>
<p>The function <b>X509V3_add1_i2d()</b> and its variants allocate <b>X509_EXTENSION</b> objects on STACK <i>*x</i> depending on <i>flags</i>. The <b>X509_EXTENSION</b> objects must be explicitly freed using <b>X509_EXTENSION_free()</b>.</p> <h2>SUPPORTED EXTENSIONS</h2>
<p>The following sections contain a list of all supported extensions including their name and NID.</p> <h3>PKIX Certificate Extensions</h3>
<p>The following certificate extensions are defined in PKIX standards such as RFC5280.</p>

<pre> Basic Constraints                  NID_basic_constraints
 Key Usage                          NID_key_usage
 Extended Key Usage                 NID_ext_key_usage
 Subject Key Identifier             NID_subject_key_identifier
 Authority Key Identifier           NID_authority_key_identifier
 Private Key Usage Period           NID_private_key_usage_period
 Subject Alternative Name           NID_subject_alt_name
 Issuer Alternative Name            NID_issuer_alt_name
 Authority Information Access       NID_info_access
 Subject Information Access         NID_sinfo_access
 Name Constraints                   NID_name_constraints
 Certificate Policies               NID_certificate_policies
 Policy Mappings                    NID_policy_mappings
 Policy Constraints                 NID_policy_constraints
 Inhibit Any Policy                 NID_inhibit_any_policy
 TLS Feature                        NID_tlsfeature
</pre> <h3>Netscape Certificate Extensions</h3>
<p>The following are (largely obsolete) Netscape certificate extensions.</p>

<pre> Netscape Cert Type                 NID_netscape_cert_type
 Netscape Base Url                  NID_netscape_base_url
 Netscape Revocation Url            NID_netscape_revocation_url
 Netscape CA Revocation Url         NID_netscape_ca_revocation_url
 Netscape Renewal Url               NID_netscape_renewal_url
 Netscape CA Policy Url             NID_netscape_ca_policy_url
 Netscape SSL Server Name           NID_netscape_ssl_server_name
 Netscape Comment                   NID_netscape_comment
</pre> <h3>Miscellaneous Certificate Extensions</h3>
<pre> Strong Extranet ID                 NID_sxnet
 Proxy Certificate Information      NID_proxyCertInfo
</pre> <h3>PKIX CRL Extensions</h3>
<p>The following are CRL extensions from PKIX standards such as RFC5280.</p>

<pre> CRL Number                         NID_crl_number
 CRL Distribution Points            NID_crl_distribution_points
 Delta CRL Indicator                NID_delta_crl
 Freshest CRL                       NID_freshest_crl
 Invalidity Date                    NID_invalidity_date
 Issuing Distribution Point         NID_issuing_distribution_point
</pre>
<p>The following are CRL entry extensions from PKIX standards such as RFC5280.</p>

<pre> CRL Reason Code                    NID_crl_reason
 Certificate Issuer                 NID_certificate_issuer
</pre> <h3>OCSP Extensions</h3>
<pre> OCSP Nonce                         NID_id_pkix_OCSP_Nonce
 OCSP CRL ID                        NID_id_pkix_OCSP_CrlID
 Acceptable OCSP Responses          NID_id_pkix_OCSP_acceptableResponses
 OCSP No Check                      NID_id_pkix_OCSP_noCheck
 OCSP Archive Cutoff                NID_id_pkix_OCSP_archiveCutoff
 OCSP Service Locator               NID_id_pkix_OCSP_serviceLocator
 Hold Instruction Code              NID_hold_instruction_code
</pre> <h3>Certificate Transparency Extensions</h3>
<p>The following extensions are used by certificate transparency, RFC6962</p>

<pre> CT Precertificate SCTs             NID_ct_precert_scts
 CT Certificate SCTs                NID_ct_cert_scts
</pre> <h2>RETURN VALUES</h2>
<p><b>X509V3_get_d2i()</b>, its variants, and <b>X509V3_EXT_d2i()</b> return a pointer to an extension specific structure or NULL if an error occurs.</p>
<p><b>X509V3_add1_i2d()</b> and its variants return 1 if the operation is successful and 0 if it fails due to a non-fatal error (extension not found, already exists, cannot be encoded) or -1 due to a fatal error such as a memory allocation failure.</p>
<p><b>X509V3_EXT_i2d()</b> returns a pointer to an <b>X509_EXTENSION</b> structure or NULL if an error occurs.</p>
<p><b>X509_get0_extensions()</b>, <b>X509_CRL_get0_extensions()</b> and <b>X509_REVOKED_get0_extensions()</b> return a stack of extensions. They return NULL if no extensions are present.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_ACERT_get_ext_d2i()</b>, <b>X509_ACERT_add1_ext_i2d()</b>, <b>X509_ACERT_get0_extensions()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
