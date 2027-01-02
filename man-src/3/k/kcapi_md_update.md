---
title: "kcapi_md_update(3)"
name: "kcapi_md_update"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_md_update/"
description: "kcapi_md_update – message digest update function (stream)"
---

<p>kcapi_md_update – message digest update function (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_md_update(struct kcapi_handle * handle, const uint8_t * buffer, size_t len);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>buffer</i></p>
<p>[in] holding the data to add to the message digest</p>
<p><i>len</i></p>
<p>[in] buffer length</p> <h2>DESCRIPTION</h2>
<p>The input buffer can be at most INT_MAX in size.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
