---
title: "EVP_sm4_cfb128(3)"
name: "evp_sm4_cfb128"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_sm4_cfb128/"
description: "EVP_sm4_cbc, EVP_sm4_ecb, EVP_sm4_cfb, EVP_sm4_cfb128, EVP_sm4_ofb, EVP_sm4_ctr – EVP SM4 cipher"
---

<p>EVP_sm4_cbc, EVP_sm4_ecb, EVP_sm4_cfb, EVP_sm4_cfb128, EVP_sm4_ofb, EVP_sm4_ctr – EVP SM4 cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_sm4_cbc(void);
 const EVP_CIPHER *EVP_sm4_ecb(void);
 const EVP_CIPHER *EVP_sm4_cfb(void);
 const EVP_CIPHER *EVP_sm4_cfb128(void);
 const EVP_CIPHER *EVP_sm4_ofb(void);
 const EVP_CIPHER *EVP_sm4_ctr(void);</code></pre><h2>DESCRIPTION</h2>
<p>The SM4 blockcipher (GB/T 32907-2016) for EVP.</p>
<p>All modes below use a key length of 128 bits and acts on blocks of 128 bits.</p>
<dl> 
<dt><b>EVP_sm4_cbc()</b>, <b>EVP_sm4_ecb()</b>, <b>EVP_sm4_cfb()</b>, <b>EVP_sm4_cfb128()</b>, <b>EVP_sm4_ofb()</b>, <b>EVP_sm4_ctr()</b></dt> 
<dd>The SM4 blockcipher with a 128-bit key in CBC, ECB, CFB, OFB and CTR modes respectively.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-SM4</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved. Copyright 2017 Ribose Inc. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
