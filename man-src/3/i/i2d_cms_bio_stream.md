---
title: "i2d_CMS_bio_stream(3)"
name: "i2d_cms_bio_stream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2d_cms_bio_stream/"
description: "i2d_CMS_bio_stream – output CMS_ContentInfo structure in BER format"
---

<p>i2d_CMS_bio_stream – output CMS_ContentInfo structure in BER format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int i2d_CMS_bio_stream(BIO *out, CMS_ContentInfo *cms, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>i2d_CMS_bio_stream()</b> outputs a CMS_ContentInfo structure in BER format.</p>
<p>It is otherwise identical to the function <b>SMIME_write_CMS()</b>.</p> <h2>NOTES</h2>
<p>This function is effectively a version of the <b>i2d_CMS_bio()</b> supporting streaming.</p> <h2>BUGS</h2>
<p>The prefix &quot;i2d&quot; is arguably wrong because the function outputs BER format.</p> <h2>RETURN VALUES</h2>
<p><b>i2d_CMS_bio_stream()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_verify</b>(3), <b>CMS_encrypt</b>(3) <b>CMS_decrypt</b>(3), <b>SMIME_write_CMS</b>(3), <b>PEM_write_bio_CMS_stream</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>i2d_CMS_bio_stream()</b> function was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
