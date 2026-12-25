---
title: "pkcs5_pbkdf2_hmac_sha1(3)"
name: "pkcs5_pbkdf2_hmac_sha1"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs5_pbkdf2_hmac_sha1/"
description: "PKCS5_PBKDF2_HMAC, PKCS5_PBKDF2_HMAC_SHA1 – password based derivation routines with salt and iteration count"
---

<p>PKCS5_PBKDF2_HMAC, PKCS5_PBKDF2_HMAC_SHA1 – password based derivation routines with salt and iteration count</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int PKCS5_PBKDF2_HMAC(const char *pass, int passlen,
                       const unsigned char *salt, int saltlen, int iter,
                       const EVP_MD *digest,
                       int keylen, unsigned char *out);
 int PKCS5_PBKDF2_HMAC_SHA1(const char *pass, int passlen,
                            const unsigned char *salt, int saltlen, int iter,
                            int keylen, unsigned char *out);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS5_PBKDF2_HMAC()</b> derives a key from a password using a salt and iteration count as specified in RFC 2898.</p>
<p><b>pass</b> is the password used in the derivation of length <b>passlen</b>. <b>pass</b> is an optional parameter and can be NULL. If <b>passlen</b> is -1, then the function will calculate the length of <b>pass</b> using <b>strlen()</b>.</p>
<p><b>salt</b> is the salt used in the derivation of length <b>saltlen</b>. If the <b>salt</b> is NULL, then <b>saltlen</b> must be 0. The function will not attempt to calculate the length of the <b>salt</b> because it is not assumed to be NULL terminated.</p>
<p><b>iter</b> is the iteration count and its value should be greater than or equal to 1. RFC 2898 suggests an iteration count of at least 1000. Any <b>iter</b> value less than 1 is invalid; such values will result in failure and raise the PROV_R_INVALID_ITERATION_COUNT error.</p>
<p>Lower bounds checks are provider dependent and are described in the &quot;Supported parameters&quot; in <b>EVP_KDF-PBKDF2</b>(7) <b>OSSL_KDF_PARAM_PKCS5</b>.</p>
<p><b>digest</b> is the message digest function used in the derivation. <b>PKCS5_PBKDF2_HMAC_SHA1()</b> calls <b>PKCS5_PBKDF2_HMAC()</b> with <b>EVP_sha1()</b>.</p>
<p>The derived key will be written to <b>out</b>. The size of the <b>out</b> buffer is specified via <b>keylen</b>.</p> <h2>NOTES</h2>
<p>A typical application of this function is to derive keying material for an encryption algorithm from a password in the <b>pass</b>, a salt in <b>salt</b>, and an iteration count.</p>
<p>Increasing the <b>iter</b> parameter slows down the algorithm which makes it harder for an attacker to perform a brute force attack using a large number of candidate passwords.</p>
<p>These functions make no assumption regarding the given password. It will simply be treated as a byte sequence.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS5_PBKDF2_HMAC()</b> and <b>PBKCS5_PBKDF2_HMAC_SHA1()</b> return 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b><a href="/docs/linux/man/3-evp_bytestokey/">EVP_BytesToKey</a></b>(3), <b>passphrase-encoding</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
