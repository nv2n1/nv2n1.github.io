---
title: "mst_packgroup(3)"
name: "mst_packgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_packgroup/"
description: "mst_pack – Packing of Mini-SEED records from MSTrace segments."
---

<p>mst_pack – Packing of Mini-SEED records from MSTrace segments.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  mst_pack ( MSTrace *mst,
                void (*record_handler) (char *, int, void *),
                void *handlerdata, int reclen, flag encoding,
                flag byteorder, int64_t *packedsamples, flag flush,
                flag verbose, MSRecord *mstemplate );
int  msr_packgroup ( MSTraceGroup *mstg,
                     void (*record_handler) (char *, int, void *),
                     void *handlerdata, int reclen, flag encoding,
                     flag byteorder, int64_t *packedsamples, flag flush,
                     flag verbose, MSRecord *mstemplate );</code></pre><h2>DESCRIPTION</h2>
<p><b>mst_pack</b> creates (packs) Mini-SEED data records from a MSTrace segment using the specified record length (<i>reclen</i>), Mini-SEED <i>encoding</i> and <i>byteorder</i>. Using <i>mstemplate</i> as a template, the common header fields and blockettes are packed into a record header. If no template will be used <i>mstemplate</i> should be set to NULL. A Blockette 1000 will be added if one is not present in the template. The MSTrace.datasamples array and MSTrace.numsamples value will be adjusted (reduced) as samples are packed into data records. This routine will modify the record length, encoding format, byte order and sequence number of the MSRecord template. The start time, sample rate, data array, number of samples and sample type of the MSRecord template are preserved.</p>
<p>Default values will be used for any of the key characteristics of record length, encoding format and byte order that are -1. The default values are: reclen = 4096 bytes, encoding = 11 (Steim2) and byteorder = 1 (MSBF or big-endian).</p>
<p><i>reclen</i> should be set to the desired data record length in bytes which must be expressible as 2 raised to the power of X where X is between (and including) 8 to 20.</p>
<p><i>encoding</i> should be set to one of the following supported Mini-SEED data encoding formats: DE_ASCII (0), DE_INT16 (1), DE_INT32 (3), DE_FLOAT32 (4), DE_FLOAT64 (5), DE_STEIM1 (10) and DE_STEIM2 (11). The encoding aliases are defined in libmseed.h. MSTrace.sampletype should indicated the sample type as either 'a' (ASCII), 'i' (32-bit integers), 'f' (32-bit floats) or 'd' (64-bit doubles).</p>
<p>The encoding format must be appropriate for the sample type of the MSTrace samples. For example, Steim compression and integer encoding formats require integer samples and float encoding formats require the appropriate size floats as input. As a counter example, float samples cannot be packed using Steim compression or integer encoding formats.</p>
<p><i>byteorder</i> must be either 0 (LSBF or little-endian) or 1 (MBF or big-endian).</p>
<p>Each time a complete record is packed it will be passed to the <i>record_handler()</i> function which expects three arguments: 1) a char * to the record buffer, 2) the length of the record in bytes and 3) a void pointer supplied by the caller. It is the responsibility of <i>record_handler()</i> to process the record, the memory will be re-used or freed when <i>record_handler()</i> returns. This function pointer is required, there is no other way to access the packed records.</p>
<p>The <i>handlerdata</i> pointer will be passed as the 3rd argument to <i>record_handler()</i>. This allows the caller to optionally pass data directly to the <i>record_handler()</i>.</p>
<p>The integer pointed to by <i>packedsamples</i> will be set to the total number of samples packed.</p>
<p>If the <i>flush</i> flag is not zero all of the data will be packed into records, otherwise records will only be packed while there are enough data samples to completely fill a record.</p>
<p>The <i>verbose</i> flag controls verbosity, a value of zero will result in no diagnostic output.</p>
<p><b>mst_packgroup</b> simply calls <b>mst_pack</b> for each MSTrace in the specified MSTraceGroup. The integer pointed to by <i>packedsamples</i> will be set to the total number of samples packed.</p>
 <h2>COMPRESSION HISTORY</h2>
<p>When the encoding format is Steim 1 or 2 compression contiguous records will be created including compression history. Put simply, this means that the first difference in the compression series will be the difference between the first sample of the current record and the last sample of the previous record. For the first record in a series (no previous record), a so-called cold start, the first difference will be zero.</p>
<p>The compression history can be seeded by allocating the StreamState struct for the MSTrace and setting the <b>lastintsample</b> member to the integer sample value that preceded the first sample in the current series and setting the <b>comphistory</b> flag to true (1).</p>
 <h2>RETURN VALUES</h2>
<p><b>mst_pack</b> returns the number records created on success and -1 on error.</p>
<p><b>mst_packgroup</b> returns the total (for all MSTraces) number of record created on success and -1 on error.</p>
 <h2>CAVEATS</h2>
<p>When using a MSRecord template (<i>mstemplate</i>) the dataquality member must be set to a valid value. It is also advisable to set the network, station, location and channel indicators to appropriate values. Unless these source indicators need to change they can simply be copied from the matching MSTrace members.</p>
 <h2>EXAMPLE</h2>
<p>Skeleton code for creating (packing) Mini-SEED records with mst_pack(3):</p>

<pre>static void record_handler (char *record, int reclen, void *srcname) {
  if ( fwrite(record, reclen, 1, outfile) != 1 )
    {
      ms_log (2, &quot;Error writing %s to output file0, (char *)srcname);
    }
}
main() {
  int64_t psamples;
  int precords;
  MSTrace *mst;
  char srcname[50];
  mst = mst_init (NULL);
  /* Populate MSTrace values */
  strcpy (mst-&gt;network, &quot;XX&quot;);
  strcpy (mst-&gt;station, &quot;TEST&quot;);
  strcpy (mst-&gt;channel, &quot;BHE&quot;);
  mst-&gt;starttime = ms_seedtimestr2hptime (&quot;2004,350,00:00:00.000000&quot;);
  mst-&gt;samprate = 40.0;
  /* The datasamples pointer and numsamples counter will be adjusted by
     the packing routine, the datasamples array must be dynamic memory
     allocated by the malloc() family of routines. */
  mst-&gt;datasamples = dataptr; /* pointer to 32-bit integer data samples */
  mst-&gt;numsamples = 1234;
  mst-&gt;sampletype = 'i';      /* declare type to be 32-bit integers */
  mst_srcname (mst, srcname, 0);
  /* Pack 4096 byte, big-endian records, using Steim-2 compression */
  precords = mst_pack (mst, &amp;record_handler, srcname, 4096, DE_STEIM2,
                       1, &amp;psamples, 1, verbose, NULL);
  ms_log (0, &quot;Packed %&quot;PRId64&quot; samples into %d records0,
             psamples, precords);
  mst_free (&amp;mst);
}</pre>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b> and <b>msr_pack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
