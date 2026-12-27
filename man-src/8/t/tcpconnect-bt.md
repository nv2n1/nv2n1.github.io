---
title: "tcpconnect.bt(8)"
name: "tcpconnect-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpconnect-bt/"
description: "tcpconnect.bt – Trace TCP active connections (connect()). Uses Linux bpftrace/eBPF"
---

<p>tcpconnect.bt – Trace TCP active connections (connect()). Uses Linux bpftrace/eBPF</p> <h2>SYNOPSIS</h2>
<pre><code>tcpconnect.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces active TCP connections (eg, via a connect() syscall; accept() are passive connections). This can be useful for general troubleshooting to see what connections are initiated by the local server.</p>
<p>All connection attempts are traced, even if they ultimately fail.</p>
<p>This works by tracing the kernel tcp_v4_connect() and tcp_v6_connect() functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all active TCP connections:</dt> 
<dd># <b>tcpconnect.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in HH:MM:SS format.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>SADDR</dt> 
<dd>Source IP address.</dd> 
<dt>SPORT</dt> 
<dd>Source port.</dd> 
<dt>DADDR</dt> 
<dd>Destination IP address.</dd> 
<dt>DPORT</dt> 
<dd>Destination port</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp_v[46]_connect functions and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of connects()s, such as a proxy server, then test and understand this overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, adapted for bpftrace by Dale Hamel</p> <h2>SEE ALSO</h2>
<p>tcpaccept.bt(8), funccount(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
