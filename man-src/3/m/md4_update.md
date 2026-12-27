---
title: "MD4_Update(3)"
name: "md4_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-md4_update/"
description: "MD2, MD4, MD5, MD2_Init, MD2_Update, MD2_Final, MD4_Init, MD4_Update, MD4_Final, MD5_Init, MD5_Update, MD5_Final – MD2, MD4, and MD5 hash functions"
---

<p>MD2, MD4, MD5, MD2_Init, MD2_Update, MD2_Final, MD4_Init, MD4_Update, MD4_Final, MD5_Init, MD5_Update, MD5_Final – MD2, MD4, and MD5 hash functions</p> <h2>SYNOPSIS</h2>
<p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/md2.h&gt;
 unsigned char *MD2(const unsigned char *d, unsigned long n, unsigned char *md);
 int MD2_Init(MD2_CTX *c);
 int MD2_Update(MD2_CTX *c, const unsigned char *data, unsigned long len);
 int MD2_Final(unsigned char *md, MD2_CTX *c);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/md4.h&gt;
 unsigned char *MD4(const unsigned char *d, unsigned long n, unsigned char *md);
 int MD4_Init(MD4_CTX *c);
 int MD4_Update(MD4_CTX *c, const void *data, unsigned long len);
 int MD4_Final(unsigned char *md, MD4_CTX *c);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/md5.h&gt;
 unsigned char *MD5(const unsigned char *d, unsigned long n, unsigned char *md);
 int MD5_Init(MD5_CTX *c);
 int MD5_Update(MD5_CTX *c, const void *data, unsigned long len);
 int MD5_Final(unsigned char *md, MD5_CTX *c);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b><a href="/docs/linux/man/3-evp_digestinit_ex/">EVP_DigestInit_ex</a></b>(3), <b><a href="/docs/linux/man/3-evp_digestupdate/">EVP_DigestUpdate</a></b>(3) and <b><a href="/docs/linux/man/3-evp_digestfinal_ex/">EVP_DigestFinal_ex</a></b>(3).</p>
<p>MD2, MD4, and MD5 are cryptographic hash functions with a 128 bit output.</p>
<p><b>MD2()</b>, <b>MD4()</b>, and <b>MD5()</b> compute the MD2, MD4, and MD5 message digest of the <b>n</b> bytes at <b>d</b> and place it in <b>md</b> (which must have space for MD2_DIGEST_LENGTH == MD4_DIGEST_LENGTH == MD5_DIGEST_LENGTH == 16 bytes of output). If <b>md</b> is NULL, the digest is placed in a static array.</p>
<p>The following functions may be used if the message is not completely stored in memory:</p>
<p><b>MD2_Init()</b> initializes a <b>MD2_CTX</b> structure.</p>
<p><b>MD2_Update()</b> can be called repeatedly with chunks of the message to be hashed (<b>len</b> bytes at <b>data</b>).</p>
<p><b>MD2_Final()</b> places the message digest in <b>md</b>, which must have space for MD2_DIGEST_LENGTH == 16 bytes of output, and erases the <b>MD2_CTX</b>.</p>
<p><b>MD4_Init()</b>, <b>MD4_Update()</b>, <b>MD4_Final()</b>, <b>MD5_Init()</b>, <b>MD5_Update()</b>, and <b>MD5_Final()</b> are analogous using an <b>MD4_CTX</b> and <b>MD5_CTX</b> structure. The parameter <b>MUST NOT</b> be NULL.</p>
<p>Applications should use the higher level functions <b>EVP_DigestInit</b>(3) etc. instead of calling the hash functions directly.</p> <h2>NOTE</h2>
<p>MD2, MD4, and MD5 are recommended only for compatibility with existing applications. In new applications, hashes from the SHA-2 or SHA-3 family should be preferred.</p> <h2>RETURN VALUES</h2>
<p><b>MD2()</b>, <b>MD4()</b>, and <b>MD5()</b> return pointers to the hash value.</p>
<p><b>MD2_Init()</b>, <b>MD2_Update()</b>, <b>MD2_Final()</b>, <b>MD4_Init()</b>, <b>MD4_Update()</b>, <b>MD4_Final()</b>, <b>MD5_Init()</b>, <b>MD5_Update()</b>, and <b>MD5_Final()</b> return 1 for success, 0 otherwise.</p> <h2>CONFORMING TO</h2>
<p>RFC 1319, RFC 1320, RFC 1321</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestInit</b>(3), <b>EVP_MD-SHA2</b>(7), <b>EVP_MD-SHA3</b>(7)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
