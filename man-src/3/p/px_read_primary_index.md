---
title: "PX_read_primary_index(3)"
name: "px_read_primary_index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_read_primary_index/"
description: "PX_read_primary_index – Reads the primary index into an internal buffer"
---

<p>PX_read_primary_index – Reads the primary index into an internal buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_read_primary_index(pxdoc_t *pindexdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Reads the complete primary index into an internal buffer. After calling this function successfully you usually add the index to a database file by calling PX_add_primary_index(3). Once the index is read and associated with a database file, it will be used when record data is accessed.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_add_primary_index(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
