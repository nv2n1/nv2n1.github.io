---
title: "PX_get_data_alpha(3)"
name: "px_get_data_alpha"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_data_alpha/"
description: "PX_get_data_alpha – Get alpha data field"
---

<p>PX_get_data_alpha – Get alpha data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_data_alpha(pxdoc_t *pxdoc, char *data, int len, char **value)</code></pre><h2>DESCRIPTION</h2>
<p>Converts a data field as it is stored in the database file into a string for the given encoding. You must set the target encoding before in order to recode the string. If you do not set the encoding the data will be returned as is. You should use this function instead of accessing the data directly.</p>
<p><b>data</b> points to the start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record.</p>
<p>The function allocates memory for the string returned in <b>*value</b>. This memory has to be freed by the application.</p>

<p><b>Note:</b></p><p>This function is deprecated and obsolete if <b>PX_retrieve_record(3)</b> is used.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if the field data starts with a null byte, -1 in case of an error and 1 otherwise.</p> <h2>SEE ALSO</h2>
<p>PX_get_data_byte(3), PX_get_data_long(3), PX_get_data_short(3), PX_get_data_double(3), PX_get_data_bcd(3), PX_get_data_blob(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
