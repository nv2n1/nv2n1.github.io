---
title: "bw_mmap_rd(8)"
name: "bw_mmap_rd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_mmap_rd/"
description: "bw_mmap_rd – time the reading and summing of a file"
---

<p>bw_mmap_rd – time the reading and summing of a file</p> <h2>SYNOPSIS</h2>
<pre><code>bw_mmap_rd [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size file</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_mmap_rd</b> creates a memory mapping to the file and then reads the mapping in an unrolled loop similar to that used in bw_mem_rd(8). The benchmark is intended to be used on a file that is in memory, i.e., the benchmark is a reread benchmark. Other file benchmarking can be done with <b>lmdd</b>(8).</p>
<p>The size specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %.2f\n&quot;, megabytes, megabytes_per_second</b>, i.e.,</p>
<p><b>8.00 25.33</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark should move approximately the reported amount of memory.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
