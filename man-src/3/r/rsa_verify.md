---
title: "RSA_verify(3)"
name: "rsa_verify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_verify/"
description: "RSA_sign, RSA_verify – RSA signatures"
---

<p>RSA_sign, RSA_verify – RSA signatures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_sign(int type, const unsigned char *m, unsigned int m_len,
              unsigned char *sigret, unsigned int *siglen, RSA *rsa);
 int RSA_verify(int type, const unsigned char *m, unsigned int m_len,
                unsigned char *sigbuf, unsigned int siglen, RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_sign_init</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_init</b>(3) and <b>EVP_PKEY_verify</b>(3).</p>
<p><b>RSA_sign()</b> signs the message digest <b>m</b> of size <b>m_len</b> using the private key <b>rsa</b> using RSASSA-PKCS1-v1_5 as specified in RFC 3447. It stores the signature in <b>sigret</b> and the signature size in <b>siglen</b>. <b>sigret</b> must point to RSA_size(<b>rsa</b>) bytes of memory. Note that PKCS #1 adds meta-data, placing limits on the size of the key that can be used. See <b>RSA_private_encrypt</b>(3) for lower-level operations.</p>
<p><b>type</b> denotes the message digest algorithm that was used to generate <b>m</b>. If <b>type</b> is <b>NID_md5_sha1</b>, an SSL signature (MD5 and SHA1 message digests with PKCS #1 padding and no algorithm identifier) is created.</p>
<p><b>RSA_verify()</b> verifies that the signature <b>sigbuf</b> of size <b>siglen</b> matches a given message digest <b>m</b> of size <b>m_len</b>. <b>type</b> denotes the message digest algorithm that was used to generate the signature. <b>rsa</b> is the signer's public key.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_sign()</b> returns 1 on success and 0 for failure. <b>RSA_verify()</b> returns 1 on successful verification and 0 for failure.</p>
<p>The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>CONFORMING TO</h2>
<p>SSL, PKCS #1 v2.0</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>RSA_private_encrypt</b>(3), <b>RSA_public_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
