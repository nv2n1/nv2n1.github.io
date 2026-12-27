---
title: "OCSP_RESPID_set_by_key_ex(3)"
name: "ocsp_respid_set_by_key_ex"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsp_respid_set_by_key_ex/"
description: "OCSP_response_status, OCSP_response_get1_basic, OCSP_response_create, OCSP_RESPONSE_free, OCSP_RESPID_set_by_name, OCSP_RESPID_set_by_key_ex, OCSP_RESPID_set_by_key, OCSP_RESPID_match_ex, OCSP_RESPID_match, OCSP_basic_sign, OCSP_basic_sign_ctx – OCSP response functions"
---

<p>OCSP_response_status, OCSP_response_get1_basic, OCSP_response_create, OCSP_RESPONSE_free, OCSP_RESPID_set_by_name, OCSP_RESPID_set_by_key_ex, OCSP_RESPID_set_by_key, OCSP_RESPID_match_ex, OCSP_RESPID_match, OCSP_basic_sign, OCSP_basic_sign_ctx - OCSP response functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ocsp.h&gt;
 int OCSP_response_status(OCSP_RESPONSE *resp);
 OCSP_BASICRESP *OCSP_response_get1_basic(OCSP_RESPONSE *resp);
 OCSP_RESPONSE *OCSP_response_create(int status, OCSP_BASICRESP *bs);
 void OCSP_RESPONSE_free(OCSP_RESPONSE *resp);
 int OCSP_RESPID_set_by_name(OCSP_RESPID *respid, X509 *cert);
 int OCSP_RESPID_set_by_key_ex(OCSP_RESPID *respid, X509 *cert,
                               OSSL_LIB_CTX *libctx, const char *propq);
 int OCSP_RESPID_set_by_key(OCSP_RESPID *respid, X509 *cert);
 int OCSP_RESPID_match_ex(OCSP_RESPID *respid, X509 *cert, OSSL_LIB_CTX *libctx,
                          const char *propq);
 int OCSP_RESPID_match(OCSP_RESPID *respid, X509 *cert);
 int OCSP_basic_sign(OCSP_BASICRESP *brsp, X509 *signer, EVP_PKEY *key,
                     const EVP_MD *dgst, const STACK_OF(X509) *certs,
                     unsigned long flags);
 int OCSP_basic_sign_ctx(OCSP_BASICRESP *brsp, X509 *signer, EVP_MD_CTX *ctx,
                         const STACK_OF(X509) *certs, unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>OCSP_response_status()</b> returns the OCSP response status of <i>resp</i>. It returns one of the values: <i>OCSP_RESPONSE_STATUS_SUCCESSFUL</i>, <i>OCSP_RESPONSE_STATUS_MALFORMEDREQUEST</i>, <i>OCSP_RESPONSE_STATUS_INTERNALERROR</i>, <i>OCSP_RESPONSE_STATUS_TRYLATER</i> <i>OCSP_RESPONSE_STATUS_SIGREQUIRED</i>, or <i>OCSP_RESPONSE_STATUS_UNAUTHORIZED</i>.</p>
<p><b>OCSP_response_get1_basic()</b> decodes and returns the <i>OCSP_BASICRESP</i> structure contained in <i>resp</i>.</p>
<p><b>OCSP_response_create()</b> creates and returns an <i>OCSP_RESPONSE</i> structure for <i>status</i> and optionally including basic response <i>bs</i>.</p>
<p><b>OCSP_RESPONSE_free()</b> frees up OCSP response <i>resp</i>. If the argument is NULL, nothing is done.</p>
<p><b>OCSP_RESPID_set_by_name()</b> sets the name of the OCSP_RESPID to be the same as the subject name in the supplied X509 certificate <i>cert</i> for the OCSP responder.</p>
<p><b>OCSP_RESPID_set_by_key_ex()</b> sets the key of the OCSP_RESPID to be the same as the key in the supplied X509 certificate <i>cert</i> for the OCSP responder. The key is stored as a SHA1 hash. To calculate the hash the SHA1 algorithm is fetched using the library ctx <i>libctx</i> and the property query string <i>propq</i> (see &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information).</p>
<p><b>OCSP_RESPID_set_by_key()</b> does the same as <b>OCSP_RESPID_set_by_key_ex()</b> except that the default library context is used with an empty property query string.</p>
<p>Note that an OCSP_RESPID can only have one of the name, or the key set. Calling <b>OCSP_RESPID_set_by_name()</b> or <b>OCSP_RESPID_set_by_key()</b> will clear any existing setting.</p>
<p><b>OCSP_RESPID_match_ex()</b> tests whether the OCSP_RESPID given in <i>respid</i> matches with the X509 certificate <i>cert</i> based on the SHA1 hash. To calculate the hash the SHA1 algorithm is fetched using the library ctx <i>libctx</i> and the property query string <i>propq</i> (see &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information).</p>
<p><b>OCSP_RESPID_match()</b> does the same as <b>OCSP_RESPID_match_ex()</b> except that the default library context is used with an empty property query string.</p>
<p><b>OCSP_basic_sign()</b> signs OCSP response <i>brsp</i> using certificate <i>signer</i>, private key <i>key</i>, digest <i>dgst</i> and additional certificates <i>certs</i>. If the <i>flags</i> option <i>OCSP_NOCERTS</i> is set then no certificates will be included in the response. If the <i>flags</i> option <i>OCSP_RESPID_KEY</i> is set then the responder is identified by key ID rather than by name. <b>OCSP_basic_sign_ctx()</b> also signs OCSP response <i>brsp</i> but uses the parameters contained in digest context <i>ctx</i>.</p> <h2>RETURN VALUES</h2>
<p><b>OCSP_RESPONSE_status()</b> returns a status value.</p>
<p><b>OCSP_response_get1_basic()</b> returns an <i>OCSP_BASICRESP</i> structure pointer or <i>NULL</i> if an error occurred.</p>
<p><b>OCSP_response_create()</b> returns an <i>OCSP_RESPONSE</i> structure pointer or <i>NULL</i> if an error occurred.</p>
<p><b>OCSP_RESPONSE_free()</b> does not return a value.</p>
<p><b>OCSP_RESPID_set_by_name()</b>, <b>OCSP_RESPID_set_by_key()</b>, <b>OCSP_basic_sign()</b>, and <b>OCSP_basic_sign_ctx()</b> return 1 on success or 0 on failure.</p>
<p><b>OCSP_RESPID_match()</b> returns 1 if the OCSP_RESPID and the X509 certificate match or 0 otherwise.</p> <h2>NOTES</h2>
<p><b>OCSP_response_get1_basic()</b> is only called if the status of a response is <i>OCSP_RESPONSE_STATUS_SUCCESSFUL</i>.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7) <b>OCSP_cert_to_id</b>(3) <b>OCSP_request_add1_nonce</b>(3) <b>OCSP_REQUEST_new</b>(3) <b>OCSP_resp_find_status</b>(3) <b>OCSP_sendreq_new</b>(3) <b>OCSP_RESPID_new</b>(3) <b>OCSP_RESPID_free</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>OCSP_RESPID_set_by_name()</b>, <b>OCSP_RESPID_set_by_key()</b> and <b>OCSP_RESPID_match()</b> functions were added in OpenSSL 1.1.0a.</p>
<p>The <b>OCSP_basic_sign_ctx()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
