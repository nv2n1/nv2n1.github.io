---
title: "EVP_seed_cfb128(3)"
name: "evp_seed_cfb128"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_seed_cfb128/"
description: "EVP_seed_cbc, EVP_seed_cfb, EVP_seed_cfb128, EVP_seed_ecb, EVP_seed_ofb – EVP SEED cipher"
---

<p>EVP_seed_cbc, EVP_seed_cfb, EVP_seed_cfb128, EVP_seed_ecb, EVP_seed_ofb – EVP SEED cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_seed_cbc(void);
 const EVP_CIPHER *EVP_seed_cfb(void);
 const EVP_CIPHER *EVP_seed_cfb128(void);
 const EVP_CIPHER *EVP_seed_ecb(void);
 const EVP_CIPHER *EVP_seed_ofb(void);</code></pre><h2>DESCRIPTION</h2>
<p>The SEED encryption algorithm for EVP.</p>
<p>All modes below use a key length of 128 bits and acts on blocks of 128-bits.</p>
<dl> 
<dt><b>EVP_seed_cbc()</b>, <b>EVP_seed_cfb()</b>, <b>EVP_seed_cfb128()</b>, <b>EVP_seed_ecb()</b>, <b>EVP_seed_ofb()</b></dt> 
<dd>The SEED encryption algorithm in CBC, CFB, ECB and OFB modes respectively.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-SEED</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
