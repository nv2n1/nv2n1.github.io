---
title: "msr_nomsamprate(3)"
name: "msr_nomsamprate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_nomsamprate/"
description: "msr_samprate – Determine sample rate from an MSRecord structure"
---

<p>msr_samprate – Determine sample rate from an MSRecord structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
double  msr_samprate ( MSRecord *msr );
double  msr_nomsamprate ( MSRecord *msr );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_samprate</b> will calculate a double precision sample rate in samples per second using the header values in the specified MSRecord. If a Blockette 100 is included, the &quot;Actual sample rate&quot; (field 3) will be returned, otherwise a nominal sample rate will be calculated from the sample rate factor and multiplier in the fixed section data header.</p>
<p>NOTE: The sample rate for a MSRecord structure is available directly at MSRecord.samplerate. libmseed based programs should use that sample rate whenever possible (<b>msr_unpack</b> uses <b>msr_samprate</b> to set MSRecord.samplerate).</p>
<p><b>msr_nomsamprate</b> will calculate a double precision sample rate in samples per second using the sample rate factor and multiplier in the fixed section data header.</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_samprate</b> returns a double precision sample rate on success and -1.0 on error.</p>
<p><b>msr_nomsamprate</b> returns a double precision sample rate on success and -1.0 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
