---
title: "X509_STORE_CTX_get_current_cert(3)"
name: "x509_store_ctx_get_current_cert"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_ctx_get_current_cert/"
description: "X509_STORE_CTX_get_error, X509_STORE_CTX_set_error, X509_STORE_CTX_get_error_depth, X509_STORE_CTX_set_error_depth, X509_STORE_CTX_get_current_cert, X509_STORE_CTX_set_current_cert, X509_STORE_CTX_get0_cert, X509_STORE_CTX_get1_chain, X509_STORE_CTX_get0_current_crl, X509_verify_cert_error_string – get or set certificate verification status information"
---

<p>X509_STORE_CTX_get_error, X509_STORE_CTX_set_error, X509_STORE_CTX_get_error_depth, X509_STORE_CTX_set_error_depth, X509_STORE_CTX_get_current_cert, X509_STORE_CTX_set_current_cert, X509_STORE_CTX_get0_cert, X509_STORE_CTX_get1_chain, X509_STORE_CTX_get0_current_crl, X509_verify_cert_error_string - get or set certificate verification status information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int   X509_STORE_CTX_get_error(const X509_STORE_CTX *ctx);
 void  X509_STORE_CTX_set_error(X509_STORE_CTX *ctx, int s);
 int   X509_STORE_CTX_get_error_depth(const X509_STORE_CTX *ctx);
 void  X509_STORE_CTX_set_error_depth(X509_STORE_CTX *ctx, int depth);
 X509 *X509_STORE_CTX_get_current_cert(const X509_STORE_CTX *ctx);
 void  X509_STORE_CTX_set_current_cert(X509_STORE_CTX *ctx, X509 *x);
 X509 *X509_STORE_CTX_get0_cert(const X509_STORE_CTX *ctx);
 STACK_OF(X509) *X509_STORE_CTX_get1_chain(const X509_STORE_CTX *ctx);
 X509_CRL *X509_STORE_CTX_get0_current_crl(const X509_STORE_CTX *ctx);
 const char *X509_verify_cert_error_string(long n);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are typically called after certificate or chain verification using <b>X509_verify_cert</b>(3) or <b>X509_STORE_CTX_verify</b>(3) has indicated an error or in a verification callback to determine the nature of an error.</p>
<p><b>X509_STORE_CTX_get_error()</b> returns the error code of <i>ctx</i>. <i>ctx</i> <b>MUST NOT</b> be NULL. See the &quot;ERROR CODES&quot; section for a full description of all error codes. It may return a code != X509_V_OK even if <b>X509_verify_cert()</b> did not indicate an error, likely because a verification callback function has waived the error.</p>
<p><b>X509_STORE_CTX_set_error()</b> sets the error code of <i>ctx</i> to <i>s</i>. For example it might be used in a verification callback to set an error based on additional checks. <i>ctx</i> <b>MUST NOT</b> be NULL.</p>
<p><b>X509_STORE_CTX_get_error_depth()</b> returns the <i>depth</i> of the error. This is a nonnegative integer representing where in the certificate chain the error occurred. If it is zero it occurred in the end entity certificate, one if it is the certificate which signed the end entity certificate and so on. <i>ctx</i> <b>MUST NOT</b> be NULL.</p>
<p><b>X509_STORE_CTX_set_error_depth()</b> sets the error <i>depth</i>. This can be used in combination with <b>X509_STORE_CTX_set_error()</b> to set the depth at which an error condition was detected.</p>
<p><b>X509_STORE_CTX_get_current_cert()</b> returns the current certificate in <i>ctx</i>. If an error occurred, the current certificate will be the one that is most closely related to the error, or possibly NULL if no such certificate is relevant.</p>
<p><b>X509_STORE_CTX_set_current_cert()</b> sets the certificate <i>x</i> in <i>ctx</i> which caused the error. This value is not intended to remain valid for very long, and remains owned by the caller. It may be examined by a verification callback invoked to handle each error encountered during chain verification and is no longer required after such a callback. If a callback wishes the save the certificate for use after it returns, it needs to increment its reference count via <b>X509_up_ref</b>(3). Once such a <i>saved</i> certificate is no longer needed it can be freed with <b>X509_free</b>(3).</p>
<p><b>X509_STORE_CTX_get0_cert()</b> retrieves an internal pointer to the certificate being verified by the <i>ctx</i>. It may be NULL if a raw public key is being verified.</p>
<p><b>X509_STORE_CTX_get1_chain()</b> returns a complete validate chain if a previous verification is successful. Otherwise the returned chain may be incomplete or invalid. The returned chain persists after the <i>ctx</i> structure is freed. When it is no longer needed it should be free up using:</p>

<pre> OSSL_STACK_OF_X509_free(chain);
</pre>
<p><b>X509_STORE_CTX_get0_current_crl()</b> returns an internal pointer to the possibly unverified CRL being actively considered during verification by the <i>ctx</i>, or NULL. The returned value is NULL when the verification is not considering a specific CRL, or has finished CRL verification. As this pointer is an internal value used only during X509 verification, the values seen and order in which they are seen if called during the verification callback should not be relied upon to be consistent.</p>
<p><b>X509_verify_cert_error_string()</b> returns a human readable error string for verification error <i>n</i>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_STORE_CTX_get_error()</b> returns <b>X509_V_OK</b> or an error code.</p>
<p><b>X509_STORE_CTX_get_error_depth()</b> returns a nonnegative error depth.</p>
<p><b>X509_STORE_CTX_get_current_cert()</b> returns the certificate which caused the error or NULL if no certificate is relevant to the error.</p>
<p><b>X509_STORE_CTX_get_current_crl()</b> returns the CRL which caused the error or NULL if no CRL is relevant to the error.</p>
<p><b>X509_verify_cert_error_string()</b> returns a human readable error string for verification error <i>n</i>.</p> <h2>ERROR CODES</h2>
<p>A list of error codes and messages is shown below. Some of the error codes are defined but currently never returned: these are described as &quot;unused&quot;.</p>
<dl> 
<dt><b>X509_V_OK: ok</b></dt> 
<dd>The operation was successful.</dd> 
<dt><b>X509_V_ERR_UNSPECIFIED: unspecified certificate verification error</b></dt> 
<dd>Unspecified error; should not happen.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT: unable to get issuer certificate</b></dt> 
<dd>The issuer certificate of a locally looked up certificate could not be found. This normally means the list of trusted certificates is not complete. To allow any certificate (not only a self-signed one) in the trust store to terminate the chain the <b>X509_V_FLAG_PARTIAL_CHAIN</b> flag may be set.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_GET_CRL: unable to get certificate CRL</b></dt> 
<dd>The CRL of a certificate could not be found.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_DECRYPT_CERT_SIGNATURE: unable to decrypt certificate's signature</b></dt> 
<dd>The certificate signature could not be decrypted. This means that the actual signature value could not be determined rather than it not matching the expected value, this is only meaningful for RSA keys.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_DECRYPT_CRL_SIGNATURE: unable to decrypt CRL's signature</b></dt> 
<dd>The CRL signature could not be decrypted: this means that the actual signature value could not be determined rather than it not matching the expected value. Unused.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_DECODE_ISSUER_PUBLIC_KEY: unable to decode issuer public key</b></dt> 
<dd>The public key in the certificate &quot;SubjectPublicKeyInfo&quot; field could not be read.</dd> 
<dt><b>X509_V_ERR_CERT_SIGNATURE_FAILURE: certificate signature failure</b></dt> 
<dd>The signature of the certificate is invalid.</dd> 
<dt><b>X509_V_ERR_CRL_SIGNATURE_FAILURE: CRL signature failure</b></dt> 
<dd>The signature of the CRL is invalid.</dd> 
<dt><b>X509_V_ERR_CERT_NOT_YET_VALID: certificate is not yet valid</b></dt> 
<dd>The certificate is not yet valid: the &quot;notBefore&quot; date is after the current time.</dd> 
<dt><b>X509_V_ERR_CERT_HAS_EXPIRED: certificate has expired</b></dt> 
<dd>The certificate has expired: that is the &quot;notAfter&quot; date is before the current time.</dd> 
<dt><b>X509_V_ERR_CRL_NOT_YET_VALID: CRL is not yet valid</b></dt> 
<dd>The CRL is not yet valid.</dd> 
<dt><b>X509_V_ERR_CRL_HAS_EXPIRED: CRL has expired</b></dt> 
<dd>The CRL has expired.</dd> 
<dt><b>X509_V_ERR_ERROR_IN_CERT_NOT_BEFORE_FIELD: format error in certificate's notBefore field</b></dt> 
<dd>The certificate &quot;notBefore&quot; field contains an invalid time.</dd> 
<dt><b>X509_V_ERR_ERROR_IN_CERT_NOT_AFTER_FIELD: format error in certificate's notAfter field</b></dt> 
<dd>The certificate &quot;notAfter&quot; field contains an invalid time.</dd> 
<dt><b>X509_V_ERR_ERROR_IN_CRL_LAST_UPDATE_FIELD: format error in CRL's lastUpdate field</b></dt> 
<dd>The CRL <b>lastUpdate</b> field contains an invalid time.</dd> 
<dt><b>X509_V_ERR_ERROR_IN_CRL_NEXT_UPDATE_FIELD: format error in CRL's nextUpdate field</b></dt> 
<dd>The CRL &quot;nextUpdate&quot; field contains an invalid time.</dd> 
<dt><b>X509_V_ERR_OUT_OF_MEM: out of memory</b></dt> 
<dd>An error occurred trying to allocate memory.</dd> 
<dt><b>X509_V_ERR_DEPTH_ZERO_SELF_SIGNED_CERT: self-signed certificate</b></dt> 
<dd>The passed certificate is self-signed and the same certificate cannot be found in the list of trusted certificates.</dd> 
<dt><b>X509_V_ERR_SELF_SIGNED_CERT_IN_CHAIN: self-signed certificate in certificate chain</b></dt> 
<dd>The certificate chain could be built up using the untrusted certificates but no suitable trust anchor (which typically is a self-signed root certificate) could be found in the trust store.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT_LOCALLY: unable to get local issuer certificate</b></dt> 
<dd>The issuer certificate could not be found: this occurs if the issuer certificate of an untrusted certificate cannot be found.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_VERIFY_LEAF_SIGNATURE: unable to verify the first certificate</b></dt> 
<dd>No signatures could be verified because the chain contains only one certificate and it is not self-signed and the <b>X509_V_FLAG_PARTIAL_CHAIN</b> flag is not set.</dd> 
<dt><b>X509_V_ERR_CERT_CHAIN_TOO_LONG: certificate chain too long</b></dt> 
<dd>The certificate chain length is greater than the supplied maximum depth.</dd> 
<dt><b>X509_V_ERR_CERT_REVOKED: certificate revoked</b></dt> 
<dd>The certificate has been revoked.</dd> 
<dt><b>X509_V_ERR_NO_ISSUER_PUBLIC_KEY: issuer certificate doesn't have a public key</b></dt> 
<dd>The issuer certificate does not have a public key.</dd> 
<dt><b>X509_V_ERR_PATH_LENGTH_EXCEEDED: path length constraint exceeded</b></dt> 
<dd>The basicConstraints path-length parameter has been exceeded.</dd> 
<dt><b>X509_V_ERR_INVALID_PURPOSE: unsuitable certificate purpose</b></dt> 
<dd>The target certificate cannot be used for the specified purpose.</dd> 
<dt><b>X509_V_ERR_CERT_UNTRUSTED: certificate not trusted</b></dt> 
<dd>The root CA is not marked as trusted for the specified purpose.</dd> 
<dt><b>X509_V_ERR_CERT_REJECTED: certificate rejected</b></dt> 
<dd>The root CA is marked to reject the specified purpose.</dd> 
<dt><b>X509_V_ERR_SUBJECT_ISSUER_MISMATCH: subject issuer mismatch</b></dt> 
<dd>The current candidate issuer certificate was rejected because its subject name did not match the issuer name of the current certificate.</dd> 
<dt><b>X509_V_ERR_AKID_SKID_MISMATCH: authority and subject key identifier mismatch</b></dt> 
<dd>The current candidate issuer certificate was rejected because its subject key identifier was present and did not match the authority key identifier current certificate.</dd> 
<dt><b>X509_V_ERR_AKID_ISSUER_SERIAL_MISMATCH: authority and issuer serial number mismatch</b></dt> 
<dd>The current candidate issuer certificate was rejected because its issuer name and serial number was present and did not match the authority key identifier of the current certificate.</dd> 
<dt><b>X509_V_ERR_KEYUSAGE_NO_CERTSIGN: key usage does not include certificate signing</b></dt> 
<dd>The current candidate issuer certificate was rejected because its &quot;keyUsage&quot; extension does not permit certificate signing.</dd> 
<dt><b>X509_V_ERR_UNABLE_TO_GET_CRL_ISSUER: unable to get CRL issuer certificate</b></dt> 
<dd>Unable to get CRL issuer certificate.</dd> 
<dt><b>X509_V_ERR_UNHANDLED_CRITICAL_EXTENSION: unhandled critical extension</b></dt> 
<dd>Unhandled critical extension.</dd> 
<dt><b>X509_V_ERR_KEYUSAGE_NO_CRL_SIGN: key usage does not include CRL signing</b></dt> 
<dd>Key usage does not include CRL signing.</dd> 
<dt><b>X509_V_ERR_UNHANDLED_CRITICAL_CRL_EXTENSION: unhandled critical CRL extension</b></dt> 
<dd>Unhandled critical CRL extension.</dd> 
<dt><b>X509_V_ERR_INVALID_NON_CA: invalid non-CA certificate (has CA markings)</b></dt> 
<dd>Invalid non-CA certificate has CA markings.</dd> 
<dt><b>X509_V_ERR_PROXY_PATH_LENGTH_EXCEEDED: proxy path length constraint exceeded</b></dt> 
<dd>Proxy path length constraint exceeded.</dd> 
<dt><b>X509_V_ERR_KEYUSAGE_NO_DIGITAL_SIGNATURE: key usage does not include digital signature</b></dt> 
<dd>Key usage does not include digital signature, and therefore cannot sign certificates.</dd> 
<dt><b>X509_V_ERR_PROXY_CERTIFICATES_NOT_ALLOWED: proxy certificates not allowed, please set the appropriate flag</b></dt> 
<dd>Proxy certificates not allowed unless the <b>X509_V_FLAG_ALLOW_PROXY_CERTS</b> flag is set.</dd> 
<dt><b>X509_V_ERR_INVALID_EXTENSION: invalid or inconsistent certificate extension</b></dt> 
<dd>A certificate extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions.</dd> 
<dt><b>X509_V_ERR_INVALID_POLICY_EXTENSION: invalid or inconsistent certificate policy extension</b></dt> 
<dd>A certificate policies extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions. This error only occurs if policy processing is enabled.</dd> 
<dt><b>X509_V_ERR_NO_EXPLICIT_POLICY: no explicit policy</b></dt> 
<dd>The verification flags were set to require and explicit policy but none was present.</dd> 
<dt><b>X509_V_ERR_DIFFERENT_CRL_SCOPE: different CRL scope</b></dt> 
<dd>The only CRLs that could be found did not match the scope of the certificate.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_EXTENSION_FEATURE: unsupported extension feature</b></dt> 
<dd>Some feature of a certificate extension is not supported. Unused.</dd> 
<dt><b>X509_V_ERR_UNNESTED_RESOURCE: RFC 3779 resource not subset of parent's resources</b></dt> 
<dd>See RFC 3779 for details.</dd> 
<dt><b>X509_V_ERR_PERMITTED_VIOLATION: permitted subtree violation</b></dt> 
<dd>A name constraint violation occurred in the permitted subtrees.</dd> 
<dt><b>X509_V_ERR_EXCLUDED_VIOLATION: excluded subtree violation</b></dt> 
<dd>A name constraint violation occurred in the excluded subtrees.</dd> 
<dt><b>X509_V_ERR_SUBTREE_MINMAX: name constraints minimum and maximum not supported</b></dt> 
<dd>A certificate name constraints extension included a minimum or maximum field: this is not supported.</dd> 
<dt><b>X509_V_ERR_APPLICATION_VERIFICATION: application verification failure</b></dt> 
<dd>An application specific error. This will never be returned unless explicitly set by an application callback.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_CONSTRAINT_TYPE: unsupported name constraint type</b></dt> 
<dd>An unsupported name constraint type was encountered. OpenSSL currently only supports directory name, DNS name, email and URI types.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_CONSTRAINT_SYNTAX: unsupported or invalid name constraint syntax</b></dt> 
<dd>The format of the name constraint is not recognised: for example an email address format of a form not mentioned in RFC3280. This could be caused by a garbage extension or some new feature not currently supported.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_NAME_SYNTAX: unsupported or invalid name syntax</b></dt> 
<dd>Unsupported or invalid name syntax.</dd> 
<dt><b>X509_V_ERR_CRL_PATH_VALIDATION_ERROR: CRL path validation error</b></dt> 
<dd>An error occurred when attempting to verify the CRL path. This error can only happen if extended CRL checking is enabled.</dd> 
<dt><b>X509_V_ERR_PATH_LOOP: path loop</b></dt> 
<dd>Path loop.</dd> 
<dt><b>X509_V_ERR_HOSTNAME_MISMATCH: hostname mismatch</b></dt> 
<dd>Hostname mismatch.</dd> 
<dt><b>X509_V_ERR_EMAIL_MISMATCH: email address mismatch</b></dt> 
<dd>Email address mismatch.</dd> 
<dt><b>X509_V_ERR_IP_ADDRESS_MISMATCH: IP address mismatch</b></dt> 
<dd>IP address mismatch.</dd> 
<dt><b>X509_V_ERR_DANE_NO_MATCH: no matching DANE TLSA records</b></dt> 
<dd>DANE TLSA authentication is enabled, but no TLSA records matched the certificate chain. This error is only possible in <b>openssl-s_client</b>(1).</dd> 
<dt><b>X509_V_ERR_EE_KEY_TOO_SMALL: EE certificate key too weak</b></dt> 
<dd>EE certificate key too weak.</dd> 
<dt><b>X509_V_ERR_CA_KEY_TOO_SMALL: CA certificate key too weak</b></dt> 
<dd>CA certificate key too weak.</dd> 
<dt><b>X509_V_ERR_CA_MD_TOO_WEAK: CA signature digest algorithm too weak</b></dt> 
<dd>CA signature digest algorithm too weak.</dd> 
<dt><b>X509_V_ERR_INVALID_CALL: invalid certificate verification context</b></dt> 
<dd>Invalid certificate verification context.</dd> 
<dt><b>X509_V_ERR_STORE_LOOKUP: issuer certificate lookup error</b></dt> 
<dd>Issuer certificate lookup error.</dd> 
<dt><b>X509_V_ERR_NO_VALID_SCTS: certificate transparency required, but no valid SCTs found</b></dt> 
<dd>Certificate Transparency required, but no valid SCTs found.</dd> 
<dt><b>X509_V_ERR_PROXY_SUBJECT_NAME_VIOLATION: proxy subject name violation</b></dt> 
<dd>Proxy subject name violation.</dd> 
<dt><b>X509_V_ERR_OCSP_VERIFY_NEEDED: OCSP verification needed</b></dt> 
<dd>Returned by the verify callback to indicate an OCSP verification is needed.</dd> 
<dt><b>X509_V_ERR_OCSP_VERIFY_FAILED: OCSP verification failed</b></dt> 
<dd>Returned by the verify callback to indicate OCSP verification failed.</dd> 
<dt><b>X509_V_ERR_OCSP_CERT_UNKNOWN: OCSP unknown cert</b></dt> 
<dd>Returned by the verify callback to indicate that the certificate is not recognized by the OCSP responder.</dd> 
<dt><b>X509_V_ERR_OCSP_RESP_INVALID: OCSP response(s) invalid</b></dt> 
<dd>Returned by the verify callback to indicate that one or more OCSP responses are invalid.</dd> 
<dt><b>X509_V_ERR_OCSP_SIGNATURE_FAILURE: OCSP response signature failure</b></dt> 
<dd>Returned by the verify callback to indicate OCSP response signature verification failed.</dd> 
<dt><b>X509_V_ERR_OCSP_NOT_YET_VALID: OCSP response not yet valid</b> OCSP response not yet valid (contains a date in the future)&gt;</dt> 
<dd>Returned by the verify callback to indicate that OCSP response has a <i>thisUpdate</i> date in the future.</dd> 
<dt><b>X509_V_ERR_OCSP_HAS_EXPIRED: OCSP response has expired</b></dt> 
<dd>Returned by the verify callback to indicate that the OCSP response has expired.</dd> 
<dt><b>X509_V_ERR_OCSP_NO_RESPONSE: no OCSP response available for certificate</b></dt> 
<dd>Returned by the verify callback to indicate that no OCSP response is available for the certificate.</dd> 
<dt><b>X509_V_ERR_UNSUPPORTED_SIGNATURE_ALGORITHM: unsupported signature algorithm</b></dt> 
<dd>Cannot find certificate signature algorithm.</dd> 
<dt><b>X509_V_ERR_SIGNATURE_ALGORITHM_MISMATCH: subject signature algorithm and issuer public key algorithm mismatch</b></dt> 
<dd>The issuer's public key is not of the type required by the signature in the subject's certificate.</dd> 
<dt><b>X509_V_ERR_SIGNATURE_ALGORITHM_INCONSISTENCY: cert info signature and signature algorithm mismatch</b></dt> 
<dd>The algorithm given in the certificate info is inconsistent <br/> with the one used for the certificate signature.</dd> 
<dt><b>X509_V_ERR_INVALID_CA: invalid CA certificate</b></dt> 
<dd>A CA certificate is invalid. Either it is not a CA or its extensions are not consistent with the supplied purpose.</dd> 
<dt><b>X509_V_ERR_RPK_UNTRUSTED: raw public key untrusted, no trusted keys configured</b></dt> 
<dd>No TLS records were configured to validate the raw public key, or DANE was not enabled on the connection.</dd> 
<dt><b>X509_V_ERR_MISSING_AUTHORITY_KEY_IDENTIFIER: AKID is missing</b></dt> 
<dd>Missing Authority Key Identifier.</dd> 
<dt><b>X509_V_ERR_EMPTY_AUTHORITY_KEY_IDENTIFIER: AKID has no attributes</b></dt> 
<dd>Authority Key Identifier has no attributes.</dd> 
<dt><b>X509_V_ERR_AKID_ISSUER_SERIAL_NOT_PAIRED: issuer and serial number must be paired</b></dt> 
<dd>Authority Key Identifier issuer and serial number must be paired.</dd>
</dl> <h2>NOTES</h2>
<p>The above functions should be used instead of directly referencing the fields in the <b>X509_VERIFY_CTX</b> structure.</p>
<p>In versions of OpenSSL before 1.0 the current certificate returned by <b>X509_STORE_CTX_get_current_cert()</b> was never NULL. Applications should check the return value before printing out any debugging information relating to the current certificate.</p>
<p>If an unrecognised error code is passed to <b>X509_verify_cert_error_string()</b> the numerical value of the unknown code is returned in a static buffer. This is not thread safe but will never happen unless an invalid code is passed.</p> <h2>BUGS</h2>
<p>Previous versions of this documentation swapped the meaning of the <b>X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT</b> and <b>X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT_LOCALLY</b> error codes.</p> <h2>SEE ALSO</h2>
<p><b>X509_verify_cert</b>(3), <b>X509_STORE_CTX_verify</b>(3), <b>X509_up_ref</b>(3), <b>X509_free</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
