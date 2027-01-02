---
title: "msr_pack_header(3)"
name: "msr_pack_header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_pack_header/"
description: "msr_pack – Packing of Mini-SEED records."
---

<p>msr_pack – Packing of Mini-SEED records.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int       msr_pack ( MSRecord *msr,
                     void (*record_handler) (char *, int, void *),
                     void *handlerdata, int64_t *packedsamples,
                     flag flush, flag verbose );
int       msr_pack_header ( MSRecord *msr, flag normalize,
                            flag verbose );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_pack</b> creates (packs) Mini-SEED data records. Using the record header values in a MSRecord data structure, <i>msr</i>, as a template, the common header fields and blockettes are packed into a record header. A Blockette 1000 will be added if one is not present in the template. The data samples at MSRecord.datasamples are packed in the encoding format indicated by the MSRecord.encoding field. The MSRecord.datasamples array and MSRecord.numsamples value will not be changed by this routine. It is the responsibility of the calling routine to adjust the data buffer if desired. This routine will modify the start time and sequence number of the MSRecord template as it packs records.</p>
<p>The key characteristics of data record &amp; quality indicator, record length, encoding format and byte order of packed records are taken from <b>MSRecord.dataquality</b>, <b>MSRecord.reclen</b>, <b>MSRecord.encoding</b> and <b>MSRecord.byteorder</b> respectively. Default values for these quantities will be used when the indicator is 0 or the reclen, encoding or byteorder are -1 respectively. The default values are: dataquality = 'D', reclen = 4096 bytes, encoding = 11 (Steim2) and byteorder = 1 (MSBF or big-endian).</p>
<p><b>MSRecord.dataquality</b> should be either 'D', 'R', 'Q' or 'M'.</p>
<p><b>MSRecord.reclen</b> should be set to the desired data record length in bytes which must be expressible as 2 raised to the power of X where X is between (and including) 8 to 20.</p>
<p><b>MSRecord.encoding</b> should be set to one of the following supported Mini-SEED data encoding formats: DE_ASCII (0), DE_INT16 (1), DE_INT32 (3), DE_FLOAT32 (4), DE_FLOAT64 (5), DE_STEIM1 (10) and DE_STEIM2 (11). The encoding aliases are defined in libmseed.h.</p>
<p><b>MSRecord.sampletype</b> should indicated the sample type as either 'a' (ASCII), 'i' (32-bit integers), 'f' (32-bit floats) or 'd' (64-bit doubles).</p>
<p>The encoding format must be appropriate for the sample type. For example, Steim compression and integer encoding formats require integer samples and float encoding formats require the appropriate size floats as input. As a counter example, float samples cannot be packed using Steim compression or integer encoding formats.</p>
<p><b>MSRecord.byteorder</b> must be either 0 (LSBF or little-endian) or 1 (MBF or big-endian).</p>
<p>Each time a complete record is packed it will be passed to the <i>record_handler()</i> function which expects three arguments: 1) a char * to the record buffer, 2) the length of the record in bytes and 3) a void pointer supplied by the caller. It is the responsibility of <i>record_handler()</i> to process the record, the memory will be re-used or freed when <i>record_handler()</i> returns. This function pointer is required, there is no other way to access the packed records.</p>
<p>The <i>handlerdata</i> pointer will be passed as the 3rd argument to <i>record_handler()</i>. This allows the caller to optionally pass data directly to the <i>record_handler()</i>.</p>
<p>The integer pointed to by <i>packedsamples</i> will be set to the total number of samples packed if not NULL.</p>
<p>If the <i>flush</i> flag is not zero all of the data will be packed into records, otherwise records will only be packed while there are enough data samples to completely fill a record.</p>
<p>The <i>verbose</i> flag controls verbosity, a value of zero will result in no diagnostic output.</p>
<p><b>msr_pack_header</b> packs header information, fixed section and blockettes, in a MSRecord structure into the Mini-SEED record at MSRecord.record. This is useful for re-packing record headers after modification. The <i>normalize</i> flag controls whether msr_normalize_header() is called before the header is packed. Normalizing updates the SEED structures associated with the MSRecord with values using the MSRecord base members (e.g. MSRecord.network, MSRecord.samplerate, etc.). Normally this should be set to true (1) unless the associated SEED structures have been directly modified. The <i>verbose</i> flag controls verbosity, a value of zero will result in no diagnostic output.</p>
 <h2>PACKING OVERRIDES</h2>
<p>The following macros and environment variables effect the packing of Mini-SEED:</p>

<pre>Macros:
MS_PACKHEADERBYTEORDER(X)
MS_PACKDATABYTEORDER(X)
Environment variables:
PACK_HEADER_BYTEORDER
PACK_DATA_BYTEORDER</pre>
<p>These macros and environment variables force the byte order of the header and data respectively. They could be set to either 0 (little endian) or 1 (big endian). Normally the byte order of the header and data is determined by the byteorder flag of the MSRecord, this capability is included to support any combination of byte orders in a generalized way.</p>
 <h2>COMPRESSION HISTORY</h2>
<p>When the encoding format is Steim 1 or 2 compression contiguous records will be created including compression history. Put simply, this means that the first difference in the compression series will be the difference between the first sample of the current record and the last sample of the previous record. For the first record in a series (no previous record), a so-called cold start, the first difference will be zero.</p>
<p>The compression history can be seeded by allocating the StreamState struct for the MSRecord and setting the <b>lastintsample</b> member to the integer sample value that preceded the first sample in the current series and setting the <b>comphistory</b> flag to true (1).</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_pack</b> returns the number records created on success and -1 on error.</p>
<p><b>msr_pack_header</b> returns the header length in bytes on success and -1 on error.</p>
 <h2>EXAMPLE</h2>
<p>Skeleton code for creating (packing) Mini-SEED records with msr_pack(3):</p>

<pre>static void record_handler (char *record, int reclen, void *srcname) {
  if ( fwrite(record, reclen, 1, outfile) != 1 )
    {
      ms_log (2, &quot;Error writing %s to output file0, (char *)srcname);
    }
}
main() {
  int64_t psamples;
  int precords;
  MSRecord *msr;
  char srcname[50];
  msr = msr_init (NULL);
  /* Populate MSRecord values */
  strcpy (msr-&gt;network, &quot;XX&quot;);
  strcpy (msr-&gt;station, &quot;TEST&quot;);
  strcpy (msr-&gt;channel, &quot;BHE&quot;);
  msr-&gt;starttime = ms_seedtimestr2hptime (&quot;2004,350,00:00:00.00&quot;);
  msr-&gt;samprate = 40.0;
  msr-&gt;reclen = 4096;         /* 4096 byte record length */
  msr-&gt;encoding = DE_STEIM2;  /* Steim 2 compression */
  msr-&gt;byteorder = 1;         /* big endian byte order */
  msr-&gt;datasamples = dataptr; /* pointer to 32-bit integer data samples */  
  msr-&gt;numsamples = 1234;
  msr-&gt;sampletype = 'i';      /* declare type to be 32-bit integers */
  msr_srcname (msr, srcname, 0);
  /* Pack the record(s) */
  precords = msr_pack (msr, &amp;record_handler, srcname, &amp;psamples, 1, verbose);
  ms_log (0, &quot;Packed %&quot;PRId64&quot; samples into %d records0,
             psamples, precords);
  msr_free (&amp;msr);
}</pre>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>mst_pack(3)</b>, <b>mst_packgroup(3)</b>, <b>msr_normalize_header(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
