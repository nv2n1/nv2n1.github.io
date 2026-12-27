---
title: "tcpretrans.bt(8)"
name: "tcpretrans-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpretrans-bt/"
description: "tcpretrans.bt – Trace or count TCP retransmits. Uses Linux bpftrace/eBPF"
---

<p>tcpretrans.bt – Trace or count TCP retransmits. Uses Linux bpftrace/eBPF</p> <h2>SYNOPSIS</h2>
<pre><code>tcpretrans.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces TCP retransmits, showing address, port, and TCP state information, and sometimes the PID (although usually not, since retransmits are usually sent by the kernel on timeouts). To keep overhead very low, only the TCP retransmit functions are traced. This does not trace every packet (like <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) or a packet sniffer). Optionally, it can count retransmits over a user signalled interval to spot potentially dropping network paths the flows are traversing.</p>
<p>This uses dynamic tracing of the kernel tcp_retransmit_skb() and tcp_send_loss_probe() functions, and will need to be updated to match kernel changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc. CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace TCP retransmits:</dt> 
<dd># <b>tcpretrans.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the call, in HH:MM:SS format.</dd> 
<dt>PID</dt> 
<dd>Process ID that was on-CPU. This is less useful than it might sound, as it may usually be 0, for the kernel, for timer-based retransmits.</dd> 
<dt>LADDR:LPORT</dt> 
<dd>Local IP address and local port.</dd> 
<dt>RADDR:RPORT</dt> 
<dd>Remote IP address and remote port.</dd> 
<dt>STATE</dt> 
<dd>TCP session state.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Should be negligible: TCP retransmit events should be low (&lt;1000/s), and the low overhead this tool adds to each event should make the cost negligible.</p> <h2>SOURCE</h2>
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
<p>tcpconnect.bt(8), tcpaccept.bt(8)</p>
