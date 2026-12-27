---
title: "CMS_data_create_ex(3)"
name: "cms_data_create_ex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_data_create_ex/"
description: "CMS_data_create_ex, CMS_data_create – Create CMS Data object"
---

<p>CMS_data_create_ex, CMS_data_create – Create CMS Data object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *CMS_data_create_ex(BIO *in, unsigned int flags,
                                     OSSL_LIB_CTX *libctx, const char *propq);
 CMS_ContentInfo *CMS_data_create(BIO *in, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_data_create_ex()</b> creates a <b>CMS_ContentInfo</b> structure with a type <b>NID_pkcs7_data</b>. The data is supplied via the <i>in</i> BIO. The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers. The <i>flags</i> field supports the <b>CMS_STREAM</b> flag. Internally <b>CMS_final()</b> is called unless <b>CMS_STREAM</b> is specified.</p>
<p>The <b>CMS_ContentInfo</b> structure can be freed using <b>CMS_ContentInfo_free</b>(3).</p>
<p><b>CMS_data_create()</b> is similar to <b>CMS_data_create_ex()</b> but uses default values of NULL for the library context <i>libctx</i> and the property query <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>CMS_data_create_ex()</b> and <b>CMS_data_create()</b> return NULL and set an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise they return a pointer to the newly allocated structure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_final</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>CMS_data_create_ex()</b> method was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
