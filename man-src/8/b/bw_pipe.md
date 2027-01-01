---
title: "bw_pipe(8)"
name: "bw_pipe"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_pipe/"
description: "bw_pipe – time data movement through pipes"
---

<p>bw_pipe – time data movement through pipes</p> <h2>SYNOPSIS</h2>
<pre><code>bw_pipe [ -m &lt;message size&gt; ] [ -M &lt;total bytes&gt; ] [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_pipe</b> creates a Unix pipe between two processes and moves <i>total bytes</i> through the pipe in <i>message size</i> chunks (note that pipes are typically sized smaller than that). The default <i>total bytes</i> is 10MB and the default <i>message size</i> is 64KB.</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;Pipe bandwidth: %0.2f MB/sec\n&quot;, megabytes_per_second</b>, i.e.,</p>
<p><b>Pipe bandwidth: 4.87 MB/sec</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark can move up to six times the requested memory per process. There are two processes, the sender and the receiver. Most Unix systems implement the read/write system calls as a bcopy from/to kernel space to/from user space. Bcopy will use 2-3 times as much memory bandwidth: there is one read from the source and a write to the destionation. The write usually results in a cache line read and then a write back of the cache line at some later point. Memory utilization might be reduced by 1/3 if the processor architecture implemented &quot;load cache line&quot; and &quot;store cache line&quot; instructions (as well as getcachelinesize).</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
