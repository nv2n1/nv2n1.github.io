---
title: "PX_insert_record(3)"
name: "px_insert_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_insert_record/"
description: "PX_insert_record – Inserts a new record in the Paradox file"
---

<p>PX_insert_record – Inserts a new record in the Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_insert_record(pxdoc_t *pxdoc, pxval_t **dataptr)</code></pre><h2>DESCRIPTION</h2>
<p>Inserts a new record stored in the array <b>dataptr</b> 		 into a Paradox file. The position of the record will be determined by the function itself, starting at the beginning of the file and searching towards the end for a free slot. A free slot can be the result of former calls of <b>PX_delete_record(3)</b> or not completely filled data blocks in the input file. If there is no free slot within the file, then a new record will be added at the end.</p>
<p>Blobs will be automatically written if a blob file was set with <b>PX_set_blob_file(3)</b>.</p>
<p>The memory for <b>dataptr</b> and the field values can be freed after <b>PX_insert_record</b> has been called.</p>
<p>Each single element in the array of pointers to pxval_t can be easily created with <b>MAKE_PXVAL(pxdoc_t *pxdoc, pxval_t *val)</b> 			and setting the actual value afterwards. A quite common way to build up the record is the following:</p>

<pre>dataptr = (pxval_t **) malloc(PX_get_num_fields(pxdoc)*sizeof(pxval_t *)); 
MAKE_PXVAL(pxdoc, dataptr[0]); 
dataptr[0]-&gt;type = pxfLong; 
dataptr[0]-&gt;value.lval = 45; 
dataptr[1]-&gt;type = pxfAlpha; 
dataptr[1]-&gt;value.str.val = &quot;test&quot;; 
dataptr[1]-&gt;value.str.len = 4; 
 
PX_insert_record(pxdoc, dataptr); 
free(dataptr[0]); 
free(dataptr[1]); 
free(dataptr); 
 </pre>
<p>There is currently no need to set the type, though it is recommended.</p>
<p>The field types pxfMemoBLOb and pxfFmtMemoBLOb are treated like strings.</p>
<p>Fields of type pxfAutoInc are automatically incremented if its value is set to NULL. In such a case the value is taken from the header of the database. You should not have more than one field of type pxfAutoInc in your database, otherwise the automatic incrementation will not work.</p> <h2>RETURN VALUE</h2>
<p>Returns the record number on success or -1 on failure. The number of the first record is 0.</p> <h2>SEE ALSO</h2>
<p><b>PX_retrieve_record(3)</b>, <b>PX_delete_record(3)</b>, <b>PX_update_record(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
