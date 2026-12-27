---
title: "RC4_set_key(3)"
name: "rc4_set_key"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rc4_set_key/"
description: "RC4_set_key, RC4 – RC4 encryption"
---

<p>RC4_set_key, RC4 – RC4 encryption</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rc4.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void RC4_set_key(RC4_KEY *key, int len, const unsigned char *data);
 void RC4(RC4_KEY *key, unsigned long len, const unsigned char *indata,
          unsigned char *outdata);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_EncryptInit_ex</b>(3), <b>EVP_EncryptUpdate</b>(3) and <b>EVP_EncryptFinal_ex</b>(3) or the equivalently named decrypt functions.</p>
<p>This library implements the Alleged RC4 cipher, which is described for example in <i>Applied Cryptography</i>. It is believed to be compatible with RC4[TM], a proprietary cipher of RSA Security Inc.</p>
<p>RC4 is a stream cipher with variable key length. Typically, 128 bit (16 byte) keys are used for strong encryption, but shorter insecure key sizes have been widely used due to export restrictions.</p>
<p>RC4 consists of a key setup phase and the actual encryption or decryption phase.</p>
<p><b>RC4_set_key()</b> sets up the <b>RC4_KEY</b> <b>key</b> using the <b>len</b> bytes long key at <b>data</b>.</p>
<p><b>RC4()</b> encrypts or decrypts the <b>len</b> bytes of data at <b>indata</b> using <b>key</b> and places the result at <b>outdata</b>. Repeated <b>RC4()</b> calls with the same <b>key</b> yield a continuous key stream.</p>
<p>Since RC4 is a stream cipher (the input is XORed with a pseudo-random key stream to produce the output), decryption uses the same function calls as encryption.</p> <h2>RETURN VALUES</h2>
<p><b>RC4_set_key()</b> and <b>RC4()</b> do not return values.</p> <h2>NOTE</h2>
<p>Applications should use the higher level functions <b>EVP_EncryptInit</b>(3) etc. instead of calling these functions directly.</p>
<p>It is difficult to securely use stream ciphers. For example, do not perform multiple encryptions using the same key stream.</p> <h2>SEE ALSO</h2>
<p><b>EVP_EncryptInit</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
