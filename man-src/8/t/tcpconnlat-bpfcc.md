---
title: "tcpconnlat-bpfcc(8)"
name: "tcpconnlat-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpconnlat-bpfcc/"
description: "tcpconnlat – Trace TCP active connection latency. Uses Linux eBPF/bcc."
---

<p>tcpconnlat – Trace TCP active connection latency. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpconnlat [-h] [-t] [-p PID] [-L] [-4 | -6] [-v] [min_ms]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces active TCP connections (eg, via a connect() syscall), and shows the latency (time) for the connection as measured locally: the time from SYN sent to the response packet. This is a useful performance metric that typically spans kernel TCP/IP processing and the network round trip time (not application runtime).</p>
<p>All connection attempts are traced, even if they ultimately fail (RST packet in response).</p>
<p>This tool works by use of kernel dynamic tracing of TCP/IP functions, and will need updating to match any changes to these functions. This tool should be updated in the future to use static tracepoints, once they are available.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-L</dt> 
<dd>Include a LPORT column.</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>min_ms</dt> 
<dd>Minimum duration to trace, in milliseconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all active TCP connections, and show connection latency (SYN-&gt;response round trip):</dt> 
<dd># <b>tcpconnlat</b></dd> 
<dt>Include timestamps:</dt> 
<dd># <b>tcpconnlat -t</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>tcpconnlat -p 181</b></dd> 
<dt>Trace connects, and include LPORT:</dt> 
<dd># <b>tcpconnlat -L</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpconnlat -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpconnlat -6</b></dd> 
<dt>Trace connects with latency longer than 10 ms:</dt> 
<dd># <b>tcpconnlat 10</b></dd> 
<dt>Print the BPF program:</dt> 
<dd># <b>tcpconnlat -v</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the response packet, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID that initiated the connection.</dd> 
<dt>COMM</dt> 
<dd>Process name that initiated the connection.</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6).</dd> 
<dt>SADDR</dt> 
<dd>Source IP address.</dd> 
<dt>DADDR</dt> 
<dd>Destination IP address.</dd> 
<dt>LPORT</dt> 
<dd>Source port</dd> 
<dt>DPORT</dt> 
<dd>Destination port</dd> 
<dt>LAT(ms)</dt> 
<dd>The time from when a TCP connect was issued (measured in-kernel) to when a response packet was received for this connection (can be SYN,ACK, or RST, etc). This time spans kernel to kernel latency, involving kernel TCP/IP processing and the network round trip in between. This typically does not include time spent by the application processing the new connection.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp_v[46]_connect functions and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of connects()s, such as a proxy server, then test and understand this overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcpconnect(8), tcpaccept(8), funccount(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
