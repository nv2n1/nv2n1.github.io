---
title: "evp_bytestokey(3)"
name: "evp_bytestokey"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_bytestokey/"
description: "evp_bytestokey – password based encryption routine"
---

<p>EVP_BytesToKey – password based encryption routine</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_BytesToKey(const EVP_CIPHER *type, const EVP_MD *md,
                    const unsigned char *salt,
                    const unsigned char *data, int datal, int count,
                    unsigned char *key, unsigned char *iv);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_BytesToKey()</b> derives a key and IV from various parameters. <b>type</b> is the cipher to derive the key and IV for. <b>md</b> is the message digest to use. The <b>salt</b> parameter is used as a salt in the derivation: it should point to an 8 byte buffer or NULL if no salt is used. <b>data</b> is a buffer containing <b>datal</b> bytes which is used to derive the keying data. <b>count</b> is the iteration count to use. The derived key and IV will be written to <b>key</b> and <b>iv</b> respectively.</p> <h2>NOTES</h2>
<p>A typical application of this function is to derive keying material for an encryption algorithm from a password in the <b>data</b> parameter.</p>
<p>Increasing the <b>count</b> parameter slows down the algorithm which makes it harder for an attacker to perform a brute force attack using a large number of candidate passwords.</p>
<p>If the total key and IV length is less than the digest length and <b>MD5</b> is used then the derivation algorithm is compatible with PKCS#5 v1.5 otherwise a non standard extension is used to derive the extra data.</p>
<p>Newer applications should use a more modern algorithm such as PBKDF2 as defined in PKCS#5v2.1 and provided by PKCS5_PBKDF2_HMAC.</p> <h2>KEY DERIVATION ALGORITHM</h2>
<p>The key and IV is derived by concatenating D_1, D_2, etc until enough data is available for the key and IV. D_i is defined as:</p>

<pre>        D_i = HASH^count(D_(i-1) || data || salt)
</pre>
<p>where || denotes concatenation, D_0 is empty, HASH is the digest algorithm in use, HASH^1(data) is simply HASH(data), HASH^2(data) is HASH(HASH(data)) and so on.</p>
<p>The initial bytes are used for the key and the subsequent bytes for the IV.</p> <h2>RETURN VALUES</h2>
<p>If <b>data</b> is NULL, then <b>EVP_BytesToKey()</b> returns the number of bytes needed to store the derived key. Otherwise, <b>EVP_BytesToKey()</b> returns the size of the derived key in bytes, or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>PKCS5_PBKDF2_HMAC</b>(3), <b>EVP_EncryptInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
