---
title: "lat_udp(8)"
name: "lat_udp"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_udp/"
description: "lat_udp – measure interprocess communication latency via UDP/IP"
---

<p>lat_udp – measure interprocess communication latency via UDP/IP</p> <h2>SYNOPSIS</h2>
<p>lat_udp -s</p><p>lat_udp [ -m &lt;message size&gt; ] [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] hostname</p><p>lat_udp -S hostname</p><h2>DESCRIPTION</h2>
<p><b>lat_udp</b> is a client/server program that measures interprocess communication latencies. The benchmark passes a message back and forth between the two processes (this sort of benchmark is frequently referred to as a ``hot potato'' benchmark). No other work is done in the processes.</p>
<p><b>lat_udp</b> has three forms of usage: as a server (-s), as a client (lat_udp localhost), and as a shutdown (lat_udp -S localhost).</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per round trip and includes the total time, i.e., the context switching overhead is included. Output format is like so</p>
<p><b>UDP latency using localhost: 650 microseconds</b></p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lat_fcntl(8), lat_fifo(8), lat_tcp(8), lat_unix(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
