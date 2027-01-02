---
title: "tcpdrop-bpfcc(8)"
name: "tcpdrop-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpdrop-bpfcc/"
description: "tcpdrop – Trace kernel-based TCP packet drops with details. Uses Linux eBPF/bcc."
---

<p>tcpdrop – Trace kernel-based TCP packet drops with details. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpdrop [-4 | -6] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces TCP packets or segments that were dropped by the kernel, and shows details from the IP and TCP headers, the socket state, and the kernel stack trace. This is useful for debugging cases of high kernel drops, which can cause timer-based retransmits and performance issues.</p>
<p>This tool works using dynamic tracing of the tcp_drop() kernel function, which requires a recent kernel version.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace kernel-based TCP packet drops with details:</dt> 
<dd># <b>tcpdrop</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpdrop -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpdrop -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the drop, in HH:MM:SS format.</dd> 
<dt>PID</dt> 
<dd>Process ID that was on-CPU during the drop. This may be unrelated, as drops can occur on the receive interrupt and be unrelated to the PID that was interrupted.</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6)</dd> 
<dt>SADDR</dt> 
<dd>Source IP address.</dd> 
<dt>SPORT</dt> 
<dd>Source TCP port.</dd> 
<dt>DADDR</dt> 
<dd>Destination IP address.</dd> 
<dt>DPORT</dt> 
<dd>Destionation TCP port.</dd> 
<dt>STATE</dt> 
<dd>TCP session state (&quot;ESTABLISHED&quot;, etc).</dd> 
<dt>FLAGS</dt> 
<dd>TCP flags (&quot;SYN&quot;, etc).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp_drop() function, which should be low frequency, and therefore the overhead of this tool should be negligible.</p>
<p>As always, test and understand this tools overhead for your types of workloads before production use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcplife(8), tcpaccept(8), tcpconnect(8), tcptop(8)</p>
