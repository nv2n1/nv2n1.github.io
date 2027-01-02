---
title: "kcapi_aead_stream_update(3)"
name: "kcapi_aead_stream_update"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_stream_update/"
description: "kcapi_aead_stream_update – send more data for processing (stream)"
---

<p>kcapi_aead_stream_update – send more data for processing (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_aead_stream_update(struct kcapi_handle * handle, struct iovec * iov, size_t iovlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iov</i></p>
<p>[in] scatter/gather list with data to be processed by the cipher operation.</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter/gather list elements.</p> <h2>DESCRIPTION</h2>
<p>Using this function call, more plaintext for encryption or ciphertext for decryption can be submitted to the kernel.</p>
<p>Note, see the order of input data as outlined in <b>kcapi_aead_stream_init_dec</b>.</p>
<p>This function may cause the caller to sleep if the kernel buffer holding the data is getting full. The process will be woken up once more buffer space becomes available by calling <b>kcapi_aead_stream_op</b>.</p> <h2>NOTE</h2>
<p>The last block of input data MUST be provided with <b>kcapi_aead_stream_update_last</b> as the kernel must be informed about the completion of the input data.</p>
<p>With the separate API calls of <b>kcapi_aead_stream_update</b> and <b>kcapi_aead_stream_op</b> a multi-threaded application can be implemented where one thread sends data to be processed and one thread picks up data processed by the cipher operation.</p> <h2>WARNING</h2>
<p>The memory referenced by <i>iov</i> is not accessed by the kernel during this call. The memory is first accessed when <b>kcapi_cipher_stream_op</b> is called. Thus, you MUST make sure that the referenced memory is still present at the time <b>kcapi_cipher_stream_op</b> is called.</p>
<p><i>return</i> number of bytes sent to the kernel upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
