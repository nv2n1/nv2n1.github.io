---
title: "kcapi_akcipher_stream_op(3)"
name: "kcapi_akcipher_stream_op"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_akcipher_stream_op/"
description: "kcapi_akcipher_stream_op – obtain processed data (stream)"
---

<p>kcapi_akcipher_stream_op – obtain processed data (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_akcipher_stream_op(struct kcapi_handle * handle, struct iovec * iov, size_t iovlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iov</i></p>
<p>[in/out] scatter/gather list pointing to buffers to be filled with the resulting data from a cipher operation.</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter/gather list elements.</p> <h2>DESCRIPTION</h2>
<p>This call can be called interleaved with <b>kcapi_akcipher_stream_update</b> to fetch the processed data.</p>
<p>This function may cause the caller to sleep if the kernel buffer holding the data is empty. The process will be woken up once more data is sent by calling <b>kcapi_cipher_stream_update</b>.</p>
<p>Note, when supplying buffers that are not multiple of block size, the buffers will only be filled up to the maximum number of full block sizes that fit into the buffer.</p>
<p><i>return</i> number of bytes obtained from the kernel upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
