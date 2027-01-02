---
title: "kcapi_aead_decrypt(3)"
name: "kcapi_aead_decrypt"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_decrypt/"
description: "kcapi_aead_decrypt – synchronously decrypt AEAD data (one shot)"
---

<p>kcapi_aead_decrypt – synchronously decrypt AEAD data (one shot)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_aead_decrypt(struct kcapi_handle * handle, const uint8_t * in, size_t inlen, const uint8_t * iv, uint8_t * out, size_t outlen, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>in</i></p>
<p>[in] ciphertext data buffer</p>
<p><i>inlen</i></p>
<p>[in] length of in buffer</p>
<p><i>iv</i></p>
<p>[in] IV to be used for cipher operation</p>
<p><i>out</i></p>
<p>[out] plaintext data buffer</p>
<p><i>outlen</i></p>
<p>[in] length of out buffer</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE use vmsplice access; KCAPI_ACCESS_SENDMSG sendmsg access)</p> <h2>DESCRIPTION</h2>
<p>The AEAD cipher operation requires the furnishing of the associated authentication data. In case such data is not required, it can be set to NULL and length value must be set to zero.</p>
<p>It is perfectly legal to use the same buffer as the plaintext and ciphertext pointers. That would mean that after the encryption operation, the ciphertext is overwritten with the plaintext.</p>
<p>The memory should be aligned at the page boundary using posix_memalign(sysconf(_SC_PAGESIZE)), If it is not aligned at the page boundary, the vmsplice call may not send all data to the kernel.</p>
<p>The IV buffer must be exactly <b>kcapi_cipher_ivsize</b> bytes in size.</p>
<p>To catch authentication errors (i.e. integrity violations) during the decryption operation, the return value of this call should be checked. If this function returns -EBADMSG, an authentication error was detected.</p> <h2>IMPORTANT NOTE</h2>
<p>The kernel will only process sysconf(_SC_PAGESIZE) * ALG_MAX_PAGES at one time. Longer input data cannot be handled by the kernel.</p>
<p><i>return</i> number of bytes decrypted upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
