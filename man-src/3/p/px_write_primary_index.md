---
title: "PX_write_primary_index(3)"
name: "px_write_primary_index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_write_primary_index/"
description: "PX_write_primary_index – Write primary index into a file"
---

<p>PX_write_primary_index – Write primary index into a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_write_primary_index(pxdoc_t *pxdoc, pxdoc_t *pindexdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Writes the primary index for the database passed in <b>pxdoc</b>. The primary index file must be created before as any Paradox file with PX_create_fp(3) or PX_create_file(3).</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>BUGS</h2>
<p>This function will only create primary index files with not more than two levels. In general this will be sufficient to handle many thousand records.</p> <h2>SEE ALSO</h2>
<p>PX_create_fp(3), PX_create_file(3), PX_read_primary_file(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
