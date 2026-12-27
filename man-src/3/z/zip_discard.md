---
title: "zip_discard(3)"
name: "zip_discard"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_discard/"
description: "zip_discard – close zip archive and discard changes"
---

<p><code>zip_discard</code> – close zip archive and discard changes</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_discard(zip_t *archive);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_discard</code>() function closes <var>archive</var> and frees the memory allocated for it. Any changes to the archive are not written to disk and discarded.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3)</p> <h2>HISTORY</h2>
<p><code>zip_discard</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
