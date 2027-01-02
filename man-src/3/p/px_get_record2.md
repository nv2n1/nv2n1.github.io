---
title: "PX_get_record2(3)"
name: "px_get_record2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_record2/"
description: "PX_get_record2 – Returns record in Paradox file"
---

<p>PX_get_record2 – Returns record in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_record2(pxdoc_t *pxdoc, int recno, char *data, int *deleted, pxdatablockinfo_t *pxdbinfo)</code></pre><h2>DESCRIPTION</h2>
<p>This function is similar to PX_get_record(3) but takes two extra parameters. If *deleted is set to 1 the function will consider any record in the database, even those which are deleted. If *pxdbinfo is not NULL, the function will return some information about the data block where the record has been read from. You will have to allocate memory for pxdbinfo before calling PX_get_record2.</p>
<p>On return *deleted will be set to 1 if the requested record is deleted or 0 if it is not deleted. The struct pxdatablockinfo_t has the following fields:</p>
<dl> 
<dt>blockpos (long)</dt> 
<dd>File positon where the block starts. The first six bytes of the block contain the header, followed by the record data.  </dd> 
<dt>recordpos (long)</dt> 
<dd>File position where the requested record starts.</dd> 
<dt>size (int)</dt> 
<dd>Size of the data block without the six bytes for the header.  </dd> 
<dt>recno (int)</dt> 
<dd>Record number within the data block. The first record in the block has number 0.</dd> 
<dt>numrecords (int)</dt> 
<dd>The number of records in this block.</dd> 
<dt>number (int)</dt> 
<dd>The number of the data block.</dd>
</dl>
<p>This function may return records with invalid data, because records are not explizitly marked as deleted, but rather the size of a valid data block is modified. A data block is a fixed size area in the file which holds a certain number of records. If for some reason a data block has newer been completely filled with records, the algorithmn anticipates deleted records in this data block, which are not there. This often happens with the last data block in a file, which is likely to not being fully filled with records.</p>
<p>If you accessing several records, do it in ascending order, because this is the most efficient way.</p>

<p><b>Note:</b></p><p>This function is deprecated. Use <b>PX_retrieve_record(3)</b> instead</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_get_field(3), PX_get_record(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
