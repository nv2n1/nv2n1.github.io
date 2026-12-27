---
title: "SMIME_write_PKCS7(3)"
name: "smime_write_pkcs7"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_write_pkcs7/"
description: "SMIME_write_PKCS7 – convert PKCS#7 structure to S/MIME format"
---

<p>SMIME_write_PKCS7 – convert PKCS#7 structure to S/MIME format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int SMIME_write_PKCS7(BIO *out, PKCS7 *p7, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_write_PKCS7()</b> adds the appropriate MIME headers to a PKCS#7 structure to produce an S/MIME message.</p>
<p><b>out</b> is the BIO to write the data to. <b>p7</b> is the appropriate <b>PKCS7</b> structure. If streaming is enabled then the content must be supplied in the <b>data</b> argument. <b>flags</b> is an optional set of flags.</p> <h2>NOTES</h2>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If <b>PKCS7_DETACHED</b> is set then cleartext signing will be used, this option only makes sense for signedData where <b>PKCS7_DETACHED</b> is also set when <b>PKCS7_sign()</b> is also called.</p>
<p>If the <b>PKCS7_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are added to the content, this only makes sense if <b>PKCS7_DETACHED</b> is also set.</p>
<p>If the <b>PKCS7_STREAM</b> flag is set streaming is performed. This flag should only be set if <b>PKCS7_STREAM</b> was also set in the previous call to <b>PKCS7_sign()</b> or <b>PKCS7_encrypt()</b>.</p>
<p>If cleartext signing is being used and <b>PKCS7_STREAM</b> not set then the data must be read twice: once to compute the signature in <b>PKCS7_sign()</b> and once to output the S/MIME message.</p>
<p>If streaming is performed the content is output in BER format using indefinite length constructed encoding except in the case of signed data with detached content where the content is absent and DER format is used.</p> <h2>BUGS</h2>
<p><b>SMIME_write_PKCS7()</b> always base64 encodes PKCS#7 structures, there should be an option to disable this.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_write_PKCS7()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_sign</b>(3), <b>PKCS7_verify</b>(3), <b>PKCS7_encrypt</b>(3) <b>PKCS7_decrypt</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
