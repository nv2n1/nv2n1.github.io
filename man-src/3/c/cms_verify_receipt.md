---
title: "CMS_verify_receipt(3)"
name: "cms_verify_receipt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_verify_receipt/"
description: "CMS_verify_receipt – verify a CMS signed receipt"
---

<p>CMS_verify_receipt – verify a CMS signed receipt</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_verify_receipt(CMS_ContentInfo *rcms, CMS_ContentInfo *ocms,
                        const STACK_OF(X509) *certs, X509_STORE *store,
                        unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_verify_receipt()</b> verifies a CMS signed receipt. <b>rcms</b> is the signed receipt to verify. <b>ocms</b> is the original SignedData structure containing the receipt request. <b>certs</b> is a set of certificates in which to search for the signing certificate. <b>store</b> is a trusted certificate store (used for chain verification).</p>
<p><b>flags</b> is an optional set of flags, which can be used to modify the verify operation.</p> <h2>NOTES</h2>
<p>This functions behaves in a similar way to <b>CMS_verify()</b> except the flag values <b>CMS_DETACHED</b>, <b>CMS_BINARY</b>, <b>CMS_TEXT</b> and <b>CMS_STREAM</b> are not supported since they do not make sense in the context of signed receipts.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_verify_receipt()</b> returns 1 for a successful verification and zero if an error occurred.</p>
<p>The error can be obtained from <b>ERR_get_error</b>(3)</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign_receipt</b>(3), <b>CMS_verify</b>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
