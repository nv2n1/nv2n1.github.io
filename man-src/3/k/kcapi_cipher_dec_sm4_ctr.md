---
title: "kcapi_cipher_dec_sm4_ctr(3)"
name: "kcapi_cipher_dec_sm4_ctr"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_dec_sm4_ctr/"
description: "kcapi_cipher_dec_sm4_ctr – Convenience function for SM4 CTR decryption"
---

<p>kcapi_cipher_dec_sm4_ctr – Convenience function for SM4 CTR decryption</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_cipher_dec_sm4_ctr(const uint8_t * key, uint32_t keylen, const uint8_t * in, size_t inlen, const uint8_t * ctr, uint8_t * out, size_t outlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>key</i></p>
<p>[in] key buffer</p>
<p><i>keylen</i></p>
<p>[in] length of key buffer</p>
<p><i>in</i></p>
<p>[in] ciphertext data buffer</p>
<p><i>inlen</i></p>
<p>[in] length of in buffer</p>
<p><i>ctr</i></p>
<p>[in] start counter value to be used for cipher operation</p>
<p><i>out</i></p>
<p>[out] plaintext data buffer</p>
<p><i>outlen</i></p>
<p>[in] length of out buffer</p> <h2>DESCRIPTION</h2>
<p>The convenience function performs an SM4 counter mode encryption operation using the provided key, the given input buffer and the given IV. The output is stored in the out buffer.</p>
<p>The input buffer can be of arbitrary length.</p>
<p>The output buffer must be at least as large as the input buffer.</p>
<p>The start counter can contain all zeros (not a NULL buffer!) and must be exactly 16 bytes in size.</p>
<p>The SM4 key is fixed 16 bytes long.</p>
<p><i>return</i> number of bytes generated upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
