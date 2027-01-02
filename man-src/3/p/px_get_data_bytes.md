---
title: "PX_get_data_bytes(3)"
name: "px_get_data_bytes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_data_bytes/"
description: "PX_get_data_bytes – Get value from bytes data field"
---

<p>PX_get_data_bytes – Get value from bytes data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_data_bytes(pxdoc_t *pxdoc, char *data, int len, char **value)</code></pre><h2>DESCRIPTION</h2>
<p>Reads a data field consisting of an array of bytes into a chunk of memory and returns the pointer to it in <b>value</b>. The memory is allocated by this function and must be freed by the calling application. You should use this function instead of accessing the data directly.</p>
<p><b>data</b> points to the start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record.</p>

<p><b>Note:</b></p><p>This function is deprecated and obsolete if <b>PX_retrieve_record(3)</b> is used.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if the value is NULL, -1 in case of an error and 1 otherwise.</p> <h2>SEE ALSO</h2>
<p>PX_get_data_short(3), PX_get_data_long(3), PX_get_data_double(3), PX_get_data_alpha(3), PX_get_data_byte(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
