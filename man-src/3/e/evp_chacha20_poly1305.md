---
title: "EVP_chacha20_poly1305(3)"
name: "evp_chacha20_poly1305"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_chacha20_poly1305/"
description: "EVP_chacha20, EVP_chacha20_poly1305 – EVP ChaCha20 stream cipher"
---

<p>EVP_chacha20, EVP_chacha20_poly1305 – EVP ChaCha20 stream cipher</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_CIPHER *EVP_chacha20(void);
 const EVP_CIPHER *EVP_chacha20_poly1305(void);</code></pre><h2>DESCRIPTION</h2>
<p>The ChaCha20 stream cipher for EVP.</p>
<dl> 
<dt><b>EVP_chacha20()</b></dt> 
<dd>The ChaCha20 stream cipher. The key length is 256 bits, the IV is 128 bits long. The first 64 bits consists of a counter in little-endian order followed by a 64 bit nonce. For example a nonce of: <p>0000000000000002</p> <p>With an initial counter of 42 (2a in hex) would be expressed as:</p> <p>2a000000000000000000000000000002</p> </dd> 
<dt><b>EVP_chacha20_poly1305()</b></dt> 
<dd>Authenticated encryption with ChaCha20-Poly1305. Like <b>EVP_chacha20()</b>, the key is 256 bits and the IV is 96 bits. This supports additional authenticated data (AAD) and produces a 128-bit authentication tag. See the &quot;AEAD INTERFACE&quot; in <b>EVP_EncryptInit</b>(3) section for more information.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_CIPHER_fetch</b>(3) with <b>EVP_CIPHER-CHACHA</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p>
<p>RFC 7539 &lt;https://www.rfc-editor.org/rfc/rfc7539.html#section-2.4&gt; uses a 32 bit counter and a 96 bit nonce for the IV.</p> <h2>RETURN VALUES</h2>
<p>These functions return an <b>EVP_CIPHER</b> structure that contains the implementation of the symmetric cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
