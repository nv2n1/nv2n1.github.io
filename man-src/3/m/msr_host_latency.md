---
title: "msr_host_latency(3)"
name: "msr_host_latency"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_host_latency/"
description: "msr_host_latency – Calculate latency between last sample in a Mini-SEED record and the host computer time."
---

<p>msr_host_latency – Calculate latency between last sample in a Mini-SEED record and the host computer time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
double  msr_host_latency ( MSRecord *msr );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_host_latency</b> calculates the latency in seconds of the Mini-SEED data as the difference between current time in UTC of the host computer and the time of the last sample in the record.</p>
<p>This routine is only really useful when dealing with a telemetered data stream or something similar.</p>
<p>Double precision is returned, but the true precision is dependent on the accuracy of the host system clock among other things.</p>
 <h2>RETURN VALUES</h2>
<p><b>msr_host_latency</b> returns seconds of latency or 0.0 on error (indistinguishable from 0.0 latency).</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
