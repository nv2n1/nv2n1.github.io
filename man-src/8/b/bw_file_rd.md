---
title: "bw_file_rd(8)"
name: "bw_file_rd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_file_rd/"
description: "bw_file_rd – time the reading and summing of a file"
---

<p>bw_file_rd – time the reading and summing of a file</p> <h2>SYNOPSIS</h2>
<pre><code>bw_file_rd [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size file</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_file_rd</b> times the read of the specified file in 64KB blocks. Each block is summed up as a seried of 4 byte integers in an unrolled loop. Results are reported in megabytes read per second.</p>
<p>The data is not accessed in the user program; the benchmark relies on the operating systems read interface to have actually moved the data. Systems that implement page flipping may fool this benchmark.</p>
<p>The benchmark is intended to be used on a file that is in memory, i.e., the benchmark is a reread benchmark. Other file benchmarking can be done with <b>lmdd</b>(8).</p>
<p>The size specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %.2f\n&quot;, megabytes, megabytes_per_second</b>, i.e.,</p>
<p><b>8.00 25.33</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark can move up to three times the requested memory. Most Unix systems implement the read system call as a bcopy from kernel space to user space. Bcopy will use 2-3 times as much memory bandwidth: there is one read from the source and a write to the destionation. The write usually results in a cache line read and then a write back of the cache line at some later point. Memory utilization might be reduced by 1/3 if the processor architecture implemented ``load cache line'' and ``store cache line'' instructions (as well as ``getcachelinesize'').</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
