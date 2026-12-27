---
title: "OCSP_set_max_response_length(3)"
name: "ocsp_set_max_response_length"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsp_set_max_response_length/"
description: "OCSP_REQ_CTX, OCSP_sendreq_new, OCSP_sendreq_nbio, OCSP_sendreq_bio, OCSP_REQ_CTX_i2d, OCSP_REQ_CTX_add1_header, OCSP_REQ_CTX_free, OCSP_set_max_response_length, OCSP_REQ_CTX_set1_req – OCSP responder query functions"
---

<p>OCSP_REQ_CTX, OCSP_sendreq_new, OCSP_sendreq_nbio, OCSP_sendreq_bio, OCSP_REQ_CTX_i2d, OCSP_REQ_CTX_add1_header, OCSP_REQ_CTX_free, OCSP_set_max_response_length, OCSP_REQ_CTX_set1_req – OCSP responder query functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ocsp.h&gt;
 OSSL_HTTP_REQ_CTX *OCSP_sendreq_new(BIO *io, const char *path,
                                     const OCSP_REQUEST *req, int buf_size);
 OCSP_RESPONSE *OCSP_sendreq_bio(BIO *io, const char *path, OCSP_REQUEST *req);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> typedef OSSL_HTTP_REQ_CTX OCSP_REQ_CTX;
 int OCSP_sendreq_nbio(OCSP_RESPONSE **presp, OSSL_HTTP_REQ_CTX *rctx);
 int OCSP_REQ_CTX_i2d(OCSP_REQ_CT *rctx, const ASN1_ITEM *it, ASN1_VALUE *req);
 int OCSP_REQ_CTX_add1_header(OCSP_REQ_CT *rctx,
                              const char *name, const char *value);
 void OCSP_REQ_CTX_free(OCSP_REQ_CTX *rctx);
 void OCSP_set_max_response_length(OCSP_REQ_CT *rctx, unsigned long len);
 int OCSP_REQ_CTX_set1_req(OCSP_REQ_CTX *rctx, const OCSP_REQUEST *req);</code></pre><h2>DESCRIPTION</h2>
<p>These functions perform an OCSP POST request / response transfer over HTTP, using the HTTP request functions described in <b>OSSL_HTTP_REQ_CTX</b>(3).</p>
<p>The function <b>OCSP_sendreq_new()</b> builds a complete <b>OSSL_HTTP_REQ_CTX</b> structure with the <b>BIO</b> <i>io</i> to be used for requests and response, the URL path <i>path</i>, optionally the OCSP request <i>req</i>, and a response header maximum line length of <i>buf_size</i>. If <i>buf_size</i> is zero a default value of 4KiB is used. The <i>req</i> may be set to NULL and provided later using <b>OCSP_REQ_CTX_set1_req()</b> or <b>OSSL_HTTP_REQ_CTX_set1_req</b>(3). The <i>io</i> and <i>path</i> arguments to <b>OCSP_sendreq_new()</b> correspond to the components of the URL. For example if the responder URL is &quot;http://example.com/ocspreq&quot; the BIO <i>io</i> should haven been connected to host &quot;example.com&quot; on port 80 and <i>path</i> should be set to &quot;/ocspreq&quot;.</p>
<p><b>OCSP_sendreq_nbio()</b> attempts to send the request prepared in <i>rctx</i> and to gather the response via HTTP, using the BIO <i>io</i> and <i>path</i> that were given when calling <b>OCSP_sendreq_new()</b>. If the operation gets completed it assigns the response, a pointer to a <b>OCSP_RESPONSE</b> structure, in <i>*presp</i>. The function may need to be called again if its result is -1, which indicates <b>BIO_should_retry</b>(3). In such a case it is advisable to sleep a little in between, using <b>BIO_wait</b>(3) on the read BIO to prevent a busy loop.</p>
<p><b>OCSP_sendreq_bio()</b> combines <b>OCSP_sendreq_new()</b> with as many calls of <b>OCSP_sendreq_nbio()</b> as needed and then <b>OCSP_REQ_CTX_free()</b>, with a response header maximum line length 4k. It waits indefinitely on a response. It does not support setting a timeout or adding headers and is retained for compatibility; use <b>OSSL_HTTP_transfer</b>(3) instead.</p>
<p>OCSP_REQ_CTX_i2d(rctx, it, req) is equivalent to the following:</p>

<pre>  OSSL_HTTP_REQ_CTX_set1_req(rctx, &quot;application/ocsp-request&quot;, it, req)
</pre>
<p>OCSP_REQ_CTX_set1_req(rctx, req) is equivalent to the following:</p>

<pre> OSSL_HTTP_REQ_CTX_set1_req(rctx, &quot;application/ocsp-request&quot;,
                            ASN1_ITEM_rptr(OCSP_REQUEST),
                            (const ASN1_VALUE *)req)
</pre>
<p>The deprecated type and the remaining deprecated functions have been superseded by the following equivalents: <b>OCSP_REQ_CTX</b> by <b>OSSL_HTTP_REQ_CTX</b>(3), <b>OCSP_REQ_CTX_add1_header()</b> by <b>OSSL_HTTP_REQ_CTX_add1_header</b>(3), <b>OCSP_REQ_CTX_free()</b> by <b>OSSL_HTTP_REQ_CTX_free</b>(3), and <b>OCSP_set_max_response_length()</b> by <b>OSSL_HTTP_REQ_CTX_set_max_response_length</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>OCSP_sendreq_new()</b> returns a valid <b>OSSL_HTTP_REQ_CTX</b> structure or NULL if an error occurred.</p>
<p><b>OCSP_sendreq_nbio()</b> returns 1 for success, 0 on error, -1 if retry is needed.</p>
<p><b>OCSP_sendreq_bio()</b> returns the <b>OCSP_RESPONSE</b> structure sent by the responder or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_HTTP_REQ_CTX</b>(3), <b>OSSL_HTTP_transfer</b>(3), <b>OCSP_cert_to_id</b>(3), <b>OCSP_request_add1_nonce</b>(3), <b>OCSP_REQUEST_new</b>(3), <b>OCSP_resp_find_status</b>(3), <b>OCSP_response_status</b>(3)</p> <h2>HISTORY</h2>
<p><b>OCSP_REQ_CTX</b>, <b>OCSP_REQ_CTX_i2d()</b>, <b>OCSP_REQ_CTX_add1_header()</b>, <b>OCSP_REQ_CTX_free()</b>, <b>OCSP_set_max_response_length()</b>, and <b>OCSP_REQ_CTX_set1_req()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
