---
title: "EVP_ripemd160(3)"
name: "evp_ripemd160"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_ripemd160/"
description: "EVP_ripemd160 – RIPEMD160 For EVP"
---

<p>EVP_ripemd160 – RIPEMD160 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_ripemd160(void);</code></pre><h2>DESCRIPTION</h2>
<p>RIPEMD-160 is a cryptographic hash function first published in 1996 belonging to the RIPEMD family (RACE Integrity Primitives Evaluation Message Digest). This implementation is only available with the legacy provider.</p>
<dl> 
<dt><b>EVP_ripemd160()</b></dt> 
<dd>The RIPEMD-160 algorithm which produces a 160-bit output from a given input.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling this function multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-RIPEMD160</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>ISO/IEC 10118-3:2016 Dedicated Hash-Function 1 (RIPEMD-160).</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>provider</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
