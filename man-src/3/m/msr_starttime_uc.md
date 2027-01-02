---
title: "msr_starttime_uc(3)"
name: "msr_starttime_uc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_starttime_uc/"
description: "msr_starttime – Start and end time determination for MSRecord structures"
---

<p>msr_starttime – Start and end time determination for MSRecord structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
hptime_t  msr_starttime ( MSRecord *msr );
hptime_t  msr_starttime_uc ( MSRecord *msr );
hptime_t  msr_endtime ( MSRecord *msr );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_starttime</b> returns the start time of the record as a high precision epoch time (see <b>ms_time(3)</b>). Any time correction given in the fixed section data header is applied if it has not already been applied. If Blockette 1001 is included and parsed the microseconds indicated (field 4) are also applied.</p>
<p>NOTE: The record start time for a MSRecord structure is available directly at MSRecord.starttime. Libmseed based programs should use that start time whenever possible (<b>msr_unpack</b> uses <b>msr_starttime</b> to set MSRecord.starttime).</p>
<p><b>msr_starttime_uc</b> is a version of <b>msr_starttime</b> that applies no time corrections, just a basic conversion of the start time values in the fixed section data header.</p>
<p><b>msr_endtime</b> returns the time of the last sample in the record as a high precision epoch time (seed <b>ms_time(3)</b>). This is *not* the time &quot;covered&quot; by the last sample, but the actual sample time. This function calculates the record start time with <b>msr_starttime</b> and then adds the time covered by the samples in the record which is calculated from the number of samples and sample rate.</p>
<p><b>msr_endtime</b> will adjust the end time appropriately if the record is known to contain a positive leap second. If the <b>ms_readleapseconds</b> or <b>ms_readleapsecondfile</b> routines have been called to read a leap second file into an internal list, it will be checked to know when leap seconds occur. If a leap second list is not available the fixed section data header is checked for a positive leap second indicator.</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_starttime</b>, <b>msr_starttime_uc</b> and <b>msr_endtime</b> return a high precision epoch time on success and HPTERROR on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>ms_time(3)</b> and <b>msr_unpack(3)</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
