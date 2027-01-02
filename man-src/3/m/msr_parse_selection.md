---
title: "msr_parse_selection(3)"
name: "msr_parse_selection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_parse_selection/"
description: "msr_parse – Detect and parse a SEED data record from a memory buffer"
---

<p>msr_parse – Detect and parse a SEED data record from a memory buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  msr_parse ( char *record, int recbuflen, MSRecord **ppmsr,
                 int reclen, flag dataflag, flag verbose );
int  msr_parse_selection ( char *recbuf, int recbuflen,
                           int64_t *offset, MSRecord **ppmsr,
                           int reclen, Selections *selections,
                           flag dataflag, flag verbose );
int  ms_detect ( const char *record, int recbuflen );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_parse</b> will parse a SEED data record from the <i>record</i> buffer and populate the MSRecord structure at <i>ppmsr</i>, allocating one if needed. The <i>recbuflen</i> argument is the length of the <i>record</i> buffer. Records must begin at the start of the buffer.</p>
<p>If <i>reclen</i> is 0 or negative the length of record is automatically determined, otherwise <i>reclen</i> should be the correct record length. For auto detection of record length the record should include a 1000 blockette or be followed by another record header in the buffer.</p>
<p>If <i>dataflag</i> is true (non-zero) the data samples will be unpacked when parsing the record. This argument is passed directly to <b>msr_unpack(3)</b>.</p>
<p><b>msr_parse_selection</b> will parse the first SEED data record from the <i>recbuf</i> buffer that matches the optional <i>selections</i>. The <i>offset</i> value indicates where to start searching the buffer. On success, the MSRecord structure at <i>ppmsr</i> is populated and the <i>offset</i> to the record in the buffer is set. See the example below for the intended usage pattern.</p>
<p><b>ms_detect</b> determines whether the supplied <i>record</i> buffer contains a SEED data record by verifying known signatures, if a record is found the record length is determined by:</p>
<p>1) Searching the buffer up to <i>recbuflen</i> for a Blockette 1000.</p>
<p>2) If no Blockette 1000 is found search at MINRECLEN-byte offsets for the fixed section of the next header in the buffer, thereby implying the record length.</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_parse</b> returns values:</p>
<pre>  0 : On success and populates the supplied MSRecord.
 &gt;0 : Data record was detected but not enough data is present in buffer,
      the value returned is a hint of how much more data is needed.
 &lt;0 : On error a negative libmseed error value is returned.
<b>ms_detect</b> returns values:

 -1 : Data record not detected or error
  0 : Data record detected but could not determine length
 &gt;0 : Length of the data record in bytes</pre>
 <h2>EXAMPLE USAGE OF MS_PARSE_SELECTION()</h2>
<p>The <b>ms_parse_selection()</b> routine uses the initial setting of <i>offset</i> as the starting point to search the buffer. On successful parsing of a miniSEED record the value of <i>offset</i> will be the offset in the buffer to the record parsed.</p>
<p>To properly parse all records matching specificed selection criteria, a caller must check and manage the value of <i>offset</i>. In particular, when the end of the buffer is reached a value of MS_GENERROR will be returned and the caller should check if the offset is still within the buffer length to determine if this is a parsing error or simply the end of the buffer.</p>
<p>The following example illustrates the intended usage:</p>

<pre>  char *recbuf = &lt;memory buffer containing records&gt;;
  int64_t recbuflen = &lt;length of buffer&gt;;
  int64_t offset = 0;
  MSRecord *msr = NULL;
  int reclen = -1;
  Selections *selections = NULL;
  flag dataflag = 1;
  flag verbose = 0;
  // You probaby want to set Selections
  // For example with a call to ms_readselectionsfile (&amp;selections, selectfile)
  /* Loop over all selected records in recbuf */
  while ( offset &lt; recbuflen )
    {
      if ( msr_parse_selection (recbuf, recbuflen, &amp;offset, &amp;msr, reclen, selections, dataflag, verbose) )
        {
          /* Only print error if offset is still within buffer length */
          if ( verbose &amp;&amp; offset &lt; recbuflen )
          ms_log (2, &quot;Error parsing record at offset %&quot;PRId64&quot;0, offset);
        }
      else /* Successfully found and parsed record */
        {
          /* Do something with the record, for example print the details */
          msr_print (msr, verbose);
  
          /* Increment offset in buffer for subsequent call to msr_parse_selection() */
          offset += msr-&gt;reclen;
        }
    }
  /* Clean up */
  msr_free (&amp;msr);
  if ( selections )
    ms_freeselections (selections);</pre>
 <h2>SEE ALSO</h2>
<p><b>msr_unpack(3)</b>, <b>ms_parse_raw(3)</b> and <b>ms_errorstr(3)</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
