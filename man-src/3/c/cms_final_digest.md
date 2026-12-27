---
title: "CMS_final_digest(3)"
name: "cms_final_digest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_final_digest/"
description: "CMS_final, CMS_final_digest, CMS_dataFinal, CMS_dataFinal_ex – finalise a CMS_ContentInfo structure"
---

<p>CMS_final, CMS_final_digest, CMS_dataFinal, CMS_dataFinal_ex – finalise a CMS_ContentInfo structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_final(CMS_ContentInfo *cms, BIO *data, BIO *dcont, unsigned int flags);
 int CMS_final_digest(CMS_ContentInfo *cms, const unsigned char *md,
                      unsigned int mdlen, BIO *dcont, unsigned int flags);
 int CMS_dataFinal(CMS_ContentInfo *cms, BIO *cmsbio);
 int CMS_dataFinal_ex(CMS_ContentInfo *cms, BIO *cmsbio, BIO *data);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_final()</b> finalises the structure <b>cms</b>. Its purpose is to perform any operations necessary on <b>cms</b> (digest computation for example) and set the appropriate fields. The parameter <b>data</b> contains the content to be processed. The <b>dcont</b> parameter contains a BIO to write content to after processing: this is only used with detached data and will usually be set to NULL.</p>
<p><b>CMS_final_digest()</b> finalises the structure <b>cms</b> using a pre-computed digest, rather than computing the digest from the original data.</p>
<p><b>CMS_dataFinal()</b> finalises the structure <b>cms</b> using the data provided by the <b>cmsbio</b> BIO for hash-based signing schemes. This BIO can be set up using <b>CMS_dataInit()</b> and <b>SMIME_ctrl_copy()</b>.</p>
<p><b>CMS_dataFinal_ex()</b> finalises the structure <b>cms</b>. This function must be used if hash-less signing schemes, such as ML-DSA, SLH-DSA, or EdDSA, are used since they require access to the raw (non-hashed) data. The raw data must be provided by the <b>data</b> BIO. Note that this BIO must support the <b>seek()</b> function so that its data stream can be read multiple times, once for each signature created by a hash-less signing scheme.</p> <h2>NOTES</h2>
<p>These functions will normally be called when the <b>CMS_PARTIAL</b> flag is used. It should only be used when streaming is not performed because the streaming I/O functions perform finalisation operations internally.</p>
<p>To sign a pre-computed digest, <b>CMS_sign</b>(3) or <b>CMS_sign_ex()</b> is called with the <b>data</b> parameter set to NULL before the CMS structure is finalised with the digest provided to <b>CMS_final_digest()</b> in binary form. When signing a pre-computed digest, the security relies on the digest and its computation from the original message being trusted.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_final()</b>, <b>CMS_final_digest()</b>, <b>CMS_dataFinal()</b>, and <b>CMS_dataFinal_ex()</b> return 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_encrypt</b>(3)</p> <h2>HISTORY</h2>
<p><b>CMS_final_digest()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
