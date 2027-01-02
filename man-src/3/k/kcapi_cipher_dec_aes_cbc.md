---
title: "kcapi_cipher_dec_aes_cbc(3)"
name: "kcapi_cipher_dec_aes_cbc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_dec_aes_cbc/"
description: "kcapi_cipher_dec_aes_cbc – Convenience function for AES CBC decryption"
---

<p>kcapi_cipher_dec_aes_cbc – Convenience function for AES CBC decryption</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_cipher_dec_aes_cbc(const uint8_t * key, uint32_t keylen, const uint8_t * in, size_t inlen, const uint8_t * iv, uint8_t * out, size_t outlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>key</i></p>
<p>[in] key buffer</p>
<p><i>keylen</i></p>
<p>[in] length of key buffer</p>
<p><i>in</i></p>
<p>[in] ciphertext data buffer</p>
<p><i>inlen</i></p>
<p>[in] length of in buffer</p>
<p><i>iv</i></p>
<p>[in] IV to be used for cipher operation</p>
<p><i>out</i></p>
<p>[out] plaintext data buffer</p>
<p><i>outlen</i></p>
<p>[in] length of out buffer</p> <h2>DESCRIPTION</h2>
<p>The convenience function performs an AES CBC decryption operation using the provided key, the given input buffer and the given IV. The output is stored in the out buffer.</p>
<p>Note, AES CBC requires an input data that is a multiple of 16 bytes. If you have data that is not guaranteed to be multiples of 16 bytes, either add zero bytes at the end of the buffer to pad it up to a multiple of 16 bytes. Otherwise, the CTR mode encryption operation may be usable.</p>
<p>The output buffer must be at least as large as the input buffer.</p>
<p>The IV must be exactly 16 bytes in size.</p>
<p>The AES type (AES-128, AES-192 or AES-256) is determined by the size of the given key. If the key is 16 bytes long, AES-128 is used. A 24 byte key implies AES-192 and a 32 byte key implies AES-256.</p>
<p><i>return</i> number of bytes generated upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
