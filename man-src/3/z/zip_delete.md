---
title: "zip_delete(3)"
name: "zip_delete"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_delete/"
description: "zip_delete – delete file from zip archive"
---

<p><code>zip_delete</code> – delete file from zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_delete(zip_t *archive, zip_uint64_t index);</code></pre><h2>DESCRIPTION</h2>
<p>The file at position <var>index</var> in the zip archive <var>archive</var> is marked as deleted.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_delete</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_unchange(3)</p> <h2>HISTORY</h2>
<p><code>zip_delete</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
