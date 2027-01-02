---
title: "PX_create_fp(3)"
name: "px_create_fp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_create_fp/"
description: "PX_create_fp – create a new Paradox file"
---

<p>PX_create_fp – create a new Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_create_fp(pxdoc_t *pxdoc, pxfield_t *fields, int numfields, FILE *fp, int type)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new Paradox document in an already open file with the given field specification. <b>pxdoc</b> must be created before with <b>PX_new(3)</b> or <b>PX_new2(3)</b>. The file must be opened in read/write mode (w+) with <b><a href="/docs/linux/man/3-fopen/">fopen</a>(3)</b>. <b>fields</b> is an array of <b>numfields</b> field specifications to set the schema of the database. The memory for the field specifications and field names must be allocated by the caller and may not be freed, since the memory is freed when the document is deleted. Make sure to use the same memory allocation function as passed to <b>PX_new(3)</b>. The memory for the field names is usually allocated with <b>PX_strdup(3)</b>. The field name can be left empty if a primary index file is to be created. The type of the file can be set in the last parameter. Currently only database (pxfFileTypIndexDB, pxfFileTypNonIndexDB) and primary index (pxfFileTypPrimIndex) files are supported.</p>
<p>After creating the paradox database you may want to call <b>PX_set_tablename(3)</b> in order to set the table name as it is stored in the header of the database.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3), PX_new(3), PX_create_file(3), PX_set_tablename(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
