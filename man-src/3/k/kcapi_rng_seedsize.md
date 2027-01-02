---
title: "kcapi_rng_seedsize(3)"
name: "kcapi_rng_seedsize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_rng_seedsize/"
description: "kcapi_rng_seedsize – return required seed size of DRNG"
---

<p>kcapi_rng_seedsize – return required seed size of DRNG</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_rng_seedsize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p> <h2>DESCRIPTION</h2>
<p><i>return</i> &gt; 0 specifying the block size; 0 on error</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
