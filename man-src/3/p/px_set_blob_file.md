---
title: "PX_set_blob_file(3)"
name: "px_set_blob_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_set_blob_file/"
description: "PX_set_blob_file – Associate blob file with database"
---

<p>PX_set_blob_file – Associate blob file with database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_set_blob_file(pxdoc_t *pxdoc, const char *filename)</code></pre><h2>DESCRIPTION</h2>
<p>Opens or creates the given blob file and associates it with the Paradox database. This function must be called before accessing records whose blob data is stored in a .MB file. It must also be called after opening or creating the paradox database. If the blob data is contained in the record itself or can be stored in the record, this function may not be called.</p>

<p>This function must be called after opening or creating the database file, because it uses the same file open mode. If you call it before <b>PX_open_file(3)</b> or <b>PX_create_file(3)</b> 			it will quit with an error.</p> <h2>RETURN VALUE</h2>
<p>Returns a value &lt; 0 in case of an error, otherwise 0.</p> <h2>SEE ALSO</h2>
<p><b>PX_open_file(3)</b>, <b>PX_create_file(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
