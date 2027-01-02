---
title: "PX_close_blob(3)"
name: "px_close_blob"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_close_blob/"
description: "PX_close_blob – Closes Paradox blob file (deprecated)"
---

<p>PX_close_blob – Closes Paradox blob file (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void PX_close_blob(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Closes a Paradox blob file which was opened with <b>PX_open_file(3)</b> or PX_open_blob_file(3).</p>
<p>This function is deprecated. If <b>PX_set_blob_file(3)</b> is used the blob file will be closed when the Paradox database is close.</p> <h2>SEE ALSO</h2>
<p>PX_open_blob_file(3), PX_open_blob_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
