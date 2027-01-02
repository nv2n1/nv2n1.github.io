---
title: "kcapi_aead_stream_update_last(3)"
name: "kcapi_aead_stream_update_last"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_stream_update_last/"
description: "kcapi_aead_stream_update_last – send last data for processing (stream)"
---

<p>kcapi_aead_stream_update_last – send last data for processing (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_aead_stream_update_last(struct kcapi_handle * handle, struct iovec * iov, size_t iovlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iov</i></p>
<p>[in] scatter/gather list with data to be processed by the cipher operation.</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter/gather list elements.</p> <h2>DESCRIPTION</h2>
<p>Using this function call, more plaintext for encryption or ciphertext for decryption can be submitted to the kernel.</p>
<p>This call is identical to the <b>kcapi_aead_stream_update</b> call with the exception that it marks the last data buffer before the cipher operation is triggered. Typically, the tag value is provided with this call.</p> <h2>WARNING</h2>
<p>The memory referenced by <i>iov</i> is not accessed by the kernel during this call. The memory is first accessed when <b>kcapi_cipher_stream_op</b> is called. Thus, you MUST make sure that the referenced memory is still present at the time <b>kcapi_cipher_stream_op</b> is called.</p>
<p><i>return</i> number of bytes sent to the kernel upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
