---
title: "i2d_PKCS7_bio_stream(3)"
name: "i2d_pkcs7_bio_stream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2d_pkcs7_bio_stream/"
description: "i2d_PKCS7_bio_stream – output PKCS7 structure in BER format"
---

<p>i2d_PKCS7_bio_stream – output PKCS7 structure in BER format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int i2d_PKCS7_bio_stream(BIO *out, PKCS7 *p7, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>i2d_PKCS7_bio_stream()</b> outputs a PKCS7 structure in BER format.</p>
<p>It is otherwise identical to the function <b>SMIME_write_PKCS7()</b>.</p> <h2>NOTES</h2>
<p>This function is effectively a version of the <b>d2i_PKCS7_bio()</b> supporting streaming.</p> <h2>BUGS</h2>
<p>The prefix &quot;i2d&quot; is arguably wrong because the function outputs BER format.</p> <h2>RETURN VALUES</h2>
<p><b>i2d_PKCS7_bio_stream()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_sign</b>(3), <b>PKCS7_verify</b>(3), <b>PKCS7_encrypt</b>(3) <b>PKCS7_decrypt</b>(3), <b>SMIME_write_PKCS7</b>(3), <b>PEM_write_bio_PKCS7_stream</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>i2d_PKCS7_bio_stream()</b> function was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
