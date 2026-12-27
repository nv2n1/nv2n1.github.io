---
title: "PEM_FLAG_EAY_COMPATIBLE(3)"
name: "pem_flag_eay_compatible"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pem_flag_eay_compatible/"
description: "PEM_read_bio_ex, PEM_FLAG_SECURE, PEM_FLAG_EAY_COMPATIBLE, PEM_FLAG_ONLY_B64 – read PEM format files with custom processing"
---

<p>PEM_read_bio_ex, PEM_FLAG_SECURE, PEM_FLAG_EAY_COMPATIBLE, PEM_FLAG_ONLY_B64 – read PEM format files with custom processing</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 #define PEM_FLAG_SECURE             0x1
 #define PEM_FLAG_EAY_COMPATIBLE     0x2
 #define PEM_FLAG_ONLY_B64           0x4
 int PEM_read_bio_ex(BIO *in, char **name, char **header,
                     unsigned char **data, long *len, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>PEM_read_bio_ex()</b> reads in PEM formatted data from an input BIO, outputting the name of the type of contained data, the header information regarding the possibly encrypted data, and the binary data payload (after base64 decoding). It should generally only be used to implement PEM_read_bio_-family functions for specific data types or other usage, but is exposed to allow greater flexibility over how processing is performed, if needed.</p>
<p>If PEM_FLAG_SECURE is set, the intermediate buffers used to read in lines of input are allocated from the secure heap.</p>
<p>If PEM_FLAG_EAY_COMPATIBLE is set, a simple algorithm is used to remove whitespace and control characters from the end of each line, so as to be compatible with the historical behavior of <b>PEM_read_bio()</b>.</p>
<p>If PEM_FLAG_ONLY_B64 is set, all characters are required to be valid base64 characters (or newlines); non-base64 characters are treated as end of input.</p>
<p>If neither PEM_FLAG_EAY_COMPATIBLE or PEM_FLAG_ONLY_B64 is set, control characters are ignored.</p>
<p>If both PEM_FLAG_EAY_COMPATIBLE and PEM_FLAG_ONLY_B64 are set, an error is returned; these options are not compatible with each other.</p> <h2>NOTES</h2>
<p>The caller must release the storage allocated for *name, *header, and *data. If PEM_FLAG_SECURE was set, use <b>OPENSSL_secure_free()</b>; otherwise, <b>OPENSSL_free()</b> is used.</p> <h2>RETURN VALUES</h2>
<p><b>PEM_read_bio_ex()</b> returns 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>PEM_bytes_read_bio</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>PEM_read_bio_ex()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
