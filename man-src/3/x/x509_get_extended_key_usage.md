---
title: "X509_get_extended_key_usage(3)"
name: "x509_get_extended_key_usage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_get_extended_key_usage/"
description: "X509_get0_subject_key_id, X509_get0_authority_key_id, X509_get0_authority_issuer, X509_get0_authority_serial, X509_get_pathlen, X509_get_extension_flags, X509_get_key_usage, X509_get_extended_key_usage, X509_set_proxy_flag, X509_set_proxy_pathlen, X509_get_proxy_pathlen – retrieve certificate extension data"
---

<p>X509_get0_subject_key_id, X509_get0_authority_key_id, X509_get0_authority_issuer, X509_get0_authority_serial, X509_get_pathlen, X509_get_extension_flags, X509_get_key_usage, X509_get_extended_key_usage, X509_set_proxy_flag, X509_set_proxy_pathlen, X509_get_proxy_pathlen - retrieve certificate extension data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 long X509_get_pathlen(const X509 *x);
 uint32_t X509_get_extension_flags(const X509 *x);
 uint32_t X509_get_key_usage(const X509 *x);
 uint32_t X509_get_extended_key_usage(const X509 *x);
 const ASN1_OCTET_STRING *X509_get0_subject_key_id(const X509 *x);
 const ASN1_OCTET_STRING *X509_get0_authority_key_id(const X509 *x);
 const GENERAL_NAMES *X509_get0_authority_issuer(const X509 *x);
 const ASN1_INTEGER *X509_get0_authority_serial(const X509 *x);
 void X509_set_proxy_flag(X509 *x);
 void X509_set_proxy_pathlen(int l);
 long X509_get_proxy_pathlen(const X509 *x);</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information related to commonly used certificate extensions.</p>
<p><b>X509_get_pathlen()</b> retrieves the path length extension from a certificate. This extension is used to limit the length of a cert chain that may be issued from that CA.</p>
<p><b>X509_get_extension_flags()</b> retrieves general information about a certificate, it will return one or more of the following flags ored together.</p>
<dl> 
<dt><b>EXFLAG_V1</b></dt> 
<dd>The certificate is an obsolete version 1 certificate.</dd> 
<dt><b>EXFLAG_BCONS</b></dt> 
<dd>The certificate contains a basic constraints extension.</dd> 
<dt><b>EXFLAG_CA</b></dt> 
<dd>The certificate contains basic constraints and asserts the CA flag.</dd> 
<dt><b>EXFLAG_PROXY</b></dt> 
<dd>The certificate is a valid proxy certificate.</dd> 
<dt><b>EXFLAG_SI</b></dt> 
<dd>The certificate is self issued (that is subject and issuer names match).</dd> 
<dt><b>EXFLAG_SS</b></dt> 
<dd>The subject and issuer names match and extension values imply it is self signed.</dd> 
<dt><b>EXFLAG_FRESHEST</b></dt> 
<dd>The freshest CRL extension is present in the certificate.</dd> 
<dt><b>EXFLAG_CRITICAL</b></dt> 
<dd>The certificate contains an unhandled critical extension.</dd> 
<dt><b>EXFLAG_INVALID</b></dt> 
<dd>Some certificate extension values are invalid or inconsistent. The certificate should be rejected. This bit may also be raised after an out-of-memory error while processing the X509 object, so it may not be related to the processed ASN1 object itself.</dd> 
<dt><b>EXFLAG_NO_FINGERPRINT</b></dt> 
<dd>Failed to compute the internal SHA1 hash value of the certificate or CRL. This may be due to malloc failure or because no SHA1 implementation was found.</dd> 
<dt><b>EXFLAG_INVALID_POLICY</b></dt> 
<dd>The NID_certificate_policies certificate extension is invalid or inconsistent. The certificate should be rejected. This bit may also be raised after an out-of-memory error while processing the X509 object, so it may not be related to the processed ASN1 object itself.</dd> 
<dt><b>EXFLAG_KUSAGE</b></dt> 
<dd>The certificate contains a key usage extension. The value can be retrieved using <b>X509_get_key_usage()</b>.</dd> 
<dt><b>EXFLAG_XKUSAGE</b></dt> 
<dd>The certificate contains an extended key usage extension. The value can be retrieved using <b>X509_get_extended_key_usage()</b>.</dd>
</dl>
<p><b>X509_get_key_usage()</b> returns the value of the key usage extension. If key usage is present will return zero or more of the flags: <b>KU_DIGITAL_SIGNATURE</b>, <b>KU_NON_REPUDIATION</b>, <b>KU_KEY_ENCIPHERMENT</b>, <b>KU_DATA_ENCIPHERMENT</b>, <b>KU_KEY_AGREEMENT</b>, <b>KU_KEY_CERT_SIGN</b>, <b>KU_CRL_SIGN</b>, <b>KU_ENCIPHER_ONLY</b> or <b>KU_DECIPHER_ONLY</b> corresponding to individual key usage bits. If key usage is absent then <b>UINT32_MAX</b> is returned.</p>
<p><b>X509_get_extended_key_usage()</b> returns the value of the extended key usage extension. If extended key usage is present it will return zero or more of the flags: <b>XKU_SSL_SERVER</b>, <b>XKU_SSL_CLIENT</b>, <b>XKU_SMIME</b>, <b>XKU_CODE_SIGN</b> <b>XKU_OCSP_SIGN</b>, <b>XKU_TIMESTAMP</b>, <b>XKU_DVCS</b> or <b>XKU_ANYEKU</b>. These correspond to the OIDs <b>id-kp-serverAuth</b>, <b>id-kp-clientAuth</b>, <b>id-kp-emailProtection</b>, <b>id-kp-codeSigning</b>, <b>id-kp-OCSPSigning</b>, <b>id-kp-timeStamping</b>, <b>id-kp-dvcs</b> and <b>anyExtendedKeyUsage</b> respectively. Additionally <b>XKU_SGC</b> is set if either Netscape or Microsoft SGC OIDs are present.</p>
<p><b>X509_get0_subject_key_id()</b> returns an internal pointer to the subject key identifier of <b>x</b> as an <b>ASN1_OCTET_STRING</b> or <b>NULL</b> if the extension is not present or cannot be parsed.</p>
<p><b>X509_get0_authority_key_id()</b> returns an internal pointer to the authority key identifier of <b>x</b> as an <b>ASN1_OCTET_STRING</b> or <b>NULL</b> if the extension is not present or cannot be parsed.</p>
<p><b>X509_get0_authority_issuer()</b> returns an internal pointer to the authority certificate issuer of <b>x</b> as a stack of <b>GENERAL_NAME</b> structures or <b>NULL</b> if the extension is not present or cannot be parsed.</p>
<p><b>X509_get0_authority_serial()</b> returns an internal pointer to the authority certificate serial number of <b>x</b> as an <b>ASN1_INTEGER</b> or <b>NULL</b> if the extension is not present or cannot be parsed.</p>
<p><b>X509_set_proxy_flag()</b> marks the certificate with the <b>EXFLAG_PROXY</b> flag. This is for the users who need to mark non-RFC3820 proxy certificates as such, as OpenSSL only detects RFC3820 compliant ones.</p>
<p><b>X509_set_proxy_pathlen()</b> sets the proxy certificate path length for the given certificate <b>x</b>. This is for the users who need to mark non-RFC3820 proxy certificates as such, as OpenSSL only detects RFC3820 compliant ones.</p>
<p><b>X509_get_proxy_pathlen()</b> returns the proxy certificate path length for the given certificate <b>x</b> if it is a proxy certificate.</p> <h2>NOTES</h2>
<p>The value of the flags correspond to extension values which are cached in the <b>X509</b> structure. If the flags returned do not provide sufficient information an application should examine extension values directly for example using <b>X509_get_ext_d2i()</b>.</p>
<p>If the key usage or extended key usage extension is absent then typically usage is unrestricted. For this reason <b>X509_get_key_usage()</b> and <b>X509_get_extended_key_usage()</b> return <b>UINT32_MAX</b> when the corresponding extension is absent. Applications can additionally check the return value of <b>X509_get_extension_flags()</b> and take appropriate action is an extension is absent.</p>
<p>If <b>X509_get0_subject_key_id()</b> returns <b>NULL</b> then the extension may be absent or malformed. Applications can determine the precise reason using <b>X509_get_ext_d2i()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_pathlen()</b> returns the path length value, or -1 if the extension is not present.</p>
<p><b>X509_get_extension_flags()</b>, <b>X509_get_key_usage()</b> and <b>X509_get_extended_key_usage()</b> return sets of flags corresponding to the certificate extension values.</p>
<p><b>X509_get0_subject_key_id()</b> returns the subject key identifier as a pointer to an <b>ASN1_OCTET_STRING</b> structure or <b>NULL</b> if the extension is absent or an error occurred during parsing.</p>
<p><b>X509_get_proxy_pathlen()</b> returns the path length value if the given certificate is a proxy one and has a path length set, and -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>X509_check_purpose</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_get_pathlen()</b>, <b>X509_set_proxy_flag()</b>, <b>X509_set_proxy_pathlen()</b> and <b>X509_get_proxy_pathlen()</b> were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
