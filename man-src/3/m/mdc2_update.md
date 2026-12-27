---
title: "MDC2_Update(3)"
name: "mdc2_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdc2_update/"
description: "MDC2, MDC2_Init, MDC2_Update, MDC2_Final – MDC2 hash function"
---

<p>MDC2, MDC2_Init, MDC2_Update, MDC2_Final – MDC2 hash function</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/mdc2.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> unsigned char *MDC2(const unsigned char *d, unsigned long n,
                     unsigned char *md);
 int MDC2_Init(MDC2_CTX *c);
 int MDC2_Update(MDC2_CTX *c, const unsigned char *data,
                 unsigned long len);
 int MDC2_Final(unsigned char *md, MDC2_CTX *c);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b><a href="/docs/linux/man/3-evp_digestinit_ex/">EVP_DigestInit_ex</a></b>(3), <b><a href="/docs/linux/man/3-evp_digestupdate/">EVP_DigestUpdate</a></b>(3) and <b><a href="/docs/linux/man/3-evp_digestfinal_ex/">EVP_DigestFinal_ex</a></b>(3).</p>
<p>MDC2 is a method to construct hash functions with 128 bit output from block ciphers. These functions are an implementation of MDC2 with DES.</p>
<p><b>MDC2()</b> computes the MDC2 message digest of the <b>n</b> bytes at <b>d</b> and places it in <b>md</b> (which must have space for MDC2_DIGEST_LENGTH == 16 bytes of output). If <b>md</b> is NULL, the digest is placed in a static array.</p>
<p>The following functions may be used if the message is not completely stored in memory:</p>
<p><b>MDC2_Init()</b> initializes a <b>MDC2_CTX</b> structure.</p>
<p><b>MDC2_Update()</b> can be called repeatedly with chunks of the message to be hashed (<b>len</b> bytes at <b>data</b>).</p>
<p><b>MDC2_Final()</b> places the message digest in <b>md</b>, which must have space for MDC2_DIGEST_LENGTH == 16 bytes of output, and erases the <b>MDC2_CTX</b>.</p>
<p>Applications should use the higher level functions <b>EVP_DigestInit</b>(3) etc. instead of calling the hash functions directly.</p> <h2>RETURN VALUES</h2>
<p><b>MDC2()</b> returns a pointer to the hash value.</p>
<p><b>MDC2_Init()</b>, <b>MDC2_Update()</b> and <b>MDC2_Final()</b> return 1 for success, 0 otherwise.</p> <h2>CONFORMING TO</h2>
<p>ISO/IEC 10118-2:2000 Hash-Function 2, with DES as the underlying block cipher.</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestInit</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
