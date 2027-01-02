---
title: "PX_update_record(3)"
name: "px_update_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_update_record/"
description: "PX_update_record – Updates an exiting record in the Paradox file"
---

<p>PX_update_record – Updates an exiting record in the Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_update_record(pxdoc_t *pxdoc, pxval_t **data, int recpos)</code></pre><h2>DESCRIPTION</h2>
<p>Overwrites a record in the database with the data in the array <b>dataptr</b>. The record must be specified by its record number passed as parameter <b>recpos</b>. The first record has number 0.</p>
<p>The memory for <b>dataptr</b> can be freed after <b>PX_update_record</b> has been called.</p>
<p>Check the documentation of <b>PX_insert_record(3)</b> 		 for more information on how to build up the record data</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_retrieve_record(3), PX_delete_record(3), PX_insert_record(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
