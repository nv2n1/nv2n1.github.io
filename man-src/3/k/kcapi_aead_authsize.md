---
title: "kcapi_aead_authsize(3)"
name: "kcapi_aead_authsize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_authsize/"
description: "kcapi_aead_authsize – return the maximum size of the tag"
---

<p>kcapi_aead_authsize – return the maximum size of the tag</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_aead_authsize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p> <h2>DESCRIPTION</h2>
<p>The returned maximum is the largest size of the authenticaation tag that can be produced by the AEAD cipher. Smaller tag sizes may be chosen depending on the AEAD cipher type.</p>
<p><i>return</i> &gt; 0 specifying the block size; 0 on error</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
