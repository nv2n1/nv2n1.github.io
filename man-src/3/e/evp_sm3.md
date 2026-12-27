---
title: "EVP_sm3(3)"
name: "evp_sm3"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_sm3/"
description: "EVP_sm3 – SM3 for EVP"
---

<p>EVP_sm3 – SM3 for EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_sm3(void);</code></pre><h2>DESCRIPTION</h2>
<p>SM3 is a cryptographic hash function with a 256-bit output, defined in GB/T 32905-2016.</p>
<dl> 
<dt><b>EVP_sm3()</b></dt> 
<dd>The SM3 hash function.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling this function multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-SM3</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>GB/T 32905-2016 and GM/T 0004-2012.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved. Copyright 2017 Ribose Inc. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
