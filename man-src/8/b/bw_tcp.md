---
title: "bw_tcp(8)"
name: "bw_tcp"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_tcp/"
description: "bw_tcp – time data movement through TCP/IP sockets"
---

<p>bw_tcp – time data movement through TCP/IP sockets</p> <h2>SYNOPSIS</h2>
<pre><code>bw_tcp [ -m &lt;message size&gt; ] [ -M &lt;total bytes&gt; ] [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] server
bw_tcp -s
bw_tcp -S &lt;server&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_tcp</b> is a client/server program that moves data over a TCP/IP socket. Nothing is done with the data on either side; <i>total bytes</i> of data is moved in <i>message size</i> chunks.</p>
<p><b>bw_tcp</b> has three forms of usage: as a server (-s), as a client (bw_tcp localhost), and as a shutdown (bw_tcp -S localhost).</p>
<p>The default amount of data is 10MB. The client form may specify a different amount of data. Specifications may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>Socket bandwidth using localhost: 2.32 MB/sec</b></p> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark can move up to six times the requested memory per process when run through the loopback device. There are two processes, the sender and the receiver. Most Unix systems implement the read/write system calls as a bcopy from/to kernel space to/from user space. Bcopy will use 2-3 times as much memory bandwidth: there is one read from the source and a write to the destionation. The write usually results in a cache line read and then a write back of the cache line at some later point. Memory utilization might be reduced by 1/3 if the processor architecture implemented &quot;load cache line&quot; and &quot;store cache line&quot; instructions (as well as getcachelinesize).</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation and Silicon Graphics, Inc.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
