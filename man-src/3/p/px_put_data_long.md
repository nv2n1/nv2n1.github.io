---
title: "PX_put_data_long(3)"
name: "px_put_data_long"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_put_data_long/"
description: "PX_put_data_long – Put value into a long data field"
---

<p>PX_put_data_long – Put value into a long data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void PX_put_data_long(pxdoc_t *pxdoc, char *data, int len, int value)</code></pre><h2>DESCRIPTION</h2>
<p>Converts an integer into a value for a data field as it stored in the database file. You should use this function instead of accessing the record data directly.</p>
<p><b>data</b> points to start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record.</p> <h2>SEE ALSO</h2>
<p>PX_put_data_short(3), PX_put_data_double(3), PX_put_data_alpha(3), PX_put_data_byte(3), PX_put_data_bytes(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
