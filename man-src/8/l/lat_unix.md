---
title: "lat_unix(8)"
name: "lat_unix"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_unix/"
description: "lat_unix – measure interprocess communication latency via UNIX sockets"
---

<p>lat_unix – measure interprocess communication latency via UNIX sockets</p> <h2>SYNOPSIS</h2>
<pre><code>lat_unix [ -m &lt;message size&gt; ] [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_unix</b> is a client/server program that measures interprocess communication latencies. The benchmark passes a message back and forth between the two processes (this sort of benchmark is frequently referred to as a ``hot potato'' benchmark). No other work is done in the processes.</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per round trip and includes the total time, i.e., the context switching overhead is includeded. Output format is like so</p>
<p><b>AF_UNIX sock stream latency: 700 microseconds</b></p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lat_fcntl(8), lat_fifo(8), lat_tcp(8), lat_udp(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
