---
title: "PX_get_data_bcd(3)"
name: "px_get_data_bcd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_data_bcd/"
description: "PX_get_data_bcd – Get bcd data field"
---

<p>PX_get_data_bcd – Get bcd data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_data_bcd(pxdoc_t *pxdoc, char *data, int len, char **value)</code></pre><h2>DESCRIPTION</h2>
<p>Converts a data field as it stored in the database file into a bcd string. The string will not be longer than 20 chars including the final 0. It contains only the characters `+', `-', `0-9', and `.'. You should use this function instead of accessing the data directly.</p>
<p><b>data</b> points to the start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record. <b>len</b> is the number of digits after the decimal point.</p>
<p>The function allocates memory for the string returned in <b>*value</b>. This memory has to be freed by the application.</p>

<p><b>Note:</b></p><p>This function is deprecated and obsolete if <b>PX_retrieve_record(3)</b> is used.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if the value is NULL, -1 in case of an error and 1 otherwise.</p> <h2>SEE ALSO</h2>
<p>PX_get_data_alpha(3), PX_get_data_byte(3), PX_get_data_long(3), PX_get_data_short(3), PX_get_data_double(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
