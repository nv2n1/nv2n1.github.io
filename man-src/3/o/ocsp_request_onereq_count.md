---
title: "OCSP_request_onereq_count(3)"
name: "ocsp_request_onereq_count"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsp_request_onereq_count/"
description: "OCSP_REQUEST_new, OCSP_REQUEST_free, OCSP_request_add0_id, OCSP_request_sign, OCSP_request_add1_cert, OCSP_request_onereq_count, OCSP_request_onereq_get0 – OCSP request functions"
---

<p>OCSP_REQUEST_new, OCSP_REQUEST_free, OCSP_request_add0_id, OCSP_request_sign, OCSP_request_add1_cert, OCSP_request_onereq_count, OCSP_request_onereq_get0 – OCSP request functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ocsp.h&gt;
 OCSP_REQUEST *OCSP_REQUEST_new(void);
 void OCSP_REQUEST_free(OCSP_REQUEST *req);
 OCSP_ONEREQ *OCSP_request_add0_id(OCSP_REQUEST *req, OCSP_CERTID *cid);
 int OCSP_request_sign(OCSP_REQUEST *req,
                       X509 *signer, EVP_PKEY *key, const EVP_MD *dgst,
                       const STACK_OF(X509) *certs, unsigned long flags);
 int OCSP_request_add1_cert(OCSP_REQUEST *req, X509 *cert);
 int OCSP_request_onereq_count(OCSP_REQUEST *req);
 OCSP_ONEREQ *OCSP_request_onereq_get0(OCSP_REQUEST *req, int i);</code></pre><h2>DESCRIPTION</h2>
<p><b>OCSP_REQUEST_new()</b> allocates and returns an empty <b>OCSP_REQUEST</b> structure.</p>
<p><b>OCSP_REQUEST_free()</b> frees up the request structure <b>req</b>. If the argument is NULL, nothing is done.</p>
<p><b>OCSP_request_add0_id()</b> adds certificate ID <b>cid</b> to <b>req</b>. It returns the <b>OCSP_ONEREQ</b> structure added so an application can add additional extensions to the request. The <b>id</b> parameter <b>MUST NOT</b> be freed up after the operation.</p>
<p><b>OCSP_request_sign()</b> signs OCSP request <b>req</b> using certificate <b>signer</b>, private key <b>key</b>, digest <b>dgst</b> and additional certificates <b>certs</b>. If the <b>flags</b> option <b>OCSP_NOCERTS</b> is set then no certificates will be included in the request.</p>
<p><b>OCSP_request_add1_cert()</b> adds certificate <b>cert</b> to request <b>req</b>. The application is responsible for freeing up <b>cert</b> after use.</p>
<p><b>OCSP_request_onereq_count()</b> returns the total number of <b>OCSP_ONEREQ</b> structures in <b>req</b>.</p>
<p><b>OCSP_request_onereq_get0()</b> returns an internal pointer to the <b>OCSP_ONEREQ</b> contained in <b>req</b> of index <b>i</b>. The index value <b>i</b> runs from 0 to OCSP_request_onereq_count(req) - 1.</p> <h2>RETURN VALUES</h2>
<p><b>OCSP_REQUEST_new()</b> returns an empty <b>OCSP_REQUEST</b> structure or <b>NULL</b> if an error occurred.</p>
<p><b>OCSP_request_add0_id()</b> returns the <b>OCSP_ONEREQ</b> structure containing <b>cid</b> or <b>NULL</b> if an error occurred.</p>
<p><b>OCSP_request_sign()</b> and <b>OCSP_request_add1_cert()</b> return 1 for success and 0 for failure.</p>
<p><b>OCSP_request_onereq_count()</b> returns the total number of <b>OCSP_ONEREQ</b> structures in <b>req</b> and -1 on error.</p>
<p><b>OCSP_request_onereq_get0()</b> returns a pointer to an <b>OCSP_ONEREQ</b> structure or <b>NULL</b> if the index value is out or range.</p> <h2>NOTES</h2>
<p>An OCSP request structure contains one or more <b>OCSP_ONEREQ</b> structures corresponding to each certificate.</p>
<p><b>OCSP_request_onereq_count()</b> and <b>OCSP_request_onereq_get0()</b> are mainly used by OCSP responders.</p> <h2>EXAMPLES</h2>
<p>Create an <b>OCSP_REQUEST</b> structure for certificate <b>cert</b> with issuer <b>issuer</b>:</p>

<pre> OCSP_REQUEST *req;
 OCSP_ID *cid;
 req = OCSP_REQUEST_new();
 if (req == NULL)
    /* error */
 cid = OCSP_cert_to_id(EVP_sha1(), cert, issuer);
 if (cid == NULL)
    /* error */
 if (OCSP_REQUEST_add0_id(req, cid) == NULL)
    /* error */
 /* Do something with req, e.g. query responder */
 OCSP_REQUEST_free(req);
</pre> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>OCSP_cert_to_id</b>(3), <b>OCSP_request_add1_nonce</b>(3), <b>OCSP_resp_find_status</b>(3), <b>OCSP_response_status</b>(3), <b>OCSP_sendreq_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
