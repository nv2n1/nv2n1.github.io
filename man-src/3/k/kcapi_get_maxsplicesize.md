---
title: "kcapi_get_maxsplicesize(3)"
name: "kcapi_get_maxsplicesize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_get_maxsplicesize/"
description: "kcapi_get_maxsplicesize – Get maximum buffer size for splice"
---

<p>kcapi_get_maxsplicesize – Get maximum buffer size for splice</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_get_maxsplicesize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle allocated by caller.</p> <h2>DESCRIPTION</h2>
<p>The call returns the maximum number of bytes that can be handled with splice.</p>
<p><i>return</i> Maximum buffer size in bytes</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
