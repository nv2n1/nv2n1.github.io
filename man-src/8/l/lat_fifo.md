---
title: "lat_fifo(8)"
name: "lat_fifo"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_fifo/"
description: "lat_fifo – FIFO benchmark"
---

<p>lat_fifo – FIFO benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>lat_ctx [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_fifo</b> is a client/server program that measures interprocess communication latencies. The benchmark passes a message back and forth between the two processes (this sort of benchmark is frequently referred to as a ``hot potato'' benchmark). No other work is done in the processes. The message is passed back and forth using FIFOs.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lat_fcntl(8), lat_tcp(8), lat_udp(8), lat_unix(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
