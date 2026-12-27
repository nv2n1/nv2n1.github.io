---
title: "RSA_private_decrypt(3)"
name: "rsa_private_decrypt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_private_decrypt/"
description: "RSA_public_encrypt, RSA_private_decrypt – RSA public key cryptography"
---

<p>RSA_public_encrypt, RSA_private_decrypt – RSA public key cryptography</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_public_encrypt(int flen, const unsigned char *from,
                        unsigned char *to, RSA *rsa, int padding);
 int RSA_private_decrypt(int flen, const unsigned char *from,
                         unsigned char *to, RSA *rsa, int padding);</code></pre><h2>DESCRIPTION</h2>
<p>Both of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_encrypt_init_ex</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt_init_ex</b>(3) and <b>EVP_PKEY_decrypt</b>(3).</p>
<p><b>RSA_public_encrypt()</b> encrypts the <b>flen</b> bytes at <b>from</b> (usually a session key) using the public key <b>rsa</b> and stores the ciphertext in <b>to</b>. <b>to</b> must point to RSA_size(<b>rsa</b>) bytes of memory.</p>
<p><b>padding</b> denotes one of the following modes:</p>
<dl> 
<dt>RSA_PKCS1_PADDING</dt> 
<dd>PKCS #1 v1.5 padding. This currently is the most widely used mode. However, it is highly recommended to use RSA_PKCS1_OAEP_PADDING in new applications. SEE WARNING BELOW.</dd> 
<dt>RSA_PKCS1_OAEP_PADDING</dt> 
<dd>EME-OAEP as defined in PKCS #1 v2.0 with SHA-1, MGF1 and an empty encoding parameter. This mode is recommended for all new applications.</dd> 
<dt>RSA_NO_PADDING</dt> 
<dd>Raw RSA encryption. This mode should <i>only</i> be used to implement cryptographically sound padding modes in the application code. Encrypting user data directly with RSA is insecure.</dd>
</dl>
<p>When encrypting <b>flen</b> must not be more than RSA_size(<b>rsa</b>) - 11 for the PKCS #1 v1.5 based padding modes, not more than RSA_size(<b>rsa</b>) - 42 for RSA_PKCS1_OAEP_PADDING and exactly RSA_size(<b>rsa</b>) for RSA_NO_PADDING. When a padding mode other than RSA_NO_PADDING is in use, then <b>RSA_public_encrypt()</b> will include some random bytes into the ciphertext and therefore the ciphertext will be different each time, even if the plaintext and the public key are exactly identical. The returned ciphertext in <b>to</b> will always be zero padded to exactly RSA_size(<b>rsa</b>) bytes. <b>to</b> and <b>from</b> may overlap.</p>
<p><b>RSA_private_decrypt()</b> decrypts the <b>flen</b> bytes at <b>from</b> using the private key <b>rsa</b> and stores the plaintext in <b>to</b>. <b>flen</b> should be equal to RSA_size(<b>rsa</b>) but may be smaller, when leading zero bytes are in the ciphertext. Those are not important and may be removed, but <b>RSA_public_encrypt()</b> does not do that. <b>to</b> must point to a memory section large enough to hold the maximal possible decrypted data (which is equal to RSA_size(<b>rsa</b>) for RSA_NO_PADDING, RSA_size(<b>rsa</b>) - 11 for the PKCS #1 v1.5 based padding modes and RSA_size(<b>rsa</b>) - 42 for RSA_PKCS1_OAEP_PADDING). <b>padding</b> is the padding mode that was used to encrypt the data. <b>to</b> and <b>from</b> may overlap.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_public_encrypt()</b> returns the size of the encrypted data (i.e., RSA_size(<b>rsa</b>)). <b>RSA_private_decrypt()</b> returns the size of the recovered plaintext. A return value of 0 is not an error and means only that the plaintext was empty.</p>
<p>On error, -1 is returned; the error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>WARNINGS</h2>
<p>Decryption failures in the RSA_PKCS1_PADDING mode leak information which can potentially be used to mount a Bleichenbacher padding oracle attack. This is an inherent weakness in the PKCS #1 v1.5 padding design. Prefer RSA_PKCS1_OAEP_PADDING.</p>
<p>In OpenSSL before version 3.2.0, both the return value and the length of returned value could be used to mount the Bleichenbacher attack. Since version 3.2.0, the default provider in OpenSSL does not return an error when padding checks fail. Instead it generates a random message based on used private key and provided ciphertext so that application code doesn't have to implement a side-channel secure error handling. Applications that want to be secure against side-channel attacks with providers that don't implement implicit rejection, still need to handle the returned values using side-channel free code. Side-channel free handling of the error stack can be performed using either a pair of unconditional <b>ERR_set_mark</b>(3) and <b>ERR_pop_to_mark</b>(3) calls or by using the <b>ERR_clear_error</b>(3) call.</p> <h2>CONFORMING TO</h2>
<p>SSL, PKCS #1 v2.0</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RSA_size</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_encrypt</b>(3)</p> <h2>HISTORY</h2>
<p>Both of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
