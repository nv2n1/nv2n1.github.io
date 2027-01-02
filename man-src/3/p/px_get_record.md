---
title: "PX_get_record(3)"
name: "px_get_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_record/"
description: "PX_get_record – Returns record in Paradox file"
---

<p>PX_get_record – Returns record in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_record(pxdoc_t *pxdoc, int recno, char *data)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the record with the given number in a Paradox file. The first record has number 0, the last one has number_of_records-1.</p>
<p>If you accessing several records, do it in ascending order, because this is the most efficient way.</p>

<p><b>Note:</b></p><p>This function is deprecated. Use <b>PX_retrieve_record(3)</b> instead</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_field(3)</b>, <b>PX_get_record2(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
