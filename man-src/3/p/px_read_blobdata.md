---
title: "PX_read_blobdata(3)"
name: "px_read_blobdata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_read_blobdata/"
description: "PX_read_blobdata – Read blob from file (deprecated)"
---

<p>PX_read_blobdata – Read blob from file (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
char* PX_read_blobdata(pxblob_t *pxblob, const char *data, int len, int *mod_nr, int *blobsize)</code></pre><h2>DESCRIPTION</h2>
<p>Reads blob data from the given blob document (.MB file) passed as the first parameter. <b>data</b> is the data stored in the blob field of the db file. <b>len</b> is the length of that field. The function hides everything needed for evaluating the field data. It can handle both single blob blocks and suballocated blocks.</p>

<p>This function is deprecated. Use <b>PX_set_blob_file(3)</b> 			and <b>PX_get_data_blob(3)</b> 			or <b>PX_get_data_graphic(3)</b> instead.</p>
 <h2>RETURNS</h2>
<p>Returns NULL in case of an error or a pointer to the blob data. <b>mod_nr</b> contains the modification number of the blob and <b>blobsize</b> contains the length of the blob data. The modification number can be used as a unique id for the blob.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
