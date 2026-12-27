---
title: "CT_POLICY_EVAL_CTX_set_shared_CTLOG_STORE(3)"
name: "ct_policy_eval_ctx_set_shared_ctlog_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ct_policy_eval_ctx_set_shared_ctlog_store/"
description: "CT_POLICY_EVAL_CTX_new_ex, CT_POLICY_EVAL_CTX_new, CT_POLICY_EVAL_CTX_free, CT_POLICY_EVAL_CTX_get0_cert, CT_POLICY_EVAL_CTX_set1_cert, CT_POLICY_EVAL_CTX_get0_issuer, CT_POLICY_EVAL_CTX_set1_issuer, CT_POLICY_EVAL_CTX_get0_log_store, CT_POLICY_EVAL_CTX_set_shared_CTLOG_STORE, CT_POLICY_EVAL_CTX_get_time, CT_POLICY_EVAL_CTX_set_time – Encapsulates the data required to evaluate whether SCTs meet a Certificate Transparency policy"
---

<p>CT_POLICY_EVAL_CTX_new_ex, CT_POLICY_EVAL_CTX_new, CT_POLICY_EVAL_CTX_free, CT_POLICY_EVAL_CTX_get0_cert, CT_POLICY_EVAL_CTX_set1_cert, CT_POLICY_EVAL_CTX_get0_issuer, CT_POLICY_EVAL_CTX_set1_issuer, CT_POLICY_EVAL_CTX_get0_log_store, CT_POLICY_EVAL_CTX_set_shared_CTLOG_STORE, CT_POLICY_EVAL_CTX_get_time, CT_POLICY_EVAL_CTX_set_time - Encapsulates the data required to evaluate whether SCTs meet a Certificate Transparency policy</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 CT_POLICY_EVAL_CTX *CT_POLICY_EVAL_CTX_new_ex(OSSL_LIB_CTX *libctx,
                                               const char *propq);
 CT_POLICY_EVAL_CTX *CT_POLICY_EVAL_CTX_new(void);
 void CT_POLICY_EVAL_CTX_free(CT_POLICY_EVAL_CTX *ctx);
 X509* CT_POLICY_EVAL_CTX_get0_cert(const CT_POLICY_EVAL_CTX *ctx);
 int CT_POLICY_EVAL_CTX_set1_cert(CT_POLICY_EVAL_CTX *ctx, X509 *cert);
 X509* CT_POLICY_EVAL_CTX_get0_issuer(const CT_POLICY_EVAL_CTX *ctx);
 int CT_POLICY_EVAL_CTX_set1_issuer(CT_POLICY_EVAL_CTX *ctx, X509 *issuer);
 const CTLOG_STORE *CT_POLICY_EVAL_CTX_get0_log_store(const CT_POLICY_EVAL_CTX *ctx);
 void CT_POLICY_EVAL_CTX_set_shared_CTLOG_STORE(CT_POLICY_EVAL_CTX *ctx,
                                                CTLOG_STORE *log_store);
 uint64_t CT_POLICY_EVAL_CTX_get_time(const CT_POLICY_EVAL_CTX *ctx);
 void CT_POLICY_EVAL_CTX_set_time(CT_POLICY_EVAL_CTX *ctx, uint64_t time_in_ms);</code></pre><h2>DESCRIPTION</h2>
<p>A <b>CT_POLICY_EVAL_CTX</b> is used by functions that evaluate whether Signed Certificate Timestamps (SCTs) fulfil a Certificate Transparency (CT) policy. This policy may be, for example, that at least one valid SCT is available. To determine this, an SCT's timestamp and signature must be verified. This requires:</p>
<ul> <li>the public key of the log that issued the SCT</li> <li>the certificate that the SCT was issued for</li> <li>the issuer certificate (if the SCT was issued for a pre-certificate)</li> <li>the current time</li>
</ul>
<p>The above requirements are met using the setters described below.</p>
<p><b>CT_POLICY_EVAL_CTX_new_ex()</b> creates an empty policy evaluation context and associates it with the given library context <i>libctx</i> and property query string <i>propq</i>.</p>
<p><b>CT_POLICY_EVAL_CTX_new()</b> does the same thing as <b>CT_POLICY_EVAL_CTX_new_ex()</b> except that it uses the default library context and property query string.</p>
<p>The CT_POLICY_EVAL_CTX should then be populated using:</p>
<ul> <li><b>CT_POLICY_EVAL_CTX_set1_cert()</b> to provide the certificate the SCTs were issued for <p>Increments the reference count of the certificate.</p> </li> <li><b>CT_POLICY_EVAL_CTX_set1_issuer()</b> to provide the issuer certificate <p>Increments the reference count of the certificate.</p> </li> <li><b>CT_POLICY_EVAL_CTX_set_shared_CTLOG_STORE()</b> to provide a list of logs that are trusted as sources of SCTs <p>Holds a pointer to the CTLOG_STORE, so the CTLOG_STORE must outlive the CT_POLICY_EVAL_CTX.</p> </li> <li><b>CT_POLICY_EVAL_CTX_set_time()</b> to set the time SCTs should be compared with to determine if they are valid <p>The SCT timestamp will be compared to this time to check whether the SCT was issued in the future. RFC6962 states that &quot;TLS clients MUST reject SCTs whose timestamp is in the future&quot;. By default, this will be set to 5 minutes in the future (e.g. (<b>time()</b> + 300) * 1000), to allow for clock drift.</p> <p>The time should be in milliseconds since the Unix Epoch.</p> </li>
</ul>
<p>Each setter has a matching getter for accessing the current value.</p>
<p>When no longer required, the <b>CT_POLICY_EVAL_CTX</b> should be passed to <b>CT_POLICY_EVAL_CTX_free()</b> to delete it. If the argument to <b>CT_POLICY_EVAL_CTX_free()</b> is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>The issuer certificate only needs to be provided if at least one of the SCTs was issued for a pre-certificate. This will be the case for SCTs embedded in a certificate (i.e. those in an X.509 extension), but may not be the case for SCTs found in the TLS SCT extension or OCSP response.</p> <h2>RETURN VALUES</h2>
<p><b>CT_POLICY_EVAL_CTX_new_ex()</b> and <b>CT_POLICY_EVAL_CTX_new()</b> will return NULL if malloc fails.</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7)</p> <h2>HISTORY</h2>
<p>CT_POLICY_EVAL_CTX_new_ex was added in OpenSSL 3.0. All other functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
