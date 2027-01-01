---
title: "lat_rpc(8)"
name: "lat_rpc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_rpc/"
description: "lat_rpc – measure interprocess communication latency via Sun RPC"
---

<p>lat_rpc – measure interprocess communication latency via Sun RPC</p> <h2>SYNOPSIS</h2>
<p>lat_rpc -s</p><p>lat_rpc [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] [ -p tcp|udp ] hostname [ udp|tcp ]</p><p>lat_rpc -S hostname</p><h2>DESCRIPTION</h2>
<p><b>lat_rpc</b> is a client/server program that measures interprocess communication latencies. The benchmark passes a token back and forth between the two processes (this sort of benchmark is frequently referred to as a ``hot potato'' benchmark). No other work is done in the processes.</p>
<p>This benchmark may be compared to the TCP and UDP forms of the same benchmark to accurately see the cost of using RPC versus the cost of using plain old TCP or UDP sockets. It is worth noting that the RPC form is passing back and forth a single byte, not some long complicated record.</p>
<p><b>lat_rpc</b> has three forms of usage: as a server (-s), as a client (lat_rpc localhost), and as a shutdown (lat_rpc -S localhost).</p>
<p>The client form may specify the protocol over which the RPCs are performed. The default is to measure performance for both <i>udp</i> and <i>tcp</i>.</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per round trip and includes the total time, i.e., the context switching overhead is includeded. Output format is like so</p>
<p><b>RPC/udp latency using localhost: 1344 microseconds</b> <br/> RPC/tcp latency using localhost: 2089 microseconds</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
