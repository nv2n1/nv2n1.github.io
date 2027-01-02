---
title: "kcapi_cipher_encrypt_aio(3)"
name: "kcapi_cipher_encrypt_aio"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_encrypt_aio/"
description: "kcapi_cipher_encrypt_aio – encrypt data (asynchronous one shot)"
---

<p>kcapi_cipher_encrypt_aio – encrypt data (asynchronous one shot)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_cipher_encrypt_aio(struct kcapi_handle * handle, struct iovec * iniov, struct iovec * outiov, size_t iovlen, const uint8_t * iv, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iniov</i></p>
<p>[in] head of scatter-gather list array holding the plaintext</p>
<p><i>outiov</i></p>
<p>[out] head of scatter-gather list of the destination buffers filled with ciphertext</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter-gather list entries</p>
<p><i>iv</i></p>
<p>[in] IV to be used for cipher operation</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p>The individual scatter-gather list entries are processed with separate invocations of the the given cipher.</p>
<p>The memory should be aligned at the page boundary using posix_memalign(sysconf(_SC_PAGESIZE)), If it is not aligned at the page boundary, the vmsplice call may not send all data to the kernel.</p>
<p>The IV buffer must be exactly <b>kcapi_cipher_ivsize</b> bytes in size.</p>
<p><i>return</i> number of bytes encrypted upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
