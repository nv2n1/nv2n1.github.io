---
title: "tcpsynbl-bpfcc(8)"
name: "tcpsynbl-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpsynbl-bpfcc/"
description: "tcpsynbl – Show the TCP SYN backlog as a histogram. Uses BCC/eBPF."
---

<p>tcpsynbl – Show the TCP SYN backlog as a histogram. Uses BCC/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpsynbl [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This tool shows the TCP SYN backlog size during SYN arrival as a histogram. This lets you see how close your applications are to hitting the backlog limit and dropping SYNs (causing performance issues with SYN retransmits), and is a measure of workload saturation. The histogram shown is measured at the time of SYN received, and a separate histogram is shown for each backlog limit.</p>
<p>This works by tracing the tcp_v4_syn_recv_sock() and tcp_v6_syn_recv_sock() kernel functions using dynamic instrumentation. Since these functions may change in future kernels, this tool may need maintenance to keep working.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and BCC.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show the TCP SYN backlog as a histogram.</dt> 
<dd># <b>tcpsynbl</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpsynbl -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpsynbl -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>backlog</dt> 
<dd>The backlog size when a SYN was received.</dd> 
<dt>count</dt> 
<dd>The number of times this backlog size was encountered.</dd> 
<dt>distribution</dt> 
<dd>An ASCII visualization of the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Inbound SYNs should be relatively low compared to packets and other events, so the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This originated as a bpftrace tool from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the BCC repository:</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcptop(8)</p>
