---
title: "lat_fcntl(8)"
name: "lat_fcntl"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_fcntl/"
description: "lat_fcntl – fcntl file locking benchmark"
---

<p>lat_fcntl – fcntl file locking benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>lat_ctx [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_fcntl</b> is a client/server program that measures file locking latencies. The benchmark alternately locks and unlocks files so that only one of the client or server is running at a time, similar to ``hot potato'' message passing benchmarks. No other work is done in the processes.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lat_fifo(8), lat_tcp(8), lat_udp(8), lat_unix(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
