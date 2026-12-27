---
title: "OSSL_CRMF_MSG_set1_regInfo_utf8Pairs(3)"
name: "ossl_crmf_msg_set1_reginfo_utf8pairs"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_crmf_msg_set1_reginfo_utf8pairs/"
description: "OSSL_CRMF_MSG_get0_regInfo_utf8Pairs, OSSL_CRMF_MSG_set1_regInfo_utf8Pairs, OSSL_CRMF_MSG_get0_regInfo_certReq, OSSL_CRMF_MSG_set1_regInfo_certReq – functions getting or setting CRMF Registration Info"
---

<p>OSSL_CRMF_MSG_get0_regInfo_utf8Pairs, OSSL_CRMF_MSG_set1_regInfo_utf8Pairs, OSSL_CRMF_MSG_get0_regInfo_certReq, OSSL_CRMF_MSG_set1_regInfo_certReq – functions getting or setting CRMF Registration Info</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crmf.h&gt;
 ASN1_UTF8STRING
     *OSSL_CRMF_MSG_get0_regInfo_utf8Pairs(const OSSL_CRMF_MSG *msg);
 int OSSL_CRMF_MSG_set1_regInfo_utf8Pairs(OSSL_CRMF_MSG *msg,
                                          const ASN1_UTF8STRING *utf8pairs);
 OSSL_CRMF_CERTREQUEST
     *OSSL_CRMF_MSG_get0_regInfo_certReq(const OSSL_CRMF_MSG *msg);
 int OSSL_CRMF_MSG_set1_regInfo_certReq(OSSL_CRMF_MSG *msg,
                                        const OSSL_CRMF_CERTREQUEST *cr);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CRMF_MSG_get0_regInfo_utf8Pairs()</b> returns the first utf8Pairs regInfo in the given <i>msg</i>, if present.</p>
<p><b>OSSL_CRMF_MSG_set1_regInfo_utf8Pairs()</b> adds a copy of the given <i>utf8pairs</i> value as utf8Pairs regInfo to the given <i>msg</i>. See RFC 4211 section 7.1.</p>
<p><b>OSSL_CRMF_MSG_get0_regInfo_certReq()</b> returns the first certReq regInfo in the given <i>msg</i>, if present.</p>
<p><b>OSSL_CRMF_MSG_set1_regInfo_certReq()</b> adds a copy of the given <i>cr</i> value as certReq regInfo to the given <i>msg</i>. See RFC 4211 section 7.2.</p> <h2>RETURN VALUES</h2>
<p>All get0_*() functions return the respective pointer value, NULL if not present.</p>
<p>All set1_*() functions return 1 on success, 0 on error.</p> <h2>NOTES</h2>
<p>Calling the set1_*() functions multiple times adds multiple instances of the respective control to the regInfo structure of the given <i>msg</i>. While RFC 4211 expects multiple utf8Pairs in one regInfo structure, it does not allow multiple certReq.</p> <h2>SEE ALSO</h2>
<p>RFC 4211</p> <h2>HISTORY</h2>
<p>The OpenSSL CRMF support was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
