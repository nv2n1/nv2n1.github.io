---
title: "bw_unix(8)"
name: "bw_unix"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_unix/"
description: "bw_unix – UNIX pipe bandwidth"
---

<p>bw_unix – UNIX pipe bandwidth</p> <h2>SYNOPSIS</h2>
<pre><code>bw_unix [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_unix</b> creates a pipe and forks a child process which keeps writing data to the pipe as fast as it can. The benchmark measures how fast the parent process can <i>read</i> the data in <i>size</i>-byte chunks from the pipe. Nothing is done with the data in either the parent (reader) or child (writer) processes.</p>
<p>The <i>size</i> specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %.2f\n&quot;, megabytes, megabytes_per_second</b>, i.e.,</p>
<p><b>8.00 25.33</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark should move approximately the reported amount of memory.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
