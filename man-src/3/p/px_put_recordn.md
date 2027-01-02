---
title: "PX_put_recordn(3)"
name: "px_put_recordn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_put_recordn/"
description: "PX_put_recordn – Stores record in Paradox file at certain position"
---

<p>PX_put_recordn – Stores record in Paradox file at certain position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_put_recordn(pxdoc_t *pxdoc, char *data, int recpos)</code></pre><h2>DESCRIPTION</h2>
<p>Stores a record in the buffer <b>data</b> into a Paradox file at the given position <b>recpos</b>. The first position has number 0. The function will determine the data block for this record. If the position is after the last data block, then as many as needed empty data blocks will be added. If the position is in the middle of a data block and there is no record right before the position, then the position will be recalculated to make sure the new record will be stored in the first free slot of the datablock. For example, if a datablock contains H records and the first call of <b>PX_put_recordn</b> wants to store a record at position 11, then this will be corrected to position H. <b>PX_put_recordn</b> will also add an empty data block and store the record as the first record of the second data block. Storing a second record at position 11 again, will be executed without any position change.</p>
<p><b>data</b> must be constructed with PX_put_data_xxx(3) functions before. It is of the same structure as the record returned by PX_get_record(3) and PX_get_record2(3).</p> <h2>RETURN VALUE</h2>
<p>Returns the record position on success and -1 on failure. The first position has number 0.</p> <h2>SEE ALSO</h2>
<p>PX_get_record(3), PX_get_record2(3), PX_put_record(3), PX_put_data_byte(3), PX_put_data_short(3), PX_put_data_long(3), PX_put_data_double(3), PX_put_data_alpha(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
