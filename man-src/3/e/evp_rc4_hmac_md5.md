---
title: "EVP_rc4_hmac_md5(3)"
name: "evp_rc4_hmac_md5"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_rc4_hmac_md5/"
description: "EVP_rc4, EVP_rc4_40, EVP_rc4_hmac_md5 – EVP RC4 stream cipher"
---

<p>EVP_rc4, EVP_rc4_40, EVP_rc4_hmac_md5 – EVP RC4 stream cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_rc4(void);
 const EVP_CIPHER *EVP_rc4_40(void);
 const EVP_CIPHER *EVP_rc4_hmac_md5(void);</code></pre><h2>DESCRIPTION</h2>
<p>The RC4 stream cipher for EVP.</p>
<dl> 
<dt><b>EVP_rc4()</b></dt> 
<dd>RC4 stream cipher. This is a variable key length cipher with a default key length of 128 bits.</dd> 
<dt><b>EVP_rc4_40()</b></dt> 
<dd>RC4 stream cipher with 40 bit key length. <p>WARNING: this function is obsolete. Its usage should be replaced with the <b>EVP_rc4()</b> and the <b>EVP_CIPHER_CTX_set_key_length()</b> functions.</p> </dd> 
<dt><b>EVP_rc4_hmac_md5()</b></dt> 
<dd>Authenticated encryption with the RC4 stream cipher with MD5 as HMAC. <p>WARNING: this is not intended for usage outside of TLS and requires calling of some undocumented ctrl functions. These ciphers do not conform to the EVP AEAD interface.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-RC4</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
