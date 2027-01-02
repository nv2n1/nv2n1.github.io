---
title: "kcapi_aead_settaglen(3)"
name: "kcapi_aead_settaglen"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_settaglen/"
description: "kcapi_aead_settaglen – set authentication tag size"
---

<p>kcapi_aead_settaglen – set authentication tag size</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_aead_settaglen(struct kcapi_handle * handle, uint32_t taglen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>taglen</i></p>
<p>[in] length of authentication tag</p> <h2>DESCRIPTION</h2>
<p>Set the authentication tag size needed for encryption operation. The tag is created during encryption operation with the size provided with this call.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
