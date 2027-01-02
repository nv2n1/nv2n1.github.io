---
title: "PX_add_primary_index(3)"
name: "px_add_primary_index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_add_primary_index/"
description: "PX_add_primary_index – Assigns primary index to database file"
---

<p>PX_add_primary_index – Assigns primary index to database file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_add_primary_index(pxdoc_t *pxdoc, pxdoc_t *pindexdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Assigns an primary index to a database file. The primary index must be loaded before as any Paradox file with PX_open_fp(3) or PX_open_file(3). <b>pxdoc</b> must be a Paradox database file. In order to be able to use the index you will have to call PX_read_primary_index(3) before accessing any record data.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_open_fp(3), PX_open_file(3), PX_read_primary_index(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
