---
title: "tcpdrop.bt(8)"
name: "tcpdrop-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpdrop-bt/"
description: "tcpdrop.bt – Trace kernel-based TCP packet drops with details. Uses Linux bpftrace/eBPF"
---

<p>tcpdrop.bt – Trace kernel-based TCP packet drops with details. Uses Linux bpftrace/eBPF</p> <h2>SYNOPSIS</h2>
<pre><code>tcpdrop.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces TCP packets or segments that were dropped by the kernel, and shows details from the IP and TCP headers, the socket state, and the kernel stack trace. This is useful for debugging cases of high kernel drops, which can cause timer-based retransmits and performance issues.</p>
<p>This tool works using dynamic tracing of the tcp_drop() kernel function, which requires a recent kernel version.</p>
<p>This tool is limited to ipv4, and cannot parse tcpflags as bpftrace currently cannot parse socket buffers in the way that bcc can.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all tcp drops:</dt> 
<dd># <b>tcpdrop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the call, in HH:MM:SS format.</dd> 
<dt>PID</dt> 
<dd>Process ID that was on-CPU during the drop. This may be unrelated, as drops can occur on the receive interrupt and be unrelated to the PID that was interrupted.</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>SADDR:SPORT</dt> 
<dd>Source IP address and source TCP port.</dd> 
<dt>DADDR:DPORT</dt> 
<dd>Destination IP address and destination TCP port.</dd> 
<dt>STATE</dt> 
<dd>TCP session state (&quot;ESTABLISHED&quot;, etc).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp_drop() function, which should be low frequency, and therefore the overhead of this tool should be negligible.</p>
<p>As always, test and understand this tools overhead for your types of workloads before production use.</p> <h2>SOURCE</h2>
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
<p>tcplife.bt(8), tcpaccept.bt(8), tcpconnect.bt(8), tcptop(8)</p>
