---
title: "bw_mem_rd(8)"
name: "bw_mem_rd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_mem_rd/"
description: "bw_mem_rd – time memory read rate (with overhead)"
---

<p>bw_mem_rd – time memory read rate (with overhead)</p> <h2>SYNOPSIS</h2>
<pre><code>bw_mem_rd size</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_mem_rd</b> allocates the specified amount of memory, zeros it, and then times the reading of that memory as a series of integer loads and adds. Each four byte integer is loaded and added to accumulator.</p>
<p>The size specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %.2f\n&quot;, megabytes, megabytes_per_second</b>, i.e.,</p>
<p><b>8.00 25.33</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark should move approximately the reported amount of memory.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p>
