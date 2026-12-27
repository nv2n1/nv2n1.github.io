---
title: "RSA_private_encrypt(3)"
name: "rsa_private_encrypt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_private_encrypt/"
description: "RSA_private_encrypt, RSA_public_decrypt – low-level signature operations"
---

<p>RSA_private_encrypt, RSA_public_decrypt – low-level signature operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_private_encrypt(int flen, unsigned char *from,
                         unsigned char *to, RSA *rsa, int padding);
 int RSA_public_decrypt(int flen, unsigned char *from,
                        unsigned char *to, RSA *rsa, int padding);</code></pre><h2>DESCRIPTION</h2>
<p>Both of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_sign_init_ex</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_recover_init</b>(3), and <b>EVP_PKEY_verify_recover</b>(3).</p>
<p>These functions handle RSA signatures at a low-level.</p>
<p><b>RSA_private_encrypt()</b> signs the <b>flen</b> bytes at <b>from</b> (usually a message digest with an algorithm identifier) using the private key <b>rsa</b> and stores the signature in <b>to</b>. <b>to</b> must point to <b>RSA_size(rsa)</b> bytes of memory.</p>
<p><b>padding</b> denotes one of the following modes:</p>
<dl> 
<dt>RSA_PKCS1_PADDING</dt> 
<dd>PKCS #1 v1.5 padding. This function does not handle the <b>algorithmIdentifier</b> specified in PKCS #1. When generating or verifying PKCS #1 signatures, <b>RSA_sign</b>(3) and <b>RSA_verify</b>(3) should be used.</dd> 
<dt>RSA_NO_PADDING</dt> 
<dd>Raw RSA signature. This mode should <i>only</i> be used to implement cryptographically sound padding modes in the application code. Signing user data directly with RSA is insecure.</dd>
</dl>
<p><b>RSA_public_decrypt()</b> recovers the message digest from the <b>flen</b> bytes long signature at <b>from</b> using the signer's public key <b>rsa</b>. <b>to</b> must point to a memory section large enough to hold the message digest (which is smaller than <b>RSA_size(rsa) -</b> <b>11</b>). <b>padding</b> is the padding mode that was used to sign the data.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_private_encrypt()</b> returns the size of the signature (i.e., RSA_size(rsa)). <b>RSA_public_decrypt()</b> returns the size of the recovered message digest.</p>
<p>On error, -1 is returned; the error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>RSA_sign</b>(3), <b>RSA_verify</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_recover</b>(3)</p> <h2>HISTORY</h2>
<p>Both of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
