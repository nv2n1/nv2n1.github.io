---
title: "OSSL_CMP_CTX_snprint_PKIStatus(3)"
name: "ossl_cmp_ctx_snprint_pkistatus"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_ctx_snprint_pkistatus/"
description: "OSSL_CMP_STATUSINFO_new, OSSL_CMP_snprint_PKIStatusInfo, OSSL_CMP_CTX_snprint_PKIStatus – function(s) for managing the CMP PKIStatus"
---

<p>OSSL_CMP_STATUSINFO_new, OSSL_CMP_snprint_PKIStatusInfo, OSSL_CMP_CTX_snprint_PKIStatus – function(s) for managing the CMP PKIStatus</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 OSSL_CMP_PKISI *OSSL_CMP_STATUSINFO_new(int status, int fail_info,
                                         const char *text);
 char *OSSL_CMP_snprint_PKIStatusInfo(const OSSL_CMP_PKISI *statusInfo,
                                      char *buf, size_t bufsize);
 char *OSSL_CMP_CTX_snprint_PKIStatus(const OSSL_CMP_CTX *ctx, char *buf,
                                      size_t bufsize);</code></pre><h2>DESCRIPTION</h2>
<p>This is the PKIStatus API for using CMP (Certificate Management Protocol) with OpenSSL.</p>
<p><b>OSSL_CMP_STATUSINFO_new()</b> creates a new PKIStatusInfo structure and fills in the given values. It sets the status field to <i>status</i>, copies <i>text</i> (unless it is NULL) to statusString, and interprets <i>fail_info</i> as bit pattern for the failInfo field.</p>
<p><b>OSSL_CMP_snprint_PKIStatusInfo()</b> places a human-readable string representing the given statusInfo in the given buffer, with the given maximal length.</p>
<p><b>OSSL_CMP_CTX_snprint_PKIStatus()</b> places a human-readable string representing the PKIStatusInfo components of the CMP context <i>ctx</i> in the given buffer, with the given maximal length.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_STATUSINFO_new()</b> returns a pointer to the structure on success, or NULL on error.</p>
<p><b>OSSL_CMP_snprint_PKIStatusInfo()</b> and <b>OSSL_CMP_CTX_snprint_PKIStatus()</b> return a copy of the buffer pointer containing the string or NULL on error.</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
