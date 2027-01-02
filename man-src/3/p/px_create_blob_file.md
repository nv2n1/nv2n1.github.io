---
title: "PX_create_blob_file(3)"
name: "px_create_blob_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_create_blob_file/"
description: "PX_create_blob_file – Creates Paradox blob file"
---

<p>PX_create_blob_file – Creates Paradox blob file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_create_blob_file(pxblob_t *pxblob, const char *filename)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new file with name <b>filename</b> containing blobs.</p>
<p>This function is deprecated. Use <b>PX_set_blob_file(3)</b> 			and <b>PX_get_data_blob(3)</b> 			or <b>PX_get_data_graphic(3)</b> instead.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new_blob(3), PX_open_blob_fp(3), PX_open_blob_file(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
