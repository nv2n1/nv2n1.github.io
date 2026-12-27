---
title: "EVP_aria_256_cfb128(3)"
name: "evp_aria_256_cfb128"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_aria_256_cfb128/"
description: "EVP_aria_128_cbc, EVP_aria_192_cbc, EVP_aria_256_cbc, EVP_aria_128_cfb, EVP_aria_192_cfb, EVP_aria_256_cfb, EVP_aria_128_cfb1, EVP_aria_192_cfb1, EVP_aria_256_cfb1, EVP_aria_128_cfb8, EVP_aria_192_cfb8, EVP_aria_256_cfb8, EVP_aria_128_cfb128, EVP_aria_192_cfb128, EVP_aria_256_cfb128, EVP_aria_128_ctr, EVP_aria_192_ctr, EVP_aria_256_ctr, EVP_aria_128_ecb, EVP_aria_192_ecb, EVP_aria_256_ecb, EVP_aria_128_ofb, EVP_aria_192_ofb, EVP_aria_256_ofb, EVP_aria_128_ccm, EVP_aria_192_ccm, EVP_aria_256_ccm, EVP_aria_128_gcm, EVP_aria_192_gcm, EVP_aria_256_gcm – EVP ARIA cipher"
---

<p>EVP_aria_128_cbc, EVP_aria_192_cbc, EVP_aria_256_cbc, EVP_aria_128_cfb, EVP_aria_192_cfb, EVP_aria_256_cfb, EVP_aria_128_cfb1, EVP_aria_192_cfb1, EVP_aria_256_cfb1, EVP_aria_128_cfb8, EVP_aria_192_cfb8, EVP_aria_256_cfb8, EVP_aria_128_cfb128, EVP_aria_192_cfb128, EVP_aria_256_cfb128, EVP_aria_128_ctr, EVP_aria_192_ctr, EVP_aria_256_ctr, EVP_aria_128_ecb, EVP_aria_192_ecb, EVP_aria_256_ecb, EVP_aria_128_ofb, EVP_aria_192_ofb, EVP_aria_256_ofb, EVP_aria_128_ccm, EVP_aria_192_ccm, EVP_aria_256_ccm, EVP_aria_128_gcm, EVP_aria_192_gcm, EVP_aria_256_gcm, - EVP ARIA cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_ciphername(void)</code></pre><p>EVP_ciphername is used a placeholder for any of the described cipher functions, such as EVP_aria_128_cbc.</p><h2>DESCRIPTION</h2>
<p>The ARIA encryption algorithm for EVP.</p>
<dl> 
<dt><b>EVP_aria_128_cbc()</b>, <b>EVP_aria_192_cbc()</b>, <b>EVP_aria_256_cbc()</b>, <b>EVP_aria_128_cfb()</b>, <b>EVP_aria_192_cfb()</b>, <b>EVP_aria_256_cfb()</b>, <b>EVP_aria_128_cfb1()</b>, <b>EVP_aria_192_cfb1()</b>, <b>EVP_aria_256_cfb1()</b>, <b>EVP_aria_128_cfb8()</b>, <b>EVP_aria_192_cfb8()</b>, <b>EVP_aria_256_cfb8()</b>, <b>EVP_aria_128_cfb128()</b>, <b>EVP_aria_192_cfb128()</b>, <b>EVP_aria_256_cfb128()</b>, <b>EVP_aria_128_ctr()</b>, <b>EVP_aria_192_ctr()</b>, <b>EVP_aria_256_ctr()</b>, <b>EVP_aria_128_ecb()</b>, <b>EVP_aria_192_ecb()</b>, <b>EVP_aria_256_ecb()</b>, <b>EVP_aria_128_ofb()</b>, <b>EVP_aria_192_ofb()</b>, <b>EVP_aria_256_ofb()</b></dt> 
<dd>ARIA for 128, 192 and 256 bit keys in the following modes: CBC, CFB with 128-bit shift, CFB with 1-bit shift, CFB with 8-bit shift, CTR, ECB and OFB.</dd> 
<dt><b>EVP_aria_128_ccm()</b>, <b>EVP_aria_192_ccm()</b>, <b>EVP_aria_256_ccm()</b>, <b>EVP_aria_128_gcm()</b>, <b>EVP_aria_192_gcm()</b>, <b>EVP_aria_256_gcm()</b>,</dt> 
<dd>ARIA for 128, 192 and 256 bit keys in CBC-MAC Mode (CCM) and Galois Counter Mode (GCM). These ciphers require additional control operations to function correctly, see the &quot;AEAD INTERFACE&quot; in <b>EVP_EncryptInit</b>(3) section for details.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-ARIA</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
