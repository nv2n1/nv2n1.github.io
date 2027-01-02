---
title: "kcapi_aead_decrypt_aio(3)"
name: "kcapi_aead_decrypt_aio"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_decrypt_aio/"
description: "kcapi_aead_decrypt_aio – asynchronously decrypt AEAD data (one shot)"
---

<p>kcapi_aead_decrypt_aio – asynchronously decrypt AEAD data (one shot)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_aead_decrypt_aio(struct kcapi_handle * handle, struct iovec * iniov, struct iovec * outiov, size_t iovlen, const uint8_t * iv, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iniov</i></p>
<p>[in] array of scatter-gather list with input buffers</p>
<p><i>outiov</i></p>
<p>[out] array of scatter-gather list with output buffers</p>
<p><i>iovlen</i></p>
<p>[in] number of IOVECs in array</p>
<p><i>iv</i></p>
<p>[in] IV to be used for cipher operation</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p>The AEAD cipher operation requires the furnishing of the associated authentication data. In case such data is not required, it can be set to NULL and length value must be set to zero.</p>
<p>Each IOVEC is processed with its individual AEAD cipher operation. The memory holding the input data will receive the processed data.</p>
<p>The memory should be aligned at the page boundary using posix_memalign(sysconf(_SC_PAGESIZE)), If it is not aligned at the page boundary, the vmsplice call may not send all data to the kernel.</p>
<p>The IV buffer must be exactly <b>kcapi_cipher_ivsize</b> bytes in size.</p>
<p>To catch authentication errors (i.e. integrity violations) during the decryption operation, the return value of this call should be checked. If this function returns -EBADMSG, an authentication error was detected.</p> <h2>IMPORTANT NOTE</h2>
<p>The kernel will only process sysconf(_SC_PAGESIZE) * ALG_MAX_PAGES at one time. Longer input data cannot be handled by the kernel.</p>
<p><i>return</i> number of bytes encrypted upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
