---
title: "EVP_des_ede3_cfb64(3)"
name: "evp_des_ede3_cfb64"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_des_ede3_cfb64/"
description: "EVP_des_cbc, EVP_des_cfb, EVP_des_cfb1, EVP_des_cfb8, EVP_des_cfb64, EVP_des_ecb, EVP_des_ofb, EVP_des_ede, EVP_des_ede_cbc, EVP_des_ede_cfb, EVP_des_ede_cfb64, EVP_des_ede_ecb, EVP_des_ede_ofb, EVP_des_ede3, EVP_des_ede3_cbc, EVP_des_ede3_cfb, EVP_des_ede3_cfb1, EVP_des_ede3_cfb8, EVP_des_ede3_cfb64, EVP_des_ede3_ecb, EVP_des_ede3_ofb, EVP_des_ede3_wrap – EVP DES cipher"
---

<p>EVP_des_cbc, EVP_des_cfb, EVP_des_cfb1, EVP_des_cfb8, EVP_des_cfb64, EVP_des_ecb, EVP_des_ofb, EVP_des_ede, EVP_des_ede_cbc, EVP_des_ede_cfb, EVP_des_ede_cfb64, EVP_des_ede_ecb, EVP_des_ede_ofb, EVP_des_ede3, EVP_des_ede3_cbc, EVP_des_ede3_cfb, EVP_des_ede3_cfb1, EVP_des_ede3_cfb8, EVP_des_ede3_cfb64, EVP_des_ede3_ecb, EVP_des_ede3_ofb, EVP_des_ede3_wrap - EVP DES cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_ciphername(void)</code></pre><p>EVP_ciphername is used a placeholder for any of the described cipher functions, such as EVP_des_cbc.</p><h2>DESCRIPTION</h2>
<p>The DES encryption algorithm for EVP.</p>
<dl> 
<dt><b>EVP_des_cbc()</b>, <b>EVP_des_ecb()</b>, <b>EVP_des_cfb()</b>, <b>EVP_des_cfb1()</b>, <b>EVP_des_cfb8()</b>, <b>EVP_des_cfb64()</b>, <b>EVP_des_ofb()</b></dt> 
<dd>DES in CBC, ECB, CFB with 64-bit shift, CFB with 1-bit shift, CFB with 8-bit shift and OFB modes. <p>None of these algorithms are provided by the OpenSSL default provider. To use them it is necessary to load either the OpenSSL legacy provider or another implementation.</p> </dd> 
<dt><b>EVP_des_ede()</b>, <b>EVP_des_ede_cbc()</b>, <b>EVP_des_ede_cfb()</b>, <b>EVP_des_ede_cfb64()</b>, <b>EVP_des_ede_ecb()</b>, <b>EVP_des_ede_ofb()</b></dt> 
<dd>Two key triple DES in ECB, CBC, CFB with 64-bit shift and OFB modes.</dd> 
<dt><b>EVP_des_ede3()</b>, <b>EVP_des_ede3_cbc()</b>, <b>EVP_des_ede3_cfb()</b>, <b>EVP_des_ede3_cfb1()</b>, <b>EVP_des_ede3_cfb8()</b>, <b>EVP_des_ede3_cfb64()</b>, <b>EVP_des_ede3_ecb()</b>, <b>EVP_des_ede3_ofb()</b></dt> 
<dd>Three-key triple DES in ECB, CBC, CFB with 64-bit shift, CFB with 1-bit shift, CFB with 8-bit shift and OFB modes.</dd> 
<dt><b>EVP_des_ede3_wrap()</b></dt> 
<dd>Triple-DES key wrap according to RFC 3217 Section 3.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-DES</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
