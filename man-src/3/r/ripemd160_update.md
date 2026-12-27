---
title: "RIPEMD160_Update(3)"
name: "ripemd160_update"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ripemd160_update/"
description: "RIPEMD160, RIPEMD160_Init, RIPEMD160_Update, RIPEMD160_Final – RIPEMD-160 hash function"
---

<p>RIPEMD160, RIPEMD160_Init, RIPEMD160_Update, RIPEMD160_Final – RIPEMD-160 hash function</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ripemd.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> unsigned char *RIPEMD160(const unsigned char *d, unsigned long n,
                          unsigned char *md);
 int RIPEMD160_Init(RIPEMD160_CTX *c);
 int RIPEMD160_Update(RIPEMD160_CTX *c, const void *data, unsigned long len);
 int RIPEMD160_Final(unsigned char *md, RIPEMD160_CTX *c);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b><a href="/docs/linux/man/3-evp_digestinit_ex/">EVP_DigestInit_ex</a></b>(3), <b><a href="/docs/linux/man/3-evp_digestupdate/">EVP_DigestUpdate</a></b>(3) and <b><a href="/docs/linux/man/3-evp_digestfinal_ex/">EVP_DigestFinal_ex</a></b>(3).</p>
<p>RIPEMD-160 is a cryptographic hash function with a 160 bit output.</p>
<p><b>RIPEMD160()</b> computes the RIPEMD-160 message digest of the <b>n</b> bytes at <b>d</b> and places it in <b>md</b> (which must have space for RIPEMD160_DIGEST_LENGTH == 20 bytes of output). If <b>md</b> is NULL, the digest is placed in a static array.</p>
<p>The following functions may be used if the message is not completely stored in memory:</p>
<p><b>RIPEMD160_Init()</b> initializes a <b>RIPEMD160_CTX</b> structure.</p>
<p><b>RIPEMD160_Update()</b> can be called repeatedly with chunks of the message to be hashed (<b>len</b> bytes at <b>data</b>).</p>
<p><b>RIPEMD160_Final()</b> places the message digest in <b>md</b>, which must have space for RIPEMD160_DIGEST_LENGTH == 20 bytes of output, and erases the <b>RIPEMD160_CTX</b>.</p> <h2>RETURN VALUES</h2>
<p><b>RIPEMD160()</b> returns a pointer to the hash value.</p>
<p><b>RIPEMD160_Init()</b>, <b>RIPEMD160_Update()</b> and <b>RIPEMD160_Final()</b> return 1 for success, 0 otherwise.</p> <h2>NOTE</h2>
<p>Applications should use the higher level functions <b>EVP_DigestInit</b>(3) etc. instead of calling these functions directly.</p> <h2>CONFORMING TO</h2>
<p>ISO/IEC 10118-3:2016 Dedicated Hash-Function 1 (RIPEMD-160).</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestInit</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
