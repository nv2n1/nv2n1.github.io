---
title: "EVP_PKEY_get_security_category(3)"
name: "evp_pkey_get_security_category"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_get_security_category/"
description: "EVP_PKEY_get_size, EVP_PKEY_get_bits, EVP_PKEY_get_security_bits, EVP_PKEY_bits, EVP_PKEY_security_bits, EVP_PKEY_get_security_category, EVP_PKEY_size – EVP_PKEY information functions"
---

<p>EVP_PKEY_get_size, EVP_PKEY_get_bits, EVP_PKEY_get_security_bits, EVP_PKEY_bits, EVP_PKEY_security_bits, EVP_PKEY_get_security_category, EVP_PKEY_size – EVP_PKEY information functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_get_size(const EVP_PKEY *pkey);
 int EVP_PKEY_get_bits(const EVP_PKEY *pkey);
 int EVP_PKEY_get_security_bits(const EVP_PKEY *pkey);
 int EVP_PKEY_get_security_category(const EVP_PKEY *pkey);
 #define EVP_PKEY_bits EVP_PKEY_get_bits
 #define EVP_PKEY_security_bits EVP_PKEY_get_security_bits
 #define EVP_PKEY_size EVP_PKEY_get_size</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_get_size()</b> returns the maximum suitable size for the output buffers for almost all operations that can be done with <i>pkey</i>. This corresponds to the provider parameter <b>OSSL_PKEY_PARAM_MAX_SIZE</b>. The primary documented use is with <b>EVP_SignFinal</b>(3) and <b>EVP_SealInit</b>(3), but it isn't limited there. The returned size is also large enough for the output buffer of <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_derive</b>(3).</p>
<p>It must be stressed that, unless the documentation for the operation that's being performed says otherwise, the size returned by <b>EVP_PKEY_get_size()</b> is only preliminary and not exact, so the final contents of the target buffer may be smaller. It is therefore crucial to take note of the size given back by the function that performs the operation, such as <b>EVP_PKEY_sign</b>(3) (the <i>siglen</i> argument will receive that length), to avoid bugs.</p>
<p><b>EVP_PKEY_get_bits()</b> returns the cryptographic length of the cryptosystem to which the key in <i>pkey</i> belongs, in bits. Note that the definition of cryptographic length is specific to the key cryptosystem. This length corresponds to the provider parameter <b>OSSL_PKEY_PARAM_BITS</b>.</p>
<p><b>EVP_PKEY_get_security_bits()</b> returns the number of security bits of the given <i>pkey</i>, bits of security is defined in NIST SP800-57. This corresponds to the provider parameter <b>OSSL_PKEY_PARAM_SECURITY_BITS</b>.</p>
<p><b>EVP_PKEY_get_security_category()</b> returns the post-quantum security category &lt;https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf&gt; as defined by NIST. The post-quantum security category is an integer value from 0 to 5 that is based on an algorithm's classification on the range of security strengths offered by the existing standards in symmetric cryptography:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Security Category</b></td> <td><b>Attack Type</b></td> </tr> <tr> <td style="text-align: center;">0</td> <td>Weak</td> </tr> <tr> <td style="text-align: center;">1</td> <td>Key search on a block cipher with a 128-bit key</td> </tr> <tr> <td style="text-align: center;">2</td> <td>Collision search on a 256-bit hash function</td> </tr> <tr> <td style="text-align: center;">3</td> <td>Key search on a block cipher with a 192-bit key</td> </tr> <tr> <td style="text-align: center;">4</td> <td>Collision search on a 384-bit hash function</td> </tr> <tr> <td style="text-align: center;">5</td> <td>Key search on a block cipher with a 256-bit key</td> </tr>
</table> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_get_size()</b>, <b>EVP_PKEY_get_bits()</b> and <b>EVP_PKEY_get_security_bits()</b> return a positive number, or 0 if this size isn't available.</p>
<p><b>EVP_PKEY_get_security_category()</b> returns the post-quantum security category which is an integer in the range zero to five inclusive. It returns -1 if the security category information isn't available. For all classical algorithms, 0 is returned meaning that they are not considered to be quantum safe.</p> <h2>NOTES</h2>
<p>Most functions that have an output buffer and are mentioned with <b>EVP_PKEY_get_size()</b> have a functionality where you can pass NULL for the buffer and still pass a pointer to an integer and get the exact size that this function call delivers in the context that it's called in. This allows those functions to be called twice, once to find out the exact buffer size, then allocate the buffer in between, and call that function again actually output the data. For those functions, it isn't strictly necessary to call <b>EVP_PKEY_get_size()</b> to find out the buffer size, but may be useful in cases where it's desirable to know the upper limit in advance.</p>
<p>It should also be especially noted that <b>EVP_PKEY_get_size()</b> shouldn't be used to get the output size for <b>EVP_DigestSignFinal()</b>, according to &quot;NOTES&quot; in <b>EVP_DigestSignFinal</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>provider-keymgmt</b>(7), <b>EVP_SignFinal</b>(3), <b>EVP_SealInit</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_bits()</b>, <b>EVP_PKEY_security_bits()</b>, and <b>EVP_PKEY_size()</b> functions were renamed to include &quot;get&quot; in their names in OpenSSL 3.0, respectively. The old names are kept as non-deprecated alias macros.</p>
<p><b>EVP_PKEY_get_security_category()</b> was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
