---
title: "PEM_write_bio_PKCS7_stream(3)"
name: "pem_write_bio_pkcs7_stream"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pem_write_bio_pkcs7_stream/"
description: "PEM_write_bio_PKCS7_stream – output PKCS7 structure in PEM format"
---

<p>PEM_write_bio_PKCS7_stream – output PKCS7 structure in PEM format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int PEM_write_bio_PKCS7_stream(BIO *out, PKCS7 *p7, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>PEM_write_bio_PKCS7_stream()</b> outputs a PKCS7 structure in PEM format.</p>
<p>It is otherwise identical to the function <b>SMIME_write_PKCS7()</b>.</p> <h2>NOTES</h2>
<p>This function is effectively a version of the <b>PEM_write_bio_PKCS7()</b> supporting streaming.</p> <h2>RETURN VALUES</h2>
<p><b>PEM_write_bio_PKCS7_stream()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_sign</b>(3), <b>PKCS7_verify</b>(3), <b>PKCS7_encrypt</b>(3) <b>PKCS7_decrypt</b>(3), <b>SMIME_write_PKCS7</b>(3), <b>i2d_PKCS7_bio_stream</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>PEM_write_bio_PKCS7_stream()</b> function was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
