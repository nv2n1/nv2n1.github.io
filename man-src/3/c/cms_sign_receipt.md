---
title: "CMS_sign_receipt(3)"
name: "cms_sign_receipt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_sign_receipt/"
description: "CMS_sign_receipt – create a CMS signed receipt"
---

<p>CMS_sign_receipt – create a CMS signed receipt</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *CMS_sign_receipt(CMS_SignerInfo *si, X509 *signcert,
                                   EVP_PKEY *pkey, const STACK_OF(X509) *certs,
                                   unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_sign_receipt()</b> creates and returns a CMS signed receipt structure. <b>si</b> is the <b>CMS_SignerInfo</b> structure containing the signed receipt request. <b>signcert</b> is the certificate to sign with, <b>pkey</b> is the corresponding private key. <b>certs</b> is an optional additional set of certificates to include in the CMS structure (for example any intermediate CAs in the chain).</p>
<p><b>flags</b> is an optional set of flags.</p> <h2>NOTES</h2>
<p>This functions behaves in a similar way to <b>CMS_sign()</b> except the flag values <b>CMS_DETACHED</b>, <b>CMS_BINARY</b>, <b>CMS_NOATTR</b>, <b>CMS_TEXT</b> and <b>CMS_STREAM</b> are not supported since they do not make sense in the context of signed receipts.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_sign_receipt()</b> returns either a valid CMS_ContentInfo structure or NULL if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_verify_receipt</b>(3), <b>CMS_sign</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
