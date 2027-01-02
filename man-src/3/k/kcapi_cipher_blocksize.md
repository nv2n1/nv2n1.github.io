---
title: "kcapi_cipher_blocksize(3)"
name: "kcapi_cipher_blocksize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_blocksize/"
description: "kcapi_cipher_blocksize – return size of one block of the cipher"
---

<p>kcapi_cipher_blocksize – return size of one block of the cipher</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_cipher_blocksize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p> <h2>DESCRIPTION</h2>
<p><i>return</i> &gt; 0 specifying the block size; 0 on error</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
