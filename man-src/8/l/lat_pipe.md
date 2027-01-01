---
title: "lat_pipe(8)"
name: "lat_pipe"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_pipe/"
description: "lat_pipe – measure interprocess communication latency through pipes"
---

<p>lat_pipe – measure interprocess communication latency through pipes</p> <h2>SYNOPSIS</h2>
<pre><code>lat_pipe [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_pipe</b> uses two processes communicating through a Unix pipe to measure interprocess communication latencies. The benchmark passes a token back and forth between the two processes (this sort of benchmark is frequently referred to as a ``hot potato'' benchmark). No other work is done in the processes.</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per round trip and includes the total time, i.e., the context switching overhead is includeded. Output format is like so</p>
<p><b>Pipe latency: 491 microseconds</b></p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
