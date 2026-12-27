---
title: "PKCS12_key_gen_utf8_ex(3)"
name: "pkcs12_key_gen_utf8_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_key_gen_utf8_ex/"
description: "PKCS12_key_gen_asc, PKCS12_key_gen_asc_ex, PKCS12_key_gen_uni, PKCS12_key_gen_uni_ex, PKCS12_key_gen_utf8, PKCS12_key_gen_utf8_ex – PKCS#12 Password based key derivation"
---

<p>PKCS12_key_gen_asc, PKCS12_key_gen_asc_ex, PKCS12_key_gen_uni, PKCS12_key_gen_uni_ex, PKCS12_key_gen_utf8, PKCS12_key_gen_utf8_ex – PKCS#12 Password based key derivation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 int PKCS12_key_gen_asc(const char *pass, int passlen, unsigned char *salt,
                        int saltlen, int id, int iter, int n,
                        unsigned char *out, const EVP_MD *md_type);
 int PKCS12_key_gen_asc_ex(const char *pass, int passlen, unsigned char *salt,
                           int saltlen, int id, int iter, int n,
                           unsigned char *out, const EVP_MD *md_type,
                           OSSL_LIB_CTX *ctx, const char *propq);
 int PKCS12_key_gen_uni(unsigned char *pass, int passlen, unsigned char *salt,
                        int saltlen, int id, int iter, int n,
                        unsigned char *out, const EVP_MD *md_type);
 int PKCS12_key_gen_uni_ex(unsigned char *pass, int passlen, unsigned char *salt,
                           int saltlen, int id, int iter, int n,
                           unsigned char *out, const EVP_MD *md_type,
                           OSSL_LIB_CTX *ctx, const char *propq);
 int PKCS12_key_gen_utf8(const char *pass, int passlen, unsigned char *salt,
                         int saltlen, int id, int iter, int n,
                         unsigned char *out, const EVP_MD *md_type);
 int PKCS12_key_gen_utf8_ex(const char *pass, int passlen, unsigned char *salt,
                            int saltlen, int id, int iter, int n,
                            unsigned char *out, const EVP_MD *md_type,
                            OSSL_LIB_CTX *ctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p>These methods perform a key derivation according to PKCS#12 (RFC7292) with an input password <i>pass</i> of length <i>passlen</i>, a salt <i>salt</i> of length <i>saltlen</i>, an iteration count <i>iter</i> and a digest algorithm <i>md_type</i>. The ID byte <i>id</i> determines how the resulting key is intended to be used:</p>
<ul> <li>If ID=1, then the pseudorandom bits being produced are to be used as key material for performing encryption or decryption.</li> <li>If ID=2, then the pseudorandom bits being produced are to be used as an IV (Initial Value) for encryption or decryption.</li> <li>If ID=3, then the pseudorandom bits being produced are to be used as an integrity key for MACing.</li>
</ul>
<p>The intended format of the supplied password is determined by the method chosen:</p>
<ul> <li><b>PKCS12_key_gen_asc()</b> and <b>PKCS12_key_gen_asc_ex()</b> expect an ASCII-formatted password.</li> <li><b>PKCS12_key_gen_uni()</b> and <b>PKCS12_key_gen_uni_ex()</b> expect a Unicode-formatted password.</li> <li><b>PKCS12_key_gen_utf8()</b> and <b>PKCS12_key_gen_utf8_ex()</b> expect a UTF-8 encoded password.</li>
</ul>
<p><i>pass</i> is the password used in the derivation of length <i>passlen</i>. <i>pass</i> is an optional parameter and can be NULL. If <i>passlen</i> is -1, then the function will calculate the length of <i>pass</i> using <b>strlen()</b>.</p>
<p><i>salt</i> is the salt used in the derivation of length <i>saltlen</i>. If the <i>salt</i> is NULL, then <i>saltlen</i> must be 0. The function will not attempt to calculate the length of the <i>salt</i> because it is not assumed to be NULL terminated.</p>
<p><i>iter</i> is the iteration count and its value should be greater than or equal to 1. RFC 2898 suggests an iteration count of at least 1000. Any <i>iter</i> less than 1 is treated as a single iteration.</p>
<p><i>digest</i> is the message digest function used in the derivation.</p>
<p>The derived key will be written to <i>out</i>. The size of the <i>out</i> buffer is specified via <i>n</i>.</p>
<p>Functions ending in <b>_ex()</b> allow for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p> <h2>NOTES</h2>
<p>A typical application of this function is to derive keying material for an encryption algorithm from a password in the <i>pass</i>, a salt in <i>salt</i>, and an iteration count.</p>
<p>Increasing the <i>iter</i> parameter slows down the algorithm which makes it harder for an attacker to perform a brute force attack using a large number of candidate passwords.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success or 0 on error.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create_ex</b>(3), <b>PKCS12_pbe_crypt_ex</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>PKCS12_key_gen_asc_ex()</b>, <b>PKCS12_key_gen_uni_ex()</b> and <b>PKCS12_key_gen_utf8_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
