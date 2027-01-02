---
title: "kcapi_md_digestsize(3)"
name: "kcapi_md_digestsize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_md_digestsize/"
description: "kcapi_md_digestsize – return the size of the message digest"
---

<p>kcapi_md_digestsize – return the size of the message digest</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_md_digestsize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p> <h2>DESCRIPTION</h2>
<p>The returned message digest size can be used before the kcapi_md_final function invocation to determine the right memory size to be allocated for this call.</p>
<p><i>return</i> &gt; 0 specifying the block size; 0 on error</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
