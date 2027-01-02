---
title: "kcapi_cipher_stream_op(3)"
name: "kcapi_cipher_stream_op"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_stream_op/"
description: "kcapi_cipher_stream_op – obtain processed data (stream)"
---

<p>kcapi_cipher_stream_op – obtain processed data (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_cipher_stream_op(struct kcapi_handle * handle, struct iovec * iov, size_t iovlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iov</i></p>
<p>[out] scatter/gather list pointing to buffers to be filled with the resulting data from a cipher operation.</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter/gather list elements.</p> <h2>DESCRIPTION</h2>
<p>This call can be called interleaved with <b>kcapi_cipher_stream_update</b> to fetch the processed data.</p>
<p>This function may cause the caller to sleep if the kernel buffer holding the data is empty. The process will be woken up once more data is sent by calling <b>kcapi_cipher_stream_update</b>.</p>
<p>Note, when supplying buffers that are not multiple of block size, the buffers will only be filled up to the maximum number of full block sizes that fit into the buffer.</p>
<p>The kernel supports multithreaded applications where one or more threads send data via the <b>kcapi_cipher_stream_update</b> function and another thread collects the processed data via kcapi_cipher_stream_op. The kernel, however, will return data via <b>kcapi_cipher_stream_op</b> as soon as it has some data available. For example, one thread sends 1000 bytes to be encrypted and another thread already waits for the ciphertext. The kernel may send only, say, 500 bytes back to the waiting process during one <b>kcapi_cipher_stream_op</b> call. In a subsequent calls to <b>kcapi_cipher_stream_op</b> more ciphertext is returned. This implies that when the receiving thread shall collect all data there is, <b>kcapi_cipher_stream_op</b> must be called in a loop until all data is received.</p>
<p><i>return</i> number of bytes obtained from the kernel upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
