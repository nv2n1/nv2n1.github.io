---
title: "evp_md4(3)"
name: "evp_md4"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_md4/"
description: "EVP_md4 – MD4 For EVP"
---

<p>EVP_md4 – MD4 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_md4(void);</code></pre><h2>DESCRIPTION</h2>
<p>MD4 is a cryptographic hash function standardized in RFC 1320 and designed by Ronald Rivest, first published in 1990. This implementation is only available with the legacy provider.</p>
<dl> 
<dt><b>EVP_md4()</b></dt> 
<dd>The MD4 algorithm which produces a 128-bit output from a given input.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling this function multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-MD4</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 1320.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>provider</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
