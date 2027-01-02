---
title: "mst_writemseedgroup(3)"
name: "mst_writemseedgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_writemseedgroup/"
description: "ms_writemseed – Write Mini-SEED records to files."
---

<p>ms_writemseed – Write Mini-SEED records to files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  msr_writemseed ( MSRecord *msr, char *msfile, flag overwrite,
                      int reclen, flag encoding, flag byteorder,
                      flag verbose );
int  mst_writemseed ( MSTrace *mst, char *msfile, flag overwrite,
                      int reclen, flag encoding, flag byteorder,
                      flag verbose );
int  mst_writemseedgroup ( MSTraceGroup *msr, char *msfile,
                           flag overwrite, int reclen, flag encoding,
                           flag byteorder, flag verbose );</code></pre><h2>DESCRIPTION</h2>
<p>These routines will packed the data contained in the <b>MSRecord</b>, <b>MSTrace</b> or <b>MSTraceGroup</b> into Mini-SEED records and write them to the specified file. The <i>overwrite</i> flag controls whether the output file is overwritten or appended to.</p>
<p>Mini-SEED records are created using the specified record length (<i>reclen</i>), Mini-SEED <i>encoding</i> and <i>byteorder</i>. Default values will be used for any of the key characteristics of record length, encoding format and byte order that are specified as -1. The default values are: reclen = 4096 bytes, encoding = 11 (Steim2) and byteorder = 1 (MSBF or big-endian).</p>
<p><i>reclen</i> should be set to the desired data record length in bytes which must be expressible as 2 raised to the power of X where X is between (and including) 8 to 20.</p>
<p><i>encoding</i> should be set to one of the following supported Mini-SEED data encoding formats: DE_ASCII (0), DE_INT16 (1), DE_INT32 (3), DE_FLOAT32 (4), DE_FLOAT64 (5), DE_STEIM1 (10) and DE_STEIM2 (11). The encoding aliases are defined in libmseed.h. MSTrace.sampletype should indicated the sample type as either 'a' (ASCII), 'i' (32-bit integers), 'f' (32-bit floats) or 'd' (64-bit doubles).</p>
<p>The encoding format must be appropriate for the sample type of the MSTrace samples. For example, Steim compression and integer encoding formats require integer samples and float encoding formats require the appropriate size floats as input. As a counter example, float samples cannot be packed using Steim compression or integer encoding formats.</p>
<p><i>byteorder</i> must be either 0 (LSBF or little-endian) or 1 (MBF or big-endian).</p>
<p>The <i>verbose</i> flag controls verbosity, a value of zero will result in no diagnostic output.</p>
 <h2>RETURN VALUES</h2>
<p>All of these routines return the number of records written on success and -1 on error.</p>
 <h2>EXAMPLE</h2>
<p>Skeleton code for writing Mini-SEED records with <b>msr_writemseed(3)</b>:</p>

<pre>main() {
  MSRecord *msr;
  int precords;
  msr = msr_init (NULL);
  /* Populate MSRecord values */
  strcpy (msr-&gt;network, &quot;XX&quot;);
  strcpy (msr-&gt;station, &quot;TEST&quot;);
  strcpy (msr-&gt;channel, &quot;BHE&quot;);
  msr-&gt;starttime = ms_seedtimestr2hptime (&quot;2004,350,00:00:00.00&quot;);
  msr-&gt;samprate = 40.0;
  msr-&gt;datasamples = dataptr; /* pointer to 32-bit integer data samples */  
  msr-&gt;numsamples = 1234;
  msr-&gt;sampletype = 'i';      /* declare type to be 32-bit integers */
  /* Write record(s) with 4096-byte length, Steim-2 compression, big-endian */
  precords = msr_writemseed (msr, &quot;output.mseed&quot;, 1, 4096, DE_STEIM2, 1, 0);
  ms_log (0, &quot;Wrote %d records0, precords);
  msr_free (&amp;msr);
}</pre>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>msr_pack(3)</b> and <b>mst_pack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
