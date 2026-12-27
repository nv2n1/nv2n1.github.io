---
title: "EVP_camellia_256_cfb128(3)"
name: "evp_camellia_256_cfb128"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_camellia_256_cfb128/"
description: "EVP_camellia_128_cbc, EVP_camellia_192_cbc, EVP_camellia_256_cbc, EVP_camellia_128_cfb, EVP_camellia_192_cfb, EVP_camellia_256_cfb, EVP_camellia_128_cfb1, EVP_camellia_192_cfb1, EVP_camellia_256_cfb1, EVP_camellia_128_cfb8, EVP_camellia_192_cfb8, EVP_camellia_256_cfb8, EVP_camellia_128_cfb128, EVP_camellia_192_cfb128, EVP_camellia_256_cfb128, EVP_camellia_128_ctr, EVP_camellia_192_ctr, EVP_camellia_256_ctr, EVP_camellia_128_ecb, EVP_camellia_192_ecb, EVP_camellia_256_ecb, EVP_camellia_128_ofb, EVP_camellia_192_ofb, EVP_camellia_256_ofb – EVP Camellia cipher"
---

<p>EVP_camellia_128_cbc, EVP_camellia_192_cbc, EVP_camellia_256_cbc, EVP_camellia_128_cfb, EVP_camellia_192_cfb, EVP_camellia_256_cfb, EVP_camellia_128_cfb1, EVP_camellia_192_cfb1, EVP_camellia_256_cfb1, EVP_camellia_128_cfb8, EVP_camellia_192_cfb8, EVP_camellia_256_cfb8, EVP_camellia_128_cfb128, EVP_camellia_192_cfb128, EVP_camellia_256_cfb128, EVP_camellia_128_ctr, EVP_camellia_192_ctr, EVP_camellia_256_ctr, EVP_camellia_128_ecb, EVP_camellia_192_ecb, EVP_camellia_256_ecb, EVP_camellia_128_ofb, EVP_camellia_192_ofb, EVP_camellia_256_ofb - EVP Camellia cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_ciphername(void)</code></pre><p>EVP_ciphername is used a placeholder for any of the described cipher functions, such as EVP_camellia_128_cbc.</p><h2>DESCRIPTION</h2>
<p>The Camellia encryption algorithm for EVP.</p>
<dl> 
<dt><b>EVP_camellia_128_cbc()</b>, <b>EVP_camellia_192_cbc()</b>, <b>EVP_camellia_256_cbc()</b>, <b>EVP_camellia_128_cfb()</b>, <b>EVP_camellia_192_cfb()</b>, <b>EVP_camellia_256_cfb()</b>, <b>EVP_camellia_128_cfb1()</b>, <b>EVP_camellia_192_cfb1()</b>, <b>EVP_camellia_256_cfb1()</b>, <b>EVP_camellia_128_cfb8()</b>, <b>EVP_camellia_192_cfb8()</b>, <b>EVP_camellia_256_cfb8()</b>, <b>EVP_camellia_128_cfb128()</b>, <b>EVP_camellia_192_cfb128()</b>, <b>EVP_camellia_256_cfb128()</b>, <b>EVP_camellia_128_ctr()</b>, <b>EVP_camellia_192_ctr()</b>, <b>EVP_camellia_256_ctr()</b>, <b>EVP_camellia_128_ecb()</b>, <b>EVP_camellia_192_ecb()</b>, <b>EVP_camellia_256_ecb()</b>, <b>EVP_camellia_128_ofb()</b>, <b>EVP_camellia_192_ofb()</b>, <b>EVP_camellia_256_ofb()</b></dt> 
<dd>Camellia for 128, 192 and 256 bit keys in the following modes: CBC, CFB with 128-bit shift, CFB with 1-bit shift, CFB with 8-bit shift, CTR, ECB and OFB.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-CAMELLIA</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
