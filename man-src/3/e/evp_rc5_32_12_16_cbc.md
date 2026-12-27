---
title: "EVP_rc5_32_12_16_cbc(3)"
name: "evp_rc5_32_12_16_cbc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_rc5_32_12_16_cbc/"
description: "EVP_rc5_32_12_16_cbc, EVP_rc5_32_12_16_cfb, EVP_rc5_32_12_16_cfb64, EVP_rc5_32_12_16_ecb, EVP_rc5_32_12_16_ofb – EVP RC5 cipher"
---

<p>EVP_rc5_32_12_16_cbc, EVP_rc5_32_12_16_cfb, EVP_rc5_32_12_16_cfb64, EVP_rc5_32_12_16_ecb, EVP_rc5_32_12_16_ofb – EVP RC5 cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_rc5_32_12_16_cbc(void);
 const EVP_CIPHER *EVP_rc5_32_12_16_cfb(void);
 const EVP_CIPHER *EVP_rc5_32_12_16_cfb64(void);
 const EVP_CIPHER *EVP_rc5_32_12_16_ecb(void);
 const EVP_CIPHER *EVP_rc5_32_12_16_ofb(void);</code></pre><h2>DESCRIPTION</h2>
<p>The RC5 encryption algorithm for EVP.</p>
<dl> 
<dt><b>EVP_rc5_32_12_16_cbc()</b>, <b>EVP_rc5_32_12_16_cfb()</b>, <b>EVP_rc5_32_12_16_cfb64()</b>, <b>EVP_rc5_32_12_16_ecb()</b>, <b>EVP_rc5_32_12_16_ofb()</b></dt> 
<dd>RC5 encryption algorithm in CBC, CFB, ECB and OFB modes respectively. This is a variable key length cipher with an additional &quot;number of rounds&quot; parameter. By default the key length is set to 128 bits and 12 rounds. Alternative key lengths can be set using <b><a href="/docs/linux/man/3-evp_cipher_ctx_set_key_length/">EVP_CIPHER_CTX_set_key_length</a></b>(3). The maximum key length is 2040 bits. <p>The following rc5 specific <i>ctrl</i>s are supported (see <b><a href="/docs/linux/man/3-evp_cipher_ctx_ctrl/">EVP_CIPHER_CTX_ctrl</a></b>(3)).</p> </dd>
</dl> <dl> 
<dt>EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_SET_RC5_ROUNDS, rounds, NULL)</dt> 
<dd>Sets the number of rounds to <b>rounds</b>. This must be one of RC5_8_ROUNDS, RC5_12_ROUNDS or RC5_16_ROUNDS.</dd> 
<dt>EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_GET_RC5_ROUNDS, 0, &amp;rounds)</dt> 
<dd>Stores the number of rounds currently configured in <b>*rounds</b> where <b>*rounds</b> is an int.</dd>
</dl>  <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-RC5</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
