---
title: "PX_open_blob_fp(3)"
name: "px_open_blob_fp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_open_blob_fp/"
description: "PX_open_blob_fp – Opens Paradox blob file (deprecated)"
---

<p>PX_open_blob_fp – Opens Paradox blob file (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_open_blob_fp(pxblob_t *pxblob, FILE *fp)</code></pre><h2>DESCRIPTION</h2>
<p>Opens a file containing blobs with was previously opened with fopen().</p>
<p>This function is deprecated. Use <b>PX_set_blob_file()</b> 			and <b>PX_get_data_blob()</b> 			or <b>PX_get_data_graphic</b> instead.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_open_blob_file(3), PX_new_blob(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
