---
title: "zip_unchange_all(3)"
name: "zip_unchange_all"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_unchange_all/"
description: "zip_unchange_all – undo all changes in a zip archive"
---

<p><code>zip_unchange_all</code> – undo all changes in a zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_unchange_all(zip_t *archive);</code></pre><h2>DESCRIPTION</h2>
<p>All changes to files and global information in <var>archive</var> are reverted.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_unchange(3), zip_unchange_archive(3)</p> <h2>HISTORY</h2>
<p><code>zip_unchange_all</code>() was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
