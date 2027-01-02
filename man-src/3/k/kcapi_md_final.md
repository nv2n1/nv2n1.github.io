---
title: "kcapi_md_final(3)"
name: "kcapi_md_final"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_md_final/"
description: "kcapi_md_final – message digest finalization function (stream)"
---

<p>kcapi_md_final – message digest finalization function (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_md_final(struct kcapi_handle * handle, uint8_t * buffer, size_t len);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>buffer</i></p>
<p>[out] filled with the message digest</p>
<p><i>len</i></p>
<p>[in] buffer length</p> <h2>DESCRIPTION</h2>
<p><i>return</i> size of message digest upon success; -EIO - data cannot be obtained; -ENOMEM - buffer is too small for the complete message digest, the buffer is filled with the truncated message digest</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
