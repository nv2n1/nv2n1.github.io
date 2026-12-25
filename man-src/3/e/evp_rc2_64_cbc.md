---
title: "evp_rc2_64_cbc(3)"
name: "evp_rc2_64_cbc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_rc2_64_cbc/"
description: "EVP_rc2_cbc, EVP_rc2_cfb, EVP_rc2_cfb64, EVP_rc2_ecb, EVP_rc2_ofb, EVP_rc2_40_cbc, EVP_rc2_64_cbc – EVP RC2 cipher"
---

<p>EVP_rc2_cbc, EVP_rc2_cfb, EVP_rc2_cfb64, EVP_rc2_ecb, EVP_rc2_ofb, EVP_rc2_40_cbc, EVP_rc2_64_cbc – EVP RC2 cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_rc2_cbc(void);
 const EVP_CIPHER *EVP_rc2_cfb(void);
 const EVP_CIPHER *EVP_rc2_cfb64(void);
 const EVP_CIPHER *EVP_rc2_ecb(void);
 const EVP_CIPHER *EVP_rc2_ofb(void);
 const EVP_CIPHER *EVP_rc2_40_cbc(void);
 const EVP_CIPHER *EVP_rc2_64_cbc(void);</code></pre><h2>DESCRIPTION</h2>
<p>The RC2 encryption algorithm for EVP.</p>
<dl> 
<dt><b>EVP_rc2_cbc()</b>, <b>EVP_rc2_cfb()</b>, <b>EVP_rc2_cfb64()</b>, <b>EVP_rc2_ecb()</b>, <b>EVP_rc2_ofb()</b></dt> 
<dd>RC2 encryption algorithm in CBC, CFB, ECB and OFB modes respectively. This is a variable key length cipher with an additional parameter called &quot;effective key bits&quot; or &quot;effective key length&quot;. By default both are set to 128 bits.</dd> 
<dt><b>EVP_rc2_40_cbc()</b>, <b>EVP_rc2_64_cbc()</b></dt> 
<dd>RC2 algorithm in CBC mode with a default key length and effective key length of 40 and 64 bits. <p>WARNING: these functions are obsolete. Their usage should be replaced with the <b>EVP_rc2_cbc()</b>, <b>EVP_CIPHER_CTX_set_key_length()</b> and <b>EVP_CIPHER_CTX_ctrl()</b> functions to set the key length and effective key length.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-RC2</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
