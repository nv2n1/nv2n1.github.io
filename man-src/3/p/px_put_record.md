---
title: "PX_put_record(3)"
name: "px_put_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_put_record/"
description: "PX_put_record – Stores record in Paradox file"
---

<p>PX_put_record – Stores record in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_put_record(pxdoc_t *pxdoc, char *data)</code></pre><h2>DESCRIPTION</h2>
<p>Stores a record in the buffer <b>data</b> into a Paradox file. <b>data</b> must be constructed with PX_put_data_xxx(3) functions before. It is of the same structure as the record returned by PX_get_record(3) and PX_get_record2(3).</p>
<p>The new record will be stored after the last one added.</p> <h2>RETURN VALUE</h2>
<p>Returns the record position on success and -1 on failure. The first position has number 0.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_record(3)</b>, <b>PX_get_record2(3)</b>, <b>PX_put_recordn(3)</b>, <b>PX_put_data_byte(3)</b>, <b>PX_put_data_short(3)</b>, <b>PX_put_data_long(3)</b>, <b>PX_put_data_double(3)</b>, <b>PX_put_data_alpha(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
