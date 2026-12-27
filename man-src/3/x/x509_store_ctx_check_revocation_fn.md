---
title: "X509_STORE_CTX_check_revocation_fn(3)"
name: "x509_store_ctx_check_revocation_fn"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_ctx_check_revocation_fn/"
description: "X509_STORE_set_lookup_crls_cb, X509_STORE_set_verify_func, X509_STORE_get_cleanup, X509_STORE_set_cleanup, X509_STORE_get_lookup_crls, X509_STORE_set_lookup_crls, X509_STORE_get_lookup_certs, X509_STORE_set_lookup_certs, X509_STORE_get_check_policy, X509_STORE_set_check_policy, X509_STORE_get_cert_crl, X509_STORE_set_cert_crl, X509_STORE_get_check_crl, X509_STORE_set_check_crl, X509_STORE_get_get_crl, X509_STORE_set_get_crl, X509_STORE_get_check_revocation, X509_STORE_set_check_revocation, X509_STORE_get_check_issued, X509_STORE_set_check_issued, X509_STORE_CTX_get1_issuer, X509_STORE_get_get_issuer, X509_STORE_set_get_issuer, X509_STORE_CTX_get_verify, X509_STORE_set_verify, X509_STORE_get_verify_cb, X509_STORE_set_verify_cb_func, X509_STORE_set_verify_cb, X509_STORE_CTX_cert_crl_fn, X509_STORE_CTX_check_crl_fn, X509_STORE_CTX_check_issued_fn, X509_STORE_CTX_check_policy_fn, X509_STORE_CTX_check_revocation_fn, X509_STORE_CTX_cleanup_fn, X509_STORE_CTX_get_crl_fn, X509_STORE_CTX_get_issuer_fn, X509_STORE_CTX_lookup_certs_fn, X509_STORE_CTX_lookup_crls_fn – set verification callback"
---

<p>X509_STORE_set_lookup_crls_cb, X509_STORE_set_verify_func, X509_STORE_get_cleanup, X509_STORE_set_cleanup, X509_STORE_get_lookup_crls, X509_STORE_set_lookup_crls, X509_STORE_get_lookup_certs, X509_STORE_set_lookup_certs, X509_STORE_get_check_policy, X509_STORE_set_check_policy, X509_STORE_get_cert_crl, X509_STORE_set_cert_crl, X509_STORE_get_check_crl, X509_STORE_set_check_crl, X509_STORE_get_get_crl, X509_STORE_set_get_crl, X509_STORE_get_check_revocation, X509_STORE_set_check_revocation, X509_STORE_get_check_issued, X509_STORE_set_check_issued, X509_STORE_CTX_get1_issuer, X509_STORE_get_get_issuer, X509_STORE_set_get_issuer, X509_STORE_CTX_get_verify, X509_STORE_set_verify, X509_STORE_get_verify_cb, X509_STORE_set_verify_cb_func, X509_STORE_set_verify_cb, X509_STORE_CTX_cert_crl_fn, X509_STORE_CTX_check_crl_fn, X509_STORE_CTX_check_issued_fn, X509_STORE_CTX_check_policy_fn, X509_STORE_CTX_check_revocation_fn, X509_STORE_CTX_cleanup_fn, X509_STORE_CTX_get_crl_fn, X509_STORE_CTX_get_issuer_fn, X509_STORE_CTX_lookup_certs_fn, X509_STORE_CTX_lookup_crls_fn - set verification callback</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 typedef int (*X509_STORE_CTX_get_issuer_fn)(X509 **issuer,
                                             X509_STORE_CTX *ctx, const X509 *x);
 typedef int (*X509_STORE_CTX_check_issued_fn)(X509_STORE_CTX *ctx,
                                               const X509 *x, const X509 *issuer);
 typedef int (*X509_STORE_CTX_check_revocation_fn)(X509_STORE_CTX *ctx);
 typedef int (*X509_STORE_CTX_get_crl_fn)(X509_STORE_CTX *ctx,
                                          X509_CRL **crl, X509 *x);
 typedef int (*X509_STORE_CTX_check_crl_fn)(X509_STORE_CTX *ctx, X509_CRL *crl);
 typedef int (*X509_STORE_CTX_cert_crl_fn)(X509_STORE_CTX *ctx,
                                           X509_CRL *crl, X509 *x);
 typedef int (*X509_STORE_CTX_check_policy_fn)(X509_STORE_CTX *ctx);
 typedef STACK_OF(X509) *(*X509_STORE_CTX_lookup_certs_fn)(X509_STORE_CTX *ctx,
                                                           const X509_NAME *nm);
 typedef STACK_OF(X509_CRL) *(*X509_STORE_CTX_lookup_crls_fn)(const
                                                              X509_STORE_CTX *ctx,
                                                              const X509_NAME *nm);
 typedef int (*X509_STORE_CTX_cleanup_fn)(X509_STORE_CTX *ctx);
 void X509_STORE_set_verify_cb(X509_STORE *xs,
                               X509_STORE_CTX_verify_cb verify_cb);
 X509_STORE_CTX_verify_cb X509_STORE_get_verify_cb(const X509_STORE_CTX *ctx);
 void X509_STORE_set_verify(X509_STORE *xs, X509_STORE_CTX_verify_fn verify);
 X509_STORE_CTX_verify_fn X509_STORE_CTX_get_verify(const X509_STORE_CTX *ctx);
 int X509_STORE_CTX_get1_issuer(X509 **issuer, X509_STORE_CTX *ctx, const X509 *x);
 X509_STORE_CTX_get_issuer_fn X509_STORE_get_get_issuer(const X509_STORE_CTX *ctx);
 void X509_STORE_set_get_issuer(X509_STORE *xs,
                                X509_STORE_CTX_get_issuer_fn get_issuer);
 void X509_STORE_set_check_issued(X509_STORE *xs,
                                  X509_STORE_CTX_check_issued_fn check_issued);
 X509_STORE_CTX_check_issued_fn
     X509_STORE_get_check_issued(const X509_STORE_CTX *ctx);
 void X509_STORE_set_check_revocation(X509_STORE *xs,
                                      X509_STORE_CTX_check_revocation_fn check_revocation);
 X509_STORE_CTX_check_revocation_fn
     X509_STORE_get_check_revocation(const X509_STORE_CTX *ctx);
 void X509_STORE_set_get_crl(X509_STORE *xs,
                             X509_STORE_CTX_get_crl_fn get_crl);
 X509_STORE_CTX_get_crl_fn X509_STORE_get_get_crl(const X509_STORE_CTX *ctx);
 void X509_STORE_set_check_crl(X509_STORE *xs,
                               X509_STORE_CTX_check_crl_fn check_crl);
 X509_STORE_CTX_check_crl_fn
     X509_STORE_get_check_crl(const X509_STORE_CTX *ctx);
 void X509_STORE_set_cert_crl(X509_STORE *xs,
                              X509_STORE_CTX_cert_crl_fn cert_crl);
 X509_STORE_CTX_cert_crl_fn X509_STORE_get_cert_crl(const X509_STORE_CTX *ctx);
 void X509_STORE_set_check_policy(X509_STORE *xs,
                                  X509_STORE_CTX_check_policy_fn check_policy);
 X509_STORE_CTX_check_policy_fn
     X509_STORE_get_check_policy(const X509_STORE_CTX *ctx);
 void X509_STORE_set_lookup_certs(X509_STORE *xs,
                                  X509_STORE_CTX_lookup_certs_fn lookup_certs);
 X509_STORE_CTX_lookup_certs_fn
     X509_STORE_get_lookup_certs(const X509_STORE_CTX *ctx);
 void X509_STORE_set_lookup_crls(X509_STORE *xs,
                                 X509_STORE_CTX_lookup_crls_fn lookup_crls);
 X509_STORE_CTX_lookup_crls_fn
     X509_STORE_get_lookup_crls(const X509_STORE_CTX *ctx);
 void X509_STORE_set_cleanup(X509_STORE *xs,
                             X509_STORE_CTX_cleanup_fn cleanup);
 X509_STORE_CTX_cleanup_fn X509_STORE_get_cleanup(const X509_STORE_CTX *ctx);
 /* Aliases */
 void X509_STORE_set_verify_cb_func(X509_STORE *st,
                                    X509_STORE_CTX_verify_cb verify_cb);
 void X509_STORE_set_verify_func(X509_STORE *xs,
                                 X509_STORE_CTX_verify_fn verify);
 void X509_STORE_set_lookup_crls_cb(X509_STORE *xs,
                                    X509_STORE_CTX_lookup_crls_fn lookup_crls);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_STORE_set_verify_cb()</b> sets the verification callback of <i>xs</i> to <i>verify_cb</i> overwriting the previous callback. The callback assigned with this function becomes a default for the one that can be assigned directly to the corresponding <b>X509_STORE_CTX</b>, please see <b>X509_STORE_CTX_set_verify_cb</b>(3) for further information.</p>
<p><b>X509_STORE_set_verify()</b> sets the final chain verification function for <i>xs</i> to <i>verify</i>. Its purpose is to go through the chain of certificates and check that all signatures are valid and that the current time is within the limits of each certificate's first and last validity time. The final chain verification functions must return 0 on failure and 1 on success. <i>If no chain verification function is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_CTX_get1_issuer()</b> tries to find a certificate from the <i>store</i> component of <i>ctx</i> that has a subject name matching the issuer name of <i>x</i> and is accepted by the <i>check_issued</i> function in <i>ctx</i>. On success it assigns to <i>*issuer</i> the first match that has a suitable validity period or otherwise has the latest expiration date of all matching certificates. If the function returns 1 the caller is responsible for freeing <i>*issuer</i>. Note that this search does not support backtracking.</p>
<p><b>X509_STORE_set_get_issuer()</b> sets the function <i>get_issuer</i> that is used to get the &quot;best&quot; candidate issuer certificate of the given certificate <i>x</i>. When such a certificate is found, <i>get_issuer</i> must up-ref and assign it to <i>*issuer</i> and then return 1. Otherwise <i>get_issuer</i> must return 0 if not found and -1 (or 0) on failure. If <b>X509_STORE_set_get_issuer()</b> is not used or <i>get_issuer</i> is NULL then <b>X509_STORE_CTX_get1_issuer()</b> is used as the default implementation.</p>
<p><b>X509_STORE_set_check_issued()</b> sets the function to check that a given certificate <i>x</i> is issued by the issuer certificate <i>issuer</i>. This function must return 0 on failure (among others if <i>x</i> hasn't been issued with <i>issuer</i>) and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_check_revocation()</b> sets the revocation checking function. Its purpose is to look through the final chain and check the revocation status for each certificate. It must return 0 on failure and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_get_crl()</b> sets the function to get the crl for a given certificate <i>x</i>. When found, the crl must be assigned to <i>*crl</i>. This function must return 0 on failure and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_check_crl()</b> sets the function to check the validity of the given <i>crl</i>. This function must return 0 on failure and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_cert_crl()</b> sets the function to check the revocation status of the given certificate <i>x</i> against the given <i>crl</i>. This function must return 0 on failure and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_check_policy()</b> sets the function to check the policies of all the certificates in the final chain.. This function must return 0 on failure and 1 on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_lookup_certs()</b> and <b>X509_STORE_set_lookup_crls()</b> set the functions to look up all the certs or all the CRLs that match the given name <i>nm</i>. These functions return NULL on failure and a pointer to a stack of certificates (<b>X509</b>) or to a stack of CRLs (<b>X509_CRL</b>) on success. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_set_cleanup()</b> sets the final cleanup function, which is called when the context (<b>X509_STORE_CTX</b>) is being torn down. This function doesn't return any value. <i>If no function to get the issuer is provided, the internal default</i> <i>function will be used instead.</i></p>
<p><b>X509_STORE_get_verify_cb()</b>, <b>X509_STORE_CTX_get_verify()</b>, <b>X509_STORE_get_get_issuer()</b>, <b>X509_STORE_get_check_issued()</b>, <b>X509_STORE_get_check_revocation()</b>, <b>X509_STORE_get_get_crl()</b>, <b>X509_STORE_get_check_crl()</b>, <b>X509_STORE_set_verify()</b>, <b>X509_STORE_set_get_issuer()</b>, <b>X509_STORE_get_cert_crl()</b>, <b>X509_STORE_get_check_policy()</b>, <b>X509_STORE_get_lookup_certs()</b>, <b>X509_STORE_get_lookup_crls()</b> and <b>X509_STORE_get_cleanup()</b> all return the function pointer assigned with <b>X509_STORE_set_check_issued()</b>, <b>X509_STORE_set_check_revocation()</b>, <b>X509_STORE_set_get_crl()</b>, <b>X509_STORE_set_check_crl()</b>, <b>X509_STORE_set_cert_crl()</b>, <b>X509_STORE_set_check_policy()</b>, <b>X509_STORE_set_lookup_certs()</b>, <b>X509_STORE_set_lookup_crls()</b> and <b>X509_STORE_set_cleanup()</b>, or NULL if no assignment has been made.</p>
<p><b>X509_STORE_set_verify_cb_func()</b>, <b>X509_STORE_set_verify_func()</b> and <b>X509_STORE_set_lookup_crls_cb()</b> are aliases for <b>X509_STORE_set_verify_cb()</b>, <b>X509_STORE_set_verify()</b> and X509_STORE_set_lookup_crls, available as macros for backward compatibility.</p> <h2>NOTES</h2>
<p>All the callbacks from a <b>X509_STORE</b> are inherited by the corresponding <b>X509_STORE_CTX</b> structure when it is initialized. See <b>X509_STORE_CTX_set_verify_cb</b>(3) for further details.</p> <h2>BUGS</h2>
<p>The macro version of this function was the only one available before OpenSSL 1.0.0.</p> <h2>RETURN VALUES</h2>
<p>The X509_STORE_set_*() functions do not return a value.</p>
<p>The X509_STORE_get_*() functions return a pointer of the appropriate function type.</p>
<p><b>X509_STORE_CTX_get1_issuer()</b> returns 1 if a suitable certificate is found, 0 if not found, -1 on other error.</p> <h2>SEE ALSO</h2>
<p><b>X509_STORE_CTX_set_verify_cb</b>(3), <b>X509_STORE_CTX_get0_chain</b>(3), <b>X509_STORE_CTX_verify_cb</b>(3), <b>X509_STORE_CTX_verify_fn</b>(3), <b>CMS_verify</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_STORE_set_verify_cb()</b> function was added in OpenSSL 1.0.0.</p>
<p>The functions <b>X509_STORE_set_verify_cb()</b>, <b>X509_STORE_get_verify_cb()</b>, <b>X509_STORE_set_verify()</b>, <b>X509_STORE_CTX_get_verify()</b>, <b>X509_STORE_set_get_issuer()</b>, <b>X509_STORE_get_get_issuer()</b>, <b>X509_STORE_set_check_issued()</b>, <b>X509_STORE_get_check_issued()</b>, <b>X509_STORE_set_check_revocation()</b>, <b>X509_STORE_get_check_revocation()</b>, <b>X509_STORE_set_get_crl()</b>, <b>X509_STORE_get_get_crl()</b>, <b>X509_STORE_set_check_crl()</b>, <b>X509_STORE_get_check_crl()</b>, <b>X509_STORE_set_cert_crl()</b>, <b>X509_STORE_get_cert_crl()</b>, <b>X509_STORE_set_check_policy()</b>, <b>X509_STORE_get_check_policy()</b>, <b>X509_STORE_set_lookup_certs()</b>, <b>X509_STORE_get_lookup_certs()</b>, <b>X509_STORE_set_lookup_crls()</b>, <b>X509_STORE_get_lookup_crls()</b>, <b>X509_STORE_set_cleanup()</b> and <b>X509_STORE_get_cleanup()</b> were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
