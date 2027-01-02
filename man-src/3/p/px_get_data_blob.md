---
title: "PX_get_data_blob(3)"
name: "px_get_data_blob"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_data_blob/"
description: "PX_get_data_blob – Get blob data field"
---

<p>PX_get_data_blob – Get blob data field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_data_blob(pxdoc_t *pxdoc, char *data, int len, int *mod, int *blobsize, char **value)</code></pre><h2>DESCRIPTION</h2>
<p>Reads a blob data field. This function may be used for all types of blobs except for fields of type pxfGraphic.</p>
<p><b>data</b> points to the start of the data field in the record. It must be calculated by summing up all field length before the field to operate on and add it to the base pointer of the record. You should use this function instead of accessing the data directly.</p>
<p>PX_get_data_blob returns blob data stored in the record itself, or in an MB files which must have been set with <b>PX_set_blob_file(3)</b>.</p>
<p>The function allocates memory for the data returned in <b>*value</b>. This memory has to be freed by the application, if the function returns successfully. The amount of memory for the blob is returned in <b>*blobsize</b>. <b>*mod</b> returns the so called modification number of the blob which can often be used as an unique id for creating file names, if the data is saved in a file.</p>

<p><b>Note:</b></p><p>This function is deprecated and obsolete if <b>PX_retrieve_record(3)</b> is used.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if the value is NULL, -1 in case of an error and 1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_data_graphic(3)</b>, <b>PX_get_data_bcd(3)</b>, <b>PX_get_data_byte(3)</b>, <b>PX_get_data_long(3)</b>, <b>PX_get_data_short(3)</b>, <b>PX_get_data_double(3)</b>, <b>PX_get_data_byte(3)</b>, <b>PX_get_data_bytes(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
