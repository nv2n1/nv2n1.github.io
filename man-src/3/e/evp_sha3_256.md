---
title: "EVP_sha3_256(3)"
name: "evp_sha3_256"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_sha3_256/"
description: "EVP_sha3_224, EVP_sha3_256, EVP_sha3_384, EVP_sha3_512, EVP_shake128, EVP_shake256 – SHA-3 For EVP"
---

<p>EVP_sha3_224, EVP_sha3_256, EVP_sha3_384, EVP_sha3_512, EVP_shake128, EVP_shake256 – SHA-3 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_sha3_224(void);
 const EVP_MD *EVP_sha3_256(void);
 const EVP_MD *EVP_sha3_384(void);
 const EVP_MD *EVP_sha3_512(void);
 const EVP_MD *EVP_shake128(void);
 const EVP_MD *EVP_shake256(void);</code></pre><h2>DESCRIPTION</h2>
<p>SHA-3 (Secure Hash Algorithm 3) is a family of cryptographic hash functions standardized in NIST FIPS 202, first published in 2015. It is based on the Keccak algorithm.</p>
<dl> 
<dt><b>EVP_sha3_224()</b>, <b>EVP_sha3_256()</b>, <b>EVP_sha3_384()</b>, <b>EVP_sha3_512()</b></dt> 
<dd>The SHA-3 SHA-3-224, SHA-3-256, SHA-3-384, and SHA-3-512 algorithms respectively. They produce 224, 256, 384 and 512 bits of output from a given input.</dd> 
<dt><b>EVP_shake128()</b>, <b>EVP_shake256()</b></dt> 
<dd>The SHAKE-128 and SHAKE-256 Extendable Output Functions (XOF) that can generate a variable hash length. <p>Specifically, <b>EVP_shake128</b> provides an overall security of 128 bits, while <b>EVP_shake256</b> provides that of 256 bits.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-SHA3</b>(7) or <b>EVP_MD-SHAKE</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>NIST FIPS 202.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
