---
title: "kcapi_akcipher_verify(3)"
name: "kcapi_akcipher_verify"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_akcipher_verify/"
description: "kcapi_akcipher_verify – signature verification"
---

<p>kcapi_akcipher_verify – signature verification</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_akcipher_verify(struct kcapi_handle * handle, const uint8_t * in, size_t inlen, uint8_t * out, size_t outlen, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>in</i></p>
<p>[in] message data buffer</p>
<p><i>inlen</i></p>
<p>[in] length of in buffer</p>
<p><i>out</i></p>
<p>[out] signature data buffer</p>
<p><i>outlen</i></p>
<p>[in] length of out buffer</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p>It is perfectly legal to use the same buffer as the message and signature pointers. That would mean that after the signature generation operation, the message is overwritten with the signature.</p>
<p>The memory should be aligned at the page boundary using posix_memalign(sysconf(_SC_PAGESIZE)), If it is not aligned at the page boundary, the vmsplice call may not send all data to the kernel.</p>
<p>If the output size is insufficiently large, -EINVAL is returned. The output buffer must be at least as large as the modululs of the uses key.</p>
<p>To catch signature verification errors, the return value of this call should be checked. If this function returns -EBADMSG, the verification of the signature failed.</p>
<p><i>return</i> number of bytes returned by the signature ver operation upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
