---
title: "SMIME_write_CMS(3)"
name: "smime_write_cms"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_write_cms/"
description: "SMIME_write_CMS – convert CMS structure to S/MIME format"
---

<p>SMIME_write_CMS – convert CMS structure to S/MIME format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int SMIME_write_CMS(BIO *out, CMS_ContentInfo *cms, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_write_CMS()</b> adds the appropriate MIME headers to a CMS structure to produce an S/MIME message.</p>
<p><b>out</b> is the BIO to write the data to. <b>cms</b> is the appropriate <b>CMS_ContentInfo</b> structure. If streaming is enabled then the content must be supplied in the <b>data</b> argument. <b>flags</b> is an optional set of flags.</p> <h2>NOTES</h2>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If <b>CMS_DETACHED</b> is set then cleartext signing will be used, this option only makes sense for SignedData where <b>CMS_DETACHED</b> is also set when <b>CMS_sign()</b> is called.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are added to the content, this only makes sense if <b>CMS_DETACHED</b> is also set.</p>
<p>If the <b>CMS_STREAM</b> flag is set streaming is performed. This flag should only be set if <b>CMS_STREAM</b> was also set in the previous call to a CMS_ContentInfo creation function.</p>
<p>If cleartext signing is being used and <b>CMS_STREAM</b> not set then the data must be read twice: once to compute the signature in <b>CMS_sign()</b> and once to output the S/MIME message.</p>
<p>If streaming is performed the content is output in BER format using indefinite length constructed encoding except in the case of signed data with detached content where the content is absent and DER format is used.</p> <h2>BUGS</h2>
<p><b>SMIME_write_CMS()</b> always base64 encodes CMS structures, there should be an option to disable this.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_write_CMS()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_verify</b>(3), <b>CMS_encrypt</b>(3) <b>CMS_decrypt</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
