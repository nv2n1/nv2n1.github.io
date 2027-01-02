---
title: "ms_find_reclen(3)"
name: "ms_find_reclen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_find_reclen/"
description: "ms_find_reclen – Determine SEED record data length"
---

<p>ms_find_reclen – Determine SEED record data length</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_find_reclen ( const char *recbuf, int recbuflen,
                            FILE *fileptr );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_find_reclen</b> verifies that the specified <i>recbuf</i> buffer contains a SEED data record by looking for data record signatures in the fixed section data header and determines the data record length by 1) searching the buffer up to <i>recbuflen</i> bytes for a Blockette 1000 and, failing that, 2) if <i>fileptr</i> is not NULL reading the next 48 bytes from the file and looking for a data record signature (with detection of the next data record implying the length of the current record). If data is read from <i>fileptr</i> the read position is returned to it's position prior to this function call.</p>
<p>The MS_ISVALIDHEADER macro is used to verify that the buffer contains a valid SEED data record. When searching for the next record header to determine record length one of the macros MS_ISVALIDHEADER or MS_ISVALIDBLANK must test positively for a record to be detected. Blank/noise records are records with a valid SEED sequence number followed by ASCII space characters to the end of the record.</p>
<p><b>ms_find_reclen</b> will return 0 when it detects that the buffer contains a SEED data record but cannot determine the record length. This happens when no Blockette 1000 is not found within <i>recbuflen</i> bytes and, assuming a valid <i>fileptr</i> is supplied, no record header is detected in the next 48 bytes of the file. The idea is to then read more data from the file (i.e. the next larger, valid record length) and call <b>ms_find_reclen</b> again and so on until the record length can be determined.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_find_reclen</b> returns the length of the Mini-SEED record in bytes or 0 if a data record was detected but the length could not be determined or -1 when no data record was detected.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_readmsr(3)</b>, <b>ms_readtraces(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
