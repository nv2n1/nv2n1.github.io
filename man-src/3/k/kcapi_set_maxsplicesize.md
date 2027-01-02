---
title: "kcapi_set_maxsplicesize(3)"
name: "kcapi_set_maxsplicesize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_set_maxsplicesize/"
description: "kcapi_set_maxsplicesize – Set maximum buffer size for splice"
---

<p>kcapi_set_maxsplicesize – Set maximum buffer size for splice</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_set_maxsplicesize(struct kcapi_handle * handle, unsigned int size);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle allocated by caller.</p>
<p><i>size</i></p>
<p>[in] New maximum buffer size in bytes</p> <h2>DESCRIPTION</h2>
<p>When using vmsplice/splice to avoid copying of data into the kernel, the kernel enforces a maximum number of bytes which can be spliced. If larger data is to be processed, sendmsg will be used.</p>
<p>Using this call, the buffer size can be increased.</p> <h2>NOTE</h2>
<p>Splice uses a pipe pair. Therefore, the maximum number of bytes that can be stored with the pipe governs the maximum data size to be spliced. Increasing the pipe buffer size is only allowed up to the maximum specified with /proc/sys/fs/pipe-max-size.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
