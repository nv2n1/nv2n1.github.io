---
title: "EVP_md5_sha1(3)"
name: "evp_md5_sha1"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_md5_sha1/"
description: "EVP_md5, EVP_md5_sha1 – MD5 For EVP"
---

<p>EVP_md5, EVP_md5_sha1 – MD5 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_md5(void);
 const EVP_MD *EVP_md5_sha1(void);</code></pre><h2>DESCRIPTION</h2>
<p>MD5 is a cryptographic hash function standardized in RFC 1321 and designed by Ronald Rivest.</p>
<p>The CMU Software Engineering Institute considers MD5 unsuitable for further use since its security has been severely compromised.</p>
<dl> 
<dt><b>EVP_md5()</b></dt> 
<dd>The MD5 algorithm which produces a 128-bit output from a given input.</dd> 
<dt><b>EVP_md5_sha1()</b></dt> 
<dd>A hash algorithm of SSL v3 that combines MD5 with SHA-1 as described in RFC 6101. <p>WARNING: this algorithm is not intended for non-SSL usage.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling these functions multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-MD5</b>(7) or <b>EVP_MD-MD5-SHA1</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 1321.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
