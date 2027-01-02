---
title: "kcapi_pad_iv(3)"
name: "kcapi_pad_iv"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_pad_iv/"
description: "kcapi_pad_iv – realign the IV as necessary for cipher"
---

<p>kcapi_pad_iv – realign the IV as necessary for cipher</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_pad_iv(struct kcapi_handle * handle, const uint8_t * iv, uint32_t ivlen, uint8_t ** newiv, uint32_t * newivlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iv</i></p>
<p>[in] current IV buffer</p>
<p><i>ivlen</i></p>
<p>[in] length of IV buffer</p>
<p><i>newiv</i></p>
<p>[out] buffer of aligned IV</p>
<p><i>newivlen</i></p>
<p>[out] length of newly aligned IV</p> <h2>DESCRIPTION</h2>
<p>The function pads the least significant bits of the provided IV up to the block size of the cipher with zeros. In case the provided IV is longer than the block size, the least significant bits are truncated to the block size.</p>
<p>The function allocates memory for newiv in case the return code indicates success. The consumer must free the memory after use.</p>
<p><i>return</i> 0 for success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
