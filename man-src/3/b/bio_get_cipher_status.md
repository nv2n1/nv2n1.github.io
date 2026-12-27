---
title: "BIO_get_cipher_status(3)"
name: "bio_get_cipher_status"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_get_cipher_status/"
description: "BIO_f_cipher, BIO_set_cipher, BIO_get_cipher_status, BIO_get_cipher_ctx – cipher BIO filter"
---

<p>BIO_f_cipher, BIO_set_cipher, BIO_get_cipher_status, BIO_get_cipher_ctx – cipher BIO filter</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 #include &lt;openssl/evp.h&gt;
 const BIO_METHOD *BIO_f_cipher(void);
 int BIO_set_cipher(BIO *b, const EVP_CIPHER *cipher,
                    const unsigned char *key, const unsigned char *iv, int enc);
 int BIO_get_cipher_status(BIO *b);
 int BIO_get_cipher_ctx(BIO *b, EVP_CIPHER_CTX **pctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_cipher()</b> returns the cipher BIO method. This is a filter BIO that encrypts any data written through it, and decrypts any data read from it. It is a BIO wrapper for the cipher routines <b>EVP_CipherInit()</b>, <b>EVP_CipherUpdate()</b> and <b>EVP_CipherFinal()</b>.</p>
<p>Cipher BIOs do not support <b>BIO_gets()</b> or <b>BIO_puts()</b>.</p>
<p><b>BIO_flush()</b> on an encryption BIO that is being written through is used to signal that no more data is to be encrypted: this is used to flush and possibly pad the final block through the BIO.</p>
<p><b>BIO_set_cipher()</b> sets the cipher of BIO <b>b</b> to <b>cipher</b> using key <b>key</b> and IV <b>iv</b>. <b>enc</b> should be set to 1 for encryption and zero for decryption.</p>
<p>When reading from an encryption BIO the final block is automatically decrypted and checked when EOF is detected. <b>BIO_get_cipher_status()</b> is a <b>BIO_ctrl()</b> macro which can be called to determine whether the decryption operation was successful.</p>
<p><b>BIO_get_cipher_ctx()</b> is a <b>BIO_ctrl()</b> macro which retrieves the internal BIO cipher context. The retrieved context can be used in conjunction with the standard cipher routines to set it up. This is useful when <b>BIO_set_cipher()</b> is not flexible enough for the applications needs.</p> <h2>NOTES</h2>
<p>When encrypting <b>BIO_flush()</b> <b>must</b> be called to flush the final block through the BIO. If it is not then the final block will fail a subsequent decrypt.</p>
<p>When decrypting an error on the final block is signaled by a zero return value from the read operation. A successful decrypt followed by EOF will also return zero for the final read. <b>BIO_get_cipher_status()</b> should be called to determine if the decrypt was successful.</p>
<p>As always, if <b>BIO_gets()</b> or <b>BIO_puts()</b> support is needed then it can be achieved by preceding the cipher BIO with a buffering BIO.</p>
<p><b>BIO_f_cipher()</b> uses a fixed size buffer when calling <b>EVP_CipherUpdate()</b>, which is a potential point of failure for ciphers that do not support streaming (such as AES-WRAP).</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_cipher()</b> returns the cipher BIO method.</p>
<p><b>BIO_set_cipher()</b> returns 1 for success and 0 for failure.</p>
<p><b>BIO_get_cipher_status()</b> returns 1 for a successful decrypt and &lt;=0 for failure.</p>
<p><b>BIO_get_cipher_ctx()</b> returns 1 for success and &lt;=0 for failure.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
