---
title: "PX_put_data_bytes(3)"
name: "px_put_data_bytes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_put_data_bytes/"
description: "PX_put_data_bytes – Put value into a bytes data field"
---

<p>PX_put_data_bytes – Put value into a bytes data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void PX_put_data_bytes(pxdoc_t *pxdoc, char *data, int len, char *value)</code></pre><h2>DESCRIPTION</h2>
<p>Simply copies a sequence of bytes into a data field as it stored in the database file. You should use this function instead of accessing the record data directly.</p>
<p><b>data</b> points to start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record.</p>
<p>This function is similar to PX_put_data_alpha(3) without recoding. It is mostly used to store field data of Type pxfBytes.</p> <h2>SEE ALSO</h2>
<p>PX_put_data_byte(3), PX_put_data_short(3), PX_put_data_long(3), PX_put_data_double(3), PX_put_data_alpha(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
