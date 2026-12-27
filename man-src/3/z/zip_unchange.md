---
title: "zip_unchange(3)"
name: "zip_unchange"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_unchange/"
description: "zip_unchange – undo changes to file in zip archive"
---

<p><code>zip_unchange</code> – undo changes to file in zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_unchange(zip_t *archive, zip_uint64_t index);</code></pre><h2>DESCRIPTION</h2>
<p>Changes to the file at position <var>index</var> are reverted.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_unchange</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>Unchanging the name would result in a duplicate name in the archive.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>zip</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_unchange_all(3), zip_unchange_archive(3)</p> <h2>HISTORY</h2>
<p><code>zip_unchange</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
