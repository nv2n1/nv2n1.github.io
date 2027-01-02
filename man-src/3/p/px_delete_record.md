---
title: "PX_delete_record(3)"
name: "px_delete_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_delete_record/"
description: "PX_delete_record – Removes a record from a Paradox file"
---

<p>PX_delete_record – Removes a record from a Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_delete_record(pxdoc_t *pxdoc, int recpos)</code></pre><h2>DESCRIPTION</h2>
<p>Removes the record with number <b>recpos</b> from the Paradox file. The first record has number 0. The data of the record will be wiped out, making it impossible to reconstruct it later. The data block where the record was stored is reconstruct to make sure all records are at the beginning of the data block followed by the free space.</p>
<p>Calls of <b>PX_insert_record(3)</b> will use the first datablock with free space and add the new record after the records in the data block.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_retrieve_record(3), PX_insert_record(3), PX_update_record(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
