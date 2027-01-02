---
title: "msr_print(3)"
name: "msr_print"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_print/"
description: "msr_print – Printing of Mini-SEED record header values."
---

<p>msr_print – Printing of Mini-SEED record header values.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
void   msr_print ( MSRecord *msr, flag details );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_print</b> prints formatted details from the given MSRecord struct (parsed record header), i.e. fixed section and blockettes. All output is printed using <b>ms_log(3)</b> at level 0. The <i>details</i> flag controls how much information is printed:</p>
<pre>0  : a single line summarizing the record
1  : most commonly desired header details
2+ : all header details</pre>
<p>If no fixed section header information is available at MSRecord.fsdh then a single line is printed from the other information in the MSRecord structure.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b> and <b>msr_unpack(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
