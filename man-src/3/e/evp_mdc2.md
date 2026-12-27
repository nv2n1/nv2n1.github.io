---
title: "EVP_mdc2(3)"
name: "evp_mdc2"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_mdc2/"
description: "EVP_mdc2 – MDC-2 For EVP"
---

<p>EVP_mdc2 – MDC-2 For EVP</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const EVP_MD *EVP_mdc2(void);</code></pre><h2>DESCRIPTION</h2>
<p>MDC-2 (Modification Detection Code 2 or Meyer-Schilling) is a cryptographic hash function based on a block cipher. This implementation is only available with the legacy provider.</p>
<dl> 
<dt><b>EVP_mdc2()</b></dt> 
<dd>The MDC-2DES algorithm of using MDC-2 with the DES block cipher. It produces a 128-bit output from a given input.</dd>
</dl> <h2>NOTES</h2>
<p>Developers should be aware of the negative performance implications of calling this function multiple times and should consider using <b>EVP_MD_fetch</b>(3) with <b>EVP_MD-MDC2</b>(7) instead. See &quot;Performance&quot; in <b>crypto</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p>These functions return a <b>EVP_MD</b> structure that contains the implementation of the message digest.</p> <h2>CONFORMING TO</h2>
<p>ISO/IEC 10118-2:2000 Hash-Function 2, with DES as the underlying block cipher.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>provider</b>(7), <b>EVP_DigestInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
