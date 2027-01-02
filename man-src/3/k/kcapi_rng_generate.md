---
title: "kcapi_rng_generate(3)"
name: "kcapi_rng_generate"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_rng_generate/"
description: "kcapi_rng_generate – generate a random number"
---

<p>kcapi_rng_generate – generate a random number</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_rng_generate(struct kcapi_handle * handle, uint8_t * buffer, size_t len);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>buffer</i></p>
<p>[out] filled with the random number</p>
<p><i>len</i></p>
<p>[in] buffer length</p> <h2>DESCRIPTION</h2>
<p><i>return</i> size of random number generated upon success; -EIO - data cannot be obtained</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
