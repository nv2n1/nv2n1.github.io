---
title: "tcplife.bt(8)"
name: "tcplife-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcplife-bt/"
description: "tcplife.bt – Trace TCP session lifespans with connection details. Uses bpftrace/eBPF."
---

<p>tcplife.bt – Trace TCP session lifespans with connection details. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>tcplife</code></pre><h2>DESCRIPTION</h2>
<p>This tool shows the lifespan of TCP sessions that open and close while tracing, and shows the duration and throughput statistics. For efficiency, this tool only instruments TCP state changes, rather than all packets.</p>
<p>This tool works by using the sock:inet_sock_set_state tracepoint, which was added in Linux 4.16.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bpftrace, and the sock:inet_sock_set_state tracepoint (Linux 4.16+).</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Show TCP sessions with details:</dt> 
<dd># <b>tcplife.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>LADDR</dt> 
<dd>Local IP address.</dd> 
<dt>LPORT</dt> 
<dd>Local port.</dd> 
<dt>RADDR</dt> 
<dd>Remote IP address.</dd> 
<dt>RPORT</dt> 
<dd>Remote port.</dd> 
<dt>TX_KB</dt> 
<dd>Total transmitted Kbytes.</dd> 
<dt>RX_KB</dt> 
<dd>Total received Kbytes.</dd> 
<dt>MS</dt> 
<dd>Lifespan of the session, in milliseconds.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel TCP set state function, which should be called much less often than send/receive tracing, and therefore have lower overhead. The overhead of the tool is relative to the rate of new TCP sessions: if this is high, over 10,000 per second, then there may be noticeable overhead just to print out 10k lines of formatted output per second.</p>
<p>You can find out the rate of new TCP sessions using &quot;sar -n TCP 1&quot;, and adding the active/s and passive/s columns.</p>
<p>As always, test and understand this tools overhead for your types of workloads before production use.</p> <h2>SOURCE</h2>
<p>This tool originated from BCC:</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>The BCC version has many command line options for customizing the output.</p>
<p>This bpftrace version originated from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This bpftrace version is in the bpftrace repository:</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcptop(8)</p>
