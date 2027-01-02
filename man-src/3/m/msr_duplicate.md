---
title: "msr_duplicate(3)"
name: "msr_duplicate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msr_duplicate/"
description: "msr_duplicate – Duplicate an MSRecord structure"
---

<p>msr_duplicate – Duplicate an MSRecord structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSRecord *msr_duplicate ( MSRecord *msr, flag datadup );</code></pre><h2>DESCRIPTION</h2>
<p><b>msr_duplicate</b> creates a copy of an MSRecord structure including all sub-structures (FSDH and blockette chain). If the <i>datadup</i> flag is true the data samples from <i>msr</i> will also be duplicated, otherwise the copy MSRecord will not have any associated data sample array regardless if the source MSRecord had any.</p>
 <h2>RETURN VALUE</h2>
<p><b>msr_duplicate</b> returns a pointer to an MSRecord on success and NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
