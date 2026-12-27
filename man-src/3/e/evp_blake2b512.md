---
title: "EVP_blake2b512(3)"
name: "evp_blake2b512"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_blake2b512/"
description: "EVP_blake2b512, EVP_blake2s256 – BLAKE2 For EVP"
---

<p>EVP_blake2b512, EVP_blake2s256 – BLAKE2 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_blake2b512(void);
 const EVP_MD *EVP_blake2s256(void);</code></pre><h2>DESCRIPTION</h2>
<p>BLAKE2 is an improved version of BLAKE, which was submitted to the NIST SHA-3 algorithm competition. The BLAKE2s and BLAKE2b algorithms are described in RFC 7693.</p>
<dl> 
<dt><b>EVP_blake2s256()</b></dt> 
<dd>The BLAKE2s algorithm that produces a 256-bit output from a given input.</dd> 
<dt><b>EVP_blake2b512()</b></dt> 
<dd>The BLAKE2b algorithm that produces a 512-bit output from a given input.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-BLAKE2</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p>
<p>Both algorithms support a variable-length digest, but this is only available through <b>EVP_MD-BLAKE2</b>(7).</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>RFC 7693.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
