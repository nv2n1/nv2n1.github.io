---
title: "EVP_cast5_cfb64(3)"
name: "evp_cast5_cfb64"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_cast5_cfb64/"
description: "EVP_cast5_cbc, EVP_cast5_cfb, EVP_cast5_cfb64, EVP_cast5_ecb, EVP_cast5_ofb – EVP CAST cipher"
---

<p>EVP_cast5_cbc, EVP_cast5_cfb, EVP_cast5_cfb64, EVP_cast5_ecb, EVP_cast5_ofb – EVP CAST cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_cast5_cbc(void);
 const EVP_CIPHER *EVP_cast5_cfb(void);
 const EVP_CIPHER *EVP_cast5_cfb64(void);
 const EVP_CIPHER *EVP_cast5_ecb(void);
 const EVP_CIPHER *EVP_cast5_ofb(void);</code></pre><h2>DESCRIPTION</h2>
<p>The CAST encryption algorithm for EVP.</p>
<p>This is a variable key length cipher.</p>
<dl> 
<dt><b>EVP_cast5_cbc()</b>, <b>EVP_cast5_ecb()</b>, <b>EVP_cast5_cfb()</b>, <b>EVP_cast5_cfb64()</b>, <b>EVP_cast5_ofb()</b></dt> 
<dd>CAST encryption algorithm in CBC, ECB, CFB and OFB modes respectively.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-CAST</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
