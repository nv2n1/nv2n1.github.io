---
title: "OSSL_CMP_SRV_CTX_set_send_unprotected_errors(3)"
name: "ossl_cmp_srv_ctx_set_send_unprotected_errors"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_srv_ctx_set_send_unprotected_errors/"
description: "OSSL_CMP_SRV_process_request, OSSL_CMP_CTX_server_perform, OSSL_CMP_SRV_CTX_new, OSSL_CMP_SRV_CTX_free, OSSL_CMP_SRV_cert_request_cb_t, OSSL_CMP_SRV_rr_cb_t, OSSL_CMP_SRV_certConf_cb_t, OSSL_CMP_SRV_genm_cb_t, OSSL_CMP_SRV_error_cb_t, OSSL_CMP_SRV_pollReq_cb_t, OSSL_CMP_SRV_CTX_init, OSSL_CMP_SRV_delayed_delivery_cb_t, OSSL_CMP_SRV_clean_transaction_cb_t, OSSL_CMP_SRV_CTX_init_trans, OSSL_CMP_SRV_CTX_get0_cmp_ctx, OSSL_CMP_SRV_CTX_get0_custom_ctx, OSSL_CMP_SRV_CTX_set_send_unprotected_errors, OSSL_CMP_SRV_CTX_set_accept_unprotected, OSSL_CMP_SRV_CTX_set_accept_raverified, OSSL_CMP_SRV_CTX_set_grant_implicit_confirm – generic functions to set up and control a CMP server"
---

<p>OSSL_CMP_SRV_process_request, OSSL_CMP_CTX_server_perform, OSSL_CMP_SRV_CTX_new, OSSL_CMP_SRV_CTX_free, OSSL_CMP_SRV_cert_request_cb_t, OSSL_CMP_SRV_rr_cb_t, OSSL_CMP_SRV_certConf_cb_t, OSSL_CMP_SRV_genm_cb_t, OSSL_CMP_SRV_error_cb_t, OSSL_CMP_SRV_pollReq_cb_t, OSSL_CMP_SRV_CTX_init, OSSL_CMP_SRV_delayed_delivery_cb_t, OSSL_CMP_SRV_clean_transaction_cb_t, OSSL_CMP_SRV_CTX_init_trans, OSSL_CMP_SRV_CTX_get0_cmp_ctx, OSSL_CMP_SRV_CTX_get0_custom_ctx, OSSL_CMP_SRV_CTX_set_send_unprotected_errors, OSSL_CMP_SRV_CTX_set_accept_unprotected, OSSL_CMP_SRV_CTX_set_accept_raverified, OSSL_CMP_SRV_CTX_set_grant_implicit_confirm - generic functions to set up and control a CMP server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 OSSL_CMP_MSG *OSSL_CMP_SRV_process_request(OSSL_CMP_SRV_CTX *srv_ctx,
                                            const OSSL_CMP_MSG *req);
 OSSL_CMP_MSG *OSSL_CMP_CTX_server_perform(OSSL_CMP_CTX *client_ctx,
                                           const OSSL_CMP_MSG *req);
 OSSL_CMP_SRV_CTX *OSSL_CMP_SRV_CTX_new(OSSL_LIB_CTX *libctx, const char *propq);
 void OSSL_CMP_SRV_CTX_free(OSSL_CMP_SRV_CTX *srv_ctx);
 typedef OSSL_CMP_PKISI *(*OSSL_CMP_SRV_cert_request_cb_t)(
                                                 OSSL_CMP_SRV_CTX *srv_ctx,
                                                 const OSSL_CMP_MSG *req,
                                                 int certReqId,
                                                 const OSSL_CRMF_MSG *crm,
                                                 const X509_REQ *p10,
                                                 X509 **certOut,
                                                 STACK_OF(X509) **chainOut,
                                                 STACK_OF(X509) **caPubs);
 typedef OSSL_CMP_PKISI *(*OSSL_CMP_SRV_rr_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                                 const OSSL_CMP_MSG *req,
                                                 const X509_NAME *issuer,
                                                 const ASN1_INTEGER *serial);
 typedef int (*OSSL_CMP_SRV_genm_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                       const OSSL_CMP_MSG *req,
                                       STACK_OF(OSSL_CMP_ITAV) *in,
                                       STACK_OF(OSSL_CMP_ITAV) **out);
 typedef void (*OSSL_CMP_SRV_error_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                         const OSSL_CMP_MSG *req,
                                         const OSSL_CMP_PKISI *statusInfo,
                                         const ASN1_INTEGER *errorCode,
                                         const OSSL_CMP_PKIFREETEXT *errorDetails);
 typedef int (*OSSL_CMP_SRV_certConf_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                           const OSSL_CMP_MSG *req,
                                           int certReqId,
                                           const ASN1_OCTET_STRING *certHash,
                                           const OSSL_CMP_PKISI *si);
 typedef int (*OSSL_CMP_SRV_pollReq_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                          const OSSL_CMP_MSG *req,
                                          int certReqId,
                                          OSSL_CMP_MSG **certReq,
                                          int64_t *check_after);
 int OSSL_CMP_SRV_CTX_init(OSSL_CMP_SRV_CTX *srv_ctx, void *custom_ctx,
                           OSSL_CMP_SRV_cert_request_cb_t process_cert_request,
                           OSSL_CMP_SRV_rr_cb_t process_rr,
                           OSSL_CMP_SRV_genm_cb_t process_genm,
                           OSSL_CMP_SRV_error_cb_t process_error,
                           OSSL_CMP_SRV_certConf_cb_t process_certConf,
                           OSSL_CMP_SRV_pollReq_cb_t process_pollReq);
 typedef int (*OSSL_CMP_SRV_delayed_delivery_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                                   const OSSL_CMP_MSG *req);
 typedef int (*OSSL_CMP_SRV_clean_transaction_cb_t)(OSSL_CMP_SRV_CTX *srv_ctx,
                                                    const ASN1_OCTET_STRING *id);
 int OSSL_CMP_SRV_CTX_init_trans(OSSL_CMP_SRV_CTX *srv_ctx,
                                 OSSL_CMP_SRV_delayed_delivery_cb_t delay,
                                 OSSL_CMP_SRV_clean_transaction_cb_t clean);
 OSSL_CMP_CTX *OSSL_CMP_SRV_CTX_get0_cmp_ctx(const OSSL_CMP_SRV_CTX *srv_ctx);
 void *OSSL_CMP_SRV_CTX_get0_custom_ctx(const OSSL_CMP_SRV_CTX *srv_ctx);
 int OSSL_CMP_SRV_CTX_set_send_unprotected_errors(OSSL_CMP_SRV_CTX *srv_ctx,
                                                  int val);
 int OSSL_CMP_SRV_CTX_set_accept_unprotected(OSSL_CMP_SRV_CTX *srv_ctx, int val);
 int OSSL_CMP_SRV_CTX_set_accept_raverified(OSSL_CMP_SRV_CTX *srv_ctx, int val);
 int OSSL_CMP_SRV_CTX_set_grant_implicit_confirm(OSSL_CMP_SRV_CTX *srv_ctx,
                                                 int val);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CMP_SRV_process_request()</b> implements the generic core aspects of Certificate Management Protocol (CMP) servers. Its arguments are the <b>OSSL_CMP_SRV_CTX</b> <i>srv_ctx</i> and a CMP request message <i>req</i>. It does the typical generic checks on <i>req</i>, calls the respective callback function (if present) for more specific processing, and then assembles a response message, which may be a CMP error message.</p>
<p>Since <b>OSSL_CMP_SRV_process_request()</b> handles only a single CMP request message, it may need to be called multiple times until a CMP transaction has ended. If after return of the function the expression <i>OSSL_CMP_CTX_get_status(OSSL_CMP_SRV_CTX_get0_cmp_ctx(srv_ctx))</i> yields -1 then the function has closed the current transaction, which may be due to normal successful end of the transaction or due to an error. Otherwise, it should be called again with the next request message of the same transaction (which can be a certificate confirmation or a poll request message). The function should not be called by multiple threads sharing the same <i>srv_ctx</i> without explicitly serialising the calls; calling it in parallel leads to undefined behavior. When an earlier call did not yet finish the respective transaction, calling it in an interleaved way with a new request belonging to a different transaction will abort the earlier transaction and begin the new one.</p>
<p><b>OSSL_CMP_CTX_server_perform()</b> is an interface to <b>OSSL_CMP_SRV_process_request()</b> that can be used by a CMP client in the same way as <b>OSSL_CMP_MSG_http_perform</b>(3). In particular, the first parameter <i>client_ctx</i> is the <b>OSSL_CMP_CTX</b> of the client. The <b>OSSL_CMP_SRV_CTX</b> must be set as <i>transfer_cb_arg</i> of <i>client_ctx</i>.</p>
<p><b>OSSL_CMP_SRV_CTX_new()</b> creates and initializes an <b>OSSL_CMP_SRV_CTX</b> structure associated with the library context <i>libctx</i> and property query string <i>propq</i>, both of which may be NULL to select the defaults.</p>
<p><b>OSSL_CMP_SRV_CTX_free()</b> deletes the given <i>srv_ctx</i>. If the argument is NULL, nothing is done.</p>
<p><b>OSSL_CMP_SRV_CTX_init()</b> sets in the given <i>srv_ctx</i> a custom server context pointer as well as callback functions performing the specific processing of CMP certificate requests, revocation requests, certificate confirmation requests, general messages, error messages, and poll requests. All arguments except <i>srv_ctx</i> may be NULL. If a callback for some message type is not given this means that the respective type of CMP message is not supported by the server.</p>
<p><b>OSSL_CMP_SRV_CTX_init_trans()</b> sets in <i>srv_ctx</i> the optional callback functions for initiating delayed delivery and cleaning up a transaction. If the &lt;delay&gt; function is NULL then delivery of responses is never delayed. Otherwise <i>delay</i> takes a custom server context and a request message as input. It must return 1 if delivery of the respective response shall be delayed, 0 if not, and -1 on error. If the &lt;clean&gt; function is NULL then no specific cleanup is performed. Otherwise <i>clean</i> takes a custom server context and a transaction ID pointer as input, where the pointer is NULL in case a new transaction is being started and otherwise provides the ID of the transaction being terminated. The &lt;clean&gt; function should reset the respective portions of the state and free related memory. It must return 1 on success and 0 on error.</p>
<p><b>OSSL_CMP_SRV_CTX_get0_cmp_ctx()</b> returns the <b>OSSL_CMP_CTX</b> from the <i>srv_ctx</i>.</p>
<p><b>OSSL_CMP_SRV_CTX_get0_custom_ctx()</b> returns the custom server context from <i>srv_ctx</i> that has been set using <b>OSSL_CMP_SRV_CTX_init()</b>.</p>
<p><b>OSSL_CMP_SRV_CTX_set_send_unprotected_errors()</b> enables sending error messages and other forms of negative responses unprotected.</p>
<p><b>OSSL_CMP_SRV_CTX_set_accept_unprotected()</b> enables acceptance of requests without protection of with invalid protection.</p>
<p><b>OSSL_CMP_SRV_CTX_set_accept_raverified()</b> enables acceptance of ir/cr/kur messages with POPO 'RAVerified'.</p>
<p><b>OSSL_CMP_SRV_CTX_set_grant_implicit_confirm()</b> enables granting implicit confirmation of newly enrolled certificates if requested.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810 (and CRMF in RFC 4211).</p>
<p>Like the OpenSSL CMP client, the CMP server implementation documented here focuses on the Lightweight CMP Profile (RFC 9483). Among other things, this implies that only commonly used CMP message types are supported and that each CMP message may not contain multiple certificate requests or responses.</p>
<p>So far, this server implementation is single-threaded and should not be called in parallel for any given <b>OSSL_CMP_SRV_CTX</b> <i>srv_ctx</i>. It can handle only one CMP transaction at a time (which, of course, is not a problem for transactions consisting of just a single request/response message pair).</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_SRV_process_request()</b> returns a CMP response message, which may be an error message, or NULL on internal errors that preclude producing a response.</p>
<p><b>OSSL_CMP_SRV_CTX_new()</b> returns a <b>OSSL_CMP_SRV_CTX</b> structure on success, NULL on error.</p>
<p><b>OSSL_CMP_SRV_CTX_free()</b> does not return a value.</p>
<p><b>OSSL_CMP_SRV_CTX_get0_cmp_ctx()</b> returns a <b>OSSL_CMP_CTX</b> structure on success, NULL on error.</p>
<p><b>OSSL_CMP_SRV_CTX_get0_custom_ctx()</b> returns the custom server context that has been set using <b>OSSL_CMP_SRV_CTX_init()</b>.</p>
<p>All other functions return 1 on success, 0 on error.</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p>
<p><b>OSSL_CMP_SRV_CTX_init_trans()</b> supporting delayed delivery of all types of response messages was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
